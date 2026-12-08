#!/usr/bin/env bash
# Regression tests for bin/pl-handover-check and the plugin manifests and profiles.
set -u
here="$(cd "$(dirname "$0")" && pwd)"; plugin="$here/.."; bin="$plugin/bin"
export PATH="$bin:$PATH"
fails=0
check() { if eval "$2"; then echo "ok   $1"; else echo "FAIL $1"; fails=$((fails+1)); fi; }

# pl-handover-check: a pushed repo whose plan has a standing-practice section is ready.
hc="$(mktemp -d)"; git init -q --bare "$hc/origin.git"; git init -q "$hc/w"
( cd "$hc/w" && git config user.email t@t && git config user.name t &&
  printf '# Plan\n\n## Standing delivery practice\n\nSee [arch](arch.md#i1) and [code](src/a.ts:3).\nLocal only: ~/Library/delivery\n' > plan.md &&
  echo '# Arch' > arch.md && mkdir src && echo x > src/a.ts && git add -A && git commit -qm init &&
  git remote add origin "$hc/origin.git" && git push -q -u origin HEAD 2>/dev/null )
h_out=$(cd "$hc/w" && pl-handover-check plan.md arch.md); rc=$?
check "handover: pushed repo with standing practice is ready" '[ $rc -eq 0 ] && printf %s "$h_out" | grep -q "handover=ready"'
check "handover: local-only path is info, not a gap" 'printf %s "$h_out" | grep -q "^info plan.md has 1 line"'
check "handover: no thread ids, no thread-id note" '! printf %s "$h_out" | grep -q "thread ids"'

# T3 thread ids in durable text are reported as info (UUID and prefixed forms), never as gaps.
( cd "$hc/w" && printf '# Ids\n\nOrchestrator 210c7ce3-c2cd-4615-91ee-c7623dd67440\nChild thread:delegated-task:abc-123\nLaunch mcp:launch:orch-auth-g1\nNot an id: thread:read\n' > ids.md &&
  git add ids.md && git commit -qm ids && git push -q 2>/dev/null )
h_out=$(cd "$hc/w" && pl-handover-check plan.md ids.md); rc=$?
check "handover: T3 thread ids are info, not gaps" '[ $rc -eq 0 ] && printf %s "$h_out" | grep -q "^info ids.md has 3 line(s) with thread ids"'

( cd "$hc/w" && echo y >> arch.md && git commit -qam more && echo '[gone](missing.md)' >> plan.md )
h_out=$(cd "$hc/w" && pl-handover-check plan.md arch.md); rc=$?
check "handover: unpushed commit is a gap" '[ $rc -eq 1 ] && printf %s "$h_out" | grep -q "1 commit(s) not pushed"'
check "handover: uncommitted plan and dead link are gaps" 'printf %s "$h_out" | grep -q "plan.md has uncommitted changes" && printf %s "$h_out" | grep -q "links to missing.md"'
h_out=$(cd "$hc/w" && pl-handover-check arch.md); rc=$?
check "handover: missing standing practice is a gap" '[ $rc -eq 1 ] && printf %s "$h_out" | grep -q "no .Standing delivery practice."'
h_out=$(cd "$hc" && pl-handover-check x.md 2>&1); rc=$?
check "handover: outside a repo exits 2" '[ $rc -eq 2 ]'
rm -rf "$hc"

# Manifests and profiles parse, and both manifests agree on identity.
check "manifests and profiles are valid JSON" '(for f in "$plugin"/.claude-plugin/plugin.json "$plugin"/.codex-plugin/plugin.json "$plugin"/profiles/*.json "$plugin"/../.claude-plugin/marketplace.json "$plugin"/../.agents/plugins/marketplace.json; do python3 -m json.tool "$f" >/dev/null || exit 1; done)'
check "Claude and Codex manifests share name and version" 'python3 -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); sys.exit(not (a[\"name\"]==b[\"name\"]==\"delivery-workflow-t3\" and a[\"version\"]==b[\"version\"]))" "$plugin/.claude-plugin/plugin.json" "$plugin/.codex-plugin/plugin.json"'
check "profile routes use known providers and templates" 'python3 "$here/check-profiles.py" >/dev/null'
check "profile keys named in skills exist in default.json" 'python3 "$here/check-profile-keys.py"'
check "profile-key checker reports typos (self-test)" 'python3 "$here/check-profile-keys.py" --self-test >/dev/null'
check "every role skill has a Codex openai.yaml without implicit invocation" '(for s in t3-roadmap-planner t3-delivery-owner t3-implementation-orchestrator; do grep -q "allow_implicit_invocation: false" "$plugin/skills/$s/agents/openai.yaml" || exit 1; done)'

check "review metrics count only real T3 role transcripts (self-test)" 'python3 -I "$plugin/../maintenance/tools/dw3-metrics.py" --self-test >/dev/null'

[ $fails -eq 0 ] && echo "all passed" || { echo "$fails failed"; exit 1; }
