#!/usr/bin/env bash
# Regression tests for bin/pl-codex, bin/pl-agy and bin/pl-status, using fake CLIs.
set -u
here="$(cd "$(dirname "$0")" && pwd)"; bin="$here/../bin"
export PATH="$here/fixtures:$bin:$PATH"
export PL_RUN_ROOT="$(mktemp -d)"; export PL_HEARTBEAT_SECONDS=0
fails=0
check() { if eval "$2"; then echo "ok   $1"; else echo "FAIL $1"; fails=$((fails+1)); fi; }

out=$(pl-codex ask --model m --effort high "p" 2>/dev/null); rc=$?
check "success exits 0" '[ $rc -eq 0 ]'
check "stdout is only the final message" '[ "$(printf %s "$out" | head -n1)" = "VERDICT: PASS" ] && ! printf %s "$out" | grep -q thread.started'
run=$(ls -1dt "$PL_RUN_ROOT"/*/ | head -n1); run=${run%/}
check "status file says succeeded" 'grep -q "^state=succeeded" "$run/status"'
check "pl-status reports done" 'pl-status "$run" | grep -q "health=done state=succeeded"'
FAKE_CODEX_ARGS="$PL_RUN_ROOT/args" pl-codex ask --model m "p" >/dev/null 2>&1
check "runs at the Standard service tier" 'grep -qx "service_tier=\"default\"" "$PL_RUN_ROOT/args"'
FAKE_CODEX_ARGS="$PL_RUN_ROOT/args" pl-codex ask --model m --tier fast "p" >/dev/null 2>&1
check "--tier fast asks for the fast tier" 'grep -qx "service_tier=\"fast\"" "$PL_RUN_ROOT/args"'
pl-codex ask --model m --tier turbo "p" >/dev/null 2>&1; rc=$?
check "an unknown tier is refused" '[ $rc -eq 64 ]'
FAKE_CODEX_ARGS="$PL_RUN_ROOT/args" pl-codex ask --model m --tier=ultrafast --run-dir "$PL_RUN_ROOT/uf" "p" >/dev/null 2>&1
check "--tier=ultrafast asks for the ultrafast tier" 'grep -qx "service_tier=\"ultrafast\"" "$PL_RUN_ROOT/args"'
check "status records the tier" 'grep -qx "tier=ultrafast" "$PL_RUN_ROOT/uf/status"'

FAKE_CODEX_MODE=fail pl-codex ask --model m "p" >/dev/null 2>&1; rc=$?
check "provider failure keeps its exit code" '[ $rc -eq 3 ]'
FAKE_CODEX_MODE=empty pl-codex ask --model m "p" >/dev/null 2>&1; rc=$?
check "empty final message is a failure (65)" '[ $rc -eq 65 ]'

t0=$(date +%s); FAKE_CODEX_MODE=hang PL_STALL_SECONDS=4 pl-codex ask --model m "p" >/dev/null 2>&1; rc=$?
check "silent run is killed as stalled (125)" '[ $rc -eq 125 ] && [ $(( $(date +%s) - t0 )) -lt 15 ]'
FAKE_CODEX_MODE=hang PL_STALL_SECONDS=0 PL_MAX_SECONDS=3 pl-codex ask --model m "p" >/dev/null 2>&1; rc=$?
check "deadline exits 124" '[ $rc -eq 124 ]'
FAKE_CODEX_MODE=slow PL_STALL_SECONDS=3 pl-codex ask --model m "p" >/dev/null 2>&1; rc=$?
check "steady events are not mistaken for a stall" '[ $rc -eq 0 ]'

PL_RUN_DIR="$PL_RUN_ROOT/live" FAKE_CODEX_MODE=hang PL_STALL_SECONDS=0 PL_MAX_SECONDS=0 \
  pl-codex ask --model m "p" >/dev/null 2>&1 & w=$!
sleep 3
check "running call reports health=ok" 'pl-status "$PL_RUN_ROOT/live" | grep -q "health=ok state=running"'
check "quiet call reports health=quiet" 'PL_QUIET_SECONDS=1 pl-status "$PL_RUN_ROOT/live" | grep -q "health=quiet"'
check "latest resolves the newest run" 'pl-status latest | grep -q "run=$PL_RUN_ROOT/live"'
cpid=$(sed -n 's/^child_pid=//p' "$PL_RUN_ROOT/live/status")
kill -KILL $w; wait $w 2>/dev/null; sleep 1
check "killed wrapper reports health=dead (exit 2)" 'pl-status "$PL_RUN_ROOT/live" | grep -q "health=dead"; pl-status "$PL_RUN_ROOT/live" >/dev/null; [ $? -eq 2 ]'
kill -KILL -- "-$cpid" 2>/dev/null

( sleep 2; FAKE_CODEX_MODE=slow PL_STALL_SECONDS=0 pl-codex ask --model m --run-dir "$PL_RUN_ROOT/watched" "p" >/dev/null 2>&1 ) &
# Watcher starts before the run exists (the race a real verifier found).
w_out=$(PL_QUIET_SECONDS=30 pl-status --watch --interval 1 "$PL_RUN_ROOT/watched")
check "--watch started before the run waits, then prints only the done line" '[ $(printf "%s\n" "$w_out" | wc -l) -eq 1 ] && printf %s "$w_out" | tail -n1 | grep -q "health=done state=succeeded"'
wait

mkdir -p "$PL_RUN_ROOT/odd"; printf 'state=weird\nwrapper_pid=1\n' > "$PL_RUN_ROOT/odd/status"
pl-status "$PL_RUN_ROOT/odd" >/dev/null; rc=$?
check "unrecognized state is unknown (exit 3), not done" '[ $rc -eq 3 ]'
empty_root="$(mktemp -d)"
( sleep 2; FAKE_CODEX_MODE=ok PL_RUN_ROOT="$empty_root" pl-codex ask --model m "p" >/dev/null 2>&1 ) &
l_out=$(PL_RUN_ROOT="$empty_root" pl-status --watch --interval 1 latest)
check "--watch latest waits for the first run" 'printf %s "$l_out" | tail -n1 | grep -q "state=succeeded"'
wait; rm -rf "$empty_root"
# pl-agy, with a fake agy.
out=$(PL_AGY_KEY_FILE=/nonexistent FAKE_AGY_ARGS="$PL_RUN_ROOT/agy-args" pl-agy ask --model m --cd "$PL_RUN_ROOT" --add-dir "$PL_RUN_ROOT" "p" 2>/dev/null); rc=$?
check "agy: ok returns the final response" '[ $rc -eq 0 ] && printf %s "$out" | grep -q "VERDICT: PASS"'
check "agy: sandbox, no plan mode, prompt last" 'grep -qx -- --sandbox "$PL_RUN_ROOT/agy-args" && ! grep -qx plan "$PL_RUN_ROOT/agy-args" && grep -A1 -x -- -p "$PL_RUN_ROOT/agy-args" | tail -n1 | grep -q "^Operating note" && [ "$(tail -n4 "$PL_RUN_ROOT/agy-args" | head -n1)" = p ]'
check "agy: add-dir passed; no key, no modelProvider" 'grep -qx -- --add-dir "$PL_RUN_ROOT/agy-args" && grep -qx "KEY_SET=" "$PL_RUN_ROOT/agy-args" && ! grep -q modelProvider "$PL_RUN_ROOT/agy-args"'
printf 'k' > "$PL_RUN_ROOT/key"
PL_AGY_KEY_FILE="$PL_RUN_ROOT/key" FAKE_AGY_ARGS="$PL_RUN_ROOT/agy-args" pl-agy ask --model m "p" >/dev/null 2>&1
check "agy: key file sets the key and modelProvider for the run" 'grep -qx "KEY_SET=yes" "$PL_RUN_ROOT/agy-args" && grep -q "modelProvider.:.gemini" "$PL_RUN_ROOT/agy-args"'
FAKE_AGY_MODE=error pl-agy ask --model m --run-dir "$PL_RUN_ROOT/ae" "p" >/dev/null 2>&1; rc=$?
check "agy: provider error fails" '[ $rc -ne 0 ] && grep -q state=failed "$PL_RUN_ROOT/ae/status"'
err=$(FAKE_AGY_MODE=denied pl-agy ask --model m "p" 2>&1 >/dev/null); rc=$?
check "agy: refused tool fails with reason=denied" '[ $rc -ne 0 ] && printf %s "$err" | grep -q "reason=denied:command"'
out=$(FAKE_AGY_MODE=nosandbox pl-agy ask --model m "p" 2>/dev/null); rc=$?
check "agy: unavailable sandbox fails rc 70 with no output" '[ $rc -eq 70 ] && [ -z "$out" ]'
printf 'sk-test-ZQ7xV2' > "$PL_RUN_ROOT/key2"
GOOGLE_API_KEY=other PL_AGY_KEY_FILE="$PL_RUN_ROOT/key2" FAKE_AGY_MODE=leak FAKE_AGY_ARGS="$PL_RUN_ROOT/agy-args2" pl-agy plan --model m --run-dir "$PL_RUN_ROOT/leak" --cd "$PL_RUN_ROOT" "p" >/dev/null 2>&1; rc=$?
check "agy: --cd sets the working folder" 'grep -qx "CWD=$(cd "$PL_RUN_ROOT" && pwd -P)" "$PL_RUN_ROOT/agy-args2" || grep -qx "CWD=$PL_RUN_ROOT" "$PL_RUN_ROOT/agy-args2"'
check "agy: plan role runs; GOOGLE_API_KEY dropped with a key file" '[ $rc -eq 0 ] && grep -qx "GOOGLE_SET=" "$PL_RUN_ROOT/agy-args2"'
check "agy: key value never in argv or the run folder" '! grep -q sk-test-ZQ7xV2 "$PL_RUN_ROOT/agy-args2" && ! grep -rq sk-test-ZQ7xV2 "$PL_RUN_ROOT/leak" && grep -q REDACTED "$PL_RUN_ROOT/leak/events.jsonl"'
check "agy: usage file and pl-status on an agy run" 'grep -q "^total_tokens=42" "$PL_RUN_ROOT/leak/usage" && pl-status "$PL_RUN_ROOT/leak" | grep -q "state=succeeded"'
FAKE_AGY_MODE=partial pl-agy ask --model m "p" >/dev/null 2>&1; rc=$?
check "agy: cut-off answer (finished_reason) fails" '[ $rc -ne 0 ]'
FAKE_AGY_MODE=denied_answer pl-agy ask --model m "p" >/dev/null 2>&1; rc=$?
check "agy: any refused tool fails, even with an answer" '[ $rc -ne 0 ]'
out=$(FAKE_AGY_MODE=noconfirm pl-agy ask --model m "p" 2>/dev/null); rc=$?
check "agy: no sandbox confirmation in the log fails rc 70" '[ $rc -eq 70 ] && [ -z "$out" ]'
FAKE_AGY_MODE=weird pl-agy ask --model m --run-dir "$PL_RUN_ROOT/weird" "p" >/dev/null 2>&1; rc=$?
check "agy: malformed result fails with a terminal state" '[ $rc -ne 0 ] && grep -q state=failed "$PL_RUN_ROOT/weird/status"'
FAKE_AGY_MODE=hang PL_STALL_SECONDS=0 PL_MAX_SECONDS=3 pl-agy ask --model m "p" >/dev/null 2>&1; rc=$?
check "agy: deadline stops a long run" '[ $rc -eq 124 ]'
pl-agy impl --model m "p" >/dev/null 2>&1; rc=$?
check "agy: impl is refused" '[ $rc -eq 64 ]'
FAKE_AGY_MODE=hang PL_STALL_SECONDS=3 pl-agy ask --model m "p" >/dev/null 2>&1; rc=$?
check "agy: stall watchdog stops a silent run" '[ $rc -eq 125 ]'
check "no fake codex or agy processes left behind" '! pgrep -f "$here/fixtures/(codex|agy)" >/dev/null && ! pgrep -f "^sleep 300$" >/dev/null'
rm -rf "$PL_RUN_ROOT"
# pl-handover-check: a pushed repo whose plan has a standing-practice section is ready.
hc="$(mktemp -d)"; git init -q --bare "$hc/origin.git"; git init -q "$hc/w"
( cd "$hc/w" && git config user.email t@t && git config user.name t &&
  printf '# Plan\n\n## Standing delivery practice\n\nSee [arch](arch.md#i1) and [code](src/a.ts:3).\nLocal only: ~/Library/delivery\n' > plan.md &&
  echo '# Arch' > arch.md && mkdir src && echo x > src/a.ts && git add -A && git commit -qm init &&
  git remote add origin "$hc/origin.git" && git push -q -u origin HEAD 2>/dev/null )
h_out=$(cd "$hc/w" && pl-handover-check plan.md arch.md); rc=$?
check "handover: pushed repo with standing practice is ready" '[ $rc -eq 0 ] && printf %s "$h_out" | grep -q "handover=ready"'
check "handover: local-only path is info, not a gap" 'printf %s "$h_out" | grep -q "^info plan.md has 1 line"'
( cd "$hc/w" && echo y >> arch.md && git commit -qam more && echo '[gone](missing.md)' >> plan.md )
h_out=$(cd "$hc/w" && pl-handover-check plan.md arch.md); rc=$?
check "handover: unpushed commit is a gap" '[ $rc -eq 1 ] && printf %s "$h_out" | grep -q "1 commit(s) not pushed"'
check "handover: uncommitted plan and dead link are gaps" 'printf %s "$h_out" | grep -q "plan.md has uncommitted changes" && printf %s "$h_out" | grep -q "links to missing.md"'
h_out=$(cd "$hc/w" && pl-handover-check arch.md); rc=$?
check "handover: missing standing practice is a gap" '[ $rc -eq 1 ] && printf %s "$h_out" | grep -q "no .Standing delivery practice."'
rm -rf "$hc"
[ $fails -eq 0 ] && echo "all passed" || { echo "$fails failed"; exit 1; }
