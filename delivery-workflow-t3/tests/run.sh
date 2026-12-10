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
check "handover: the thread-id note says to keep H15 receipts" 'printf %s "$h_out" | grep -q "keep the thread and item ids of a verified standing-exception receipt"'

( cd "$hc/w" && echo y >> arch.md && git commit -qam more && echo '[gone](missing.md)' >> plan.md )
h_out=$(cd "$hc/w" && pl-handover-check plan.md arch.md); rc=$?
check "handover: unpushed commit is a gap" '[ $rc -eq 1 ] && printf %s "$h_out" | grep -q "1 commit(s) not pushed"'
check "handover: uncommitted plan and dead link are gaps" 'printf %s "$h_out" | grep -q "plan.md has uncommitted changes" && printf %s "$h_out" | grep -q "links to missing.md"'
h_out=$(cd "$hc/w" && pl-handover-check arch.md); rc=$?
check "handover: missing standing practice is a gap" '[ $rc -eq 1 ] && printf %s "$h_out" | grep -q "no .Standing delivery practice."'
h_out=$(cd "$hc" && pl-handover-check x.md 2>&1); rc=$?
check "handover: outside a repo exits 2" '[ $rc -eq 2 ]'
rm -rf "$hc"

# pl-conformance: lane listing between milestones, milestone ranges and the milestone gate.
cf="$(mktemp -d)"; git init -q -b main "$cf/r"; RLOG="$cf/notes.md"
cfc() { ( cd "$cf/r" && pl-conformance "$@" ); }
cfg() { ( cd "$cf/r" && git "$@" ); }
rec() { echo "conformance-check: id=$1 verdict=${6:-CONFORMS} kind=$2 lanes=$3 revision=$4 blockers=$5 date=2026-12-10" >> "$RLOG"; }
( cd "$cf/r" && git config user.email t@t && git config user.name t &&
  echo b > base && git add -A && git commit -qm base &&
  git switch -qc api && echo 1 > a && git add -A && git commit -qm a1 && echo 2 >> a && git commit -qam a2 &&
  git switch -q main && git switch -qc ui && echo 1 > u && git add -A && git commit -qm u1 && git switch -q main )
B=$(cfg rev-parse main); A2=$(cfg rev-parse api); U1=$(cfg rev-parse ui)
: > "$cf/notes.md"
out=$(cfc between --log "$cf/notes.md" --base "$B" --lane api="$A2" --lane ui="$B"); rc=$?
check "conformance: between lists a lane with commits, skips an unmoved one, numbers the record" '[ $rc -eq 0 ] && printf %s "$out" | grep -q "^lane api@.* commits=2 (from the plan base)" && printf %s "$out" | grep -q "^skip ui@" && printf %s "$out" | grep -q "(C1 is the next id now): conformance-check: id=C<next> verdict=<verdict> kind=between lanes=api@$A2 "'
rec C1 between "api@$A2" r1 0
out=$(cfc between --log "$cf/notes.md" --base "$B" --lane api="$A2")
check "conformance: between skips when no lane moved since its last check" 'printf %s "$out" | grep -q "^between: skip the check, no lane listed"'
out=$(cfc between --log "$cf/notes.md" --base "$B" --lane api="$A2" --affected api --revision r2)
check "conformance: a structural revision lists an affected lane that did not move" 'printf %s "$out" | grep -q "^lane api@.* commits=0, affected by the revision"'
out=$(cfc between --log "$cf/notes.md" --base "$B" --lane api="$A2" --affected api --revision r1)
check "conformance: an affected lane already checked at that commit and revision is covered" 'printf %s "$out" | grep -q "^between: skip"'
( cd "$cf/r" && git merge -q --no-ff api -m m1 && git merge -q --no-ff ui -m m1b )
M1=$(cfg rev-parse main)
out=$(cfc milestone --log "$cf/notes.md" --base "$B" --id M1 --head "$M1" --lanes api,ui); rc=$?
check "conformance: a first milestone ranges from the plan base over every lane at HEAD" '[ $rc -eq 0 ] && printf %s "$out" | grep -q "^milestone M1: list api@${M1:0:12}, ui@${M1:0:12}; range ${B:0:12}..${M1:0:12} commits=5 (from the plan base)"'
out=$(cfc between --log "$cf/notes.md" --base "$B" --lane api="$M1" --lane ui="$U1" --milestone-head "$M1" --milestone-lanes api,ui)
check "conformance: coinciding triggers drop only a lane the milestone lists at the same commit" 'printf %s "$out" | grep -q "^skip api@${M1:0:12}: the milestone check lists it" && printf %s "$out" | grep -q "^lane ui@${U1:0:12}" && printf %s "$out" | grep -q "kind=between lanes=ui@$U1 "'
out=$(cfc gate --log "$cf/notes.md" --id M1 --head "$M1" --lanes api,ui --revision r1); rc=$?
check "conformance gate: no milestone check is not ready (a between check never stands in)" '[ $rc -eq 1 ] && printf %s "$out" | grep -q "^NOT READY: no milestone check recorded for M1"'
rec C2 milestone:M1 "api@$M1" r1 0
out=$(cfc gate --log "$cf/notes.md" --id M1 --head "$M1" --lanes api,ui --revision r1); rc=$?
check "conformance gate: a check missing a lane is not ready" '[ $rc -eq 1 ] && printf %s "$out" | grep -q "ui missing"'
rec C3 milestone:M1 "api@$M1,ui@$M1" r1 1 DRIFTING
out=$(cfc gate --log "$cf/notes.md" --id M1 --head "$M1" --lanes api,ui --revision r1); rc=$?
check "conformance gate: an open blocker is not ready" '[ $rc -eq 1 ] && printf %s "$out" | grep -q "open blocker(s) recorded at .*1 in C3"'
out=$(cfc gate --log "$cf/notes.md" --id M1 --head "$M1" --lanes api,ui --revision r2); rc=$?
check "conformance gate: a check of an older revision is not ready" '[ $rc -eq 1 ] && printf %s "$out" | grep -q "revision r1, current r2"'
printf -- "blocker-update: id=C3 blockers=0 date=2026-12-10\n  Reason: the adjudicator ruled it out. Notes may mention conformance-check: and milestone-accepted: lines freely.\n- \`conformance-check:\` line 8 had a misspelled verdict; fixed below.\n" >> "$cf/notes.md"
out=$(cfc gate --log "$cf/notes.md" --id M1 --head "$M1" --lanes api,ui --revision r1); rc=$?
check "conformance gate: a blocker update to 0 is ready, whatever the verdict; reason and prose lines are not records" '[ $rc -eq 0 ] && printf %s "$out" | grep -q "^READY: milestone check C3 for M1 .* verdict DRIFTING"'
check "conformance gate: READY prints the acceptance line to send" 'printf %s "$out" | grep -q "^on acceptance, send the commissioner: milestone-accepted: id=M1 head=$M1 lanes=api,ui"'
echo "conformance-check: id=C4 verdict=CONFORMS kind=between lanes=api@$M1 revision=r1 blockers=1 date=2026-12-10" >> "$cf/notes.md"
out=$(cfc gate --log "$cf/notes.md" --id M1 --head "$M1" --lanes api,ui --revision r1); rc=$?
check "conformance gate: an open blocker from another check at HEAD holds it" '[ $rc -eq 1 ] && printf %s "$out" | grep -q "1 in C4"'
echo "blocker-update: id=C4 blockers=0 date=2026-12-10" >> "$cf/notes.md"
out=$(cfc gate --log "$cf/notes.md" --id M1 --head "$M1" --lanes api,ui --revision r1); rc=$?
check "conformance gate: a blocker update on the other check clears it" '[ $rc -eq 0 ]'
out=$(cfc gate --log "$cf/notes.md" --id M2 --head "$M1" --lanes api,ui --revision r1); rc=$?
check "conformance gate: another milestone's check at the same HEAD is not ready" '[ $rc -eq 1 ] && printf %s "$out" | grep -q "no milestone check recorded for M2"'
out=$(cfc between --log "$cf/notes.md" --base "$B" --lane api="$A2" --affected api --revision r1)
check "conformance: a revision-affected lane at its own tip is listed though a check at a later merge contains it" 'printf %s "$out" | grep -q "^lane api@${A2:0:12} .*affected by the revision"'
( cd "$cf/r" && echo x >> base && git commit -qam fix )
M1b=$(cfg rev-parse main)
out=$(cfc gate --log "$cf/notes.md" --id M1 --head "$M1b" --lanes api,ui --revision r1); rc=$?
check "conformance gate: a check made before the milestone HEAD moved is not ready" '[ $rc -eq 1 ] && printf %s "$out" | grep -q "lanes not at HEAD"'
# The api lane goes on from its own tip after the merge: its range starts at the merge base, not at M1.
( cd "$cf/r" && git switch -q api && echo 3 >> a && git commit -qam a3 && git switch -q main )
A3=$(cfg rev-parse api)
out=$(cfc between --log "$cf/notes.md" --base "$B" --lane api="$A3" --lane ui="$U1")
check "conformance: a lane that went on after a merge ranges from the merge base" 'printf %s "$out" | grep -q "^lane api@${A3:0:12} range ${A2:0:12}..${A3:0:12} commits=1" && printf %s "$out" | grep -q "^skip ui@"'
RLOG="$cf/order.md"; rec C1 between "api@$A2" r1 1; rec C2 between "api@$A3" r1 0
echo "blocker-update: id=C1 blockers=0 date=2026-12-10" >> "$RLOG"; RLOG="$cf/notes.md"
out=$(cfc between --log "$cf/order.md" --base "$B" --lane api="$A3")
check "conformance: closing an older check's blocker does not move the lane's last check" 'printf %s "$out" | grep -q "^between: skip"'
echo "milestone-accepted: id=M1 head=$M1 lanes=api,ui date=2026-12-10" >> "$cf/notes.md"
( cd "$cf/r" && git switch -qc side "$B" && echo s > s && git add -A && git commit -qm side && git switch -q main )
echo "milestone-accepted: id=S head=$(cfg rev-parse side) lanes=api,ui date=2026-12-10" >> "$cf/notes.md"
echo "milestone-accepted: id=P head=$M1b lanes=api date=2026-12-10" >> "$cf/notes.md"
( cd "$cf/r" && git merge -q --no-ff api -m m2 )
M2=$(cfg rev-parse main)
out=$(cfc milestone --log "$cf/notes.md" --base "$B" --id M2 --head "$M2" --lanes api,ui)
check "conformance: a milestone ranges from the last accepted one with all its lanes that HEAD contains" 'printf %s "$out" | grep -q "range ${M1:0:12}..${M2:0:12} commits=3 (from accepted milestone M1" && printf %s "$out" | grep -q "(C5 is the next id now)"'
printf 'milestone-accepted: id=M1 head=%s lanes=api,ui date=2026-12-10\nmilestone-accepted: id=M0 head=%s lanes=api,ui date=2026-12-10\n' "$M1" "$B" > "$cf/acc.md"
out=$(cfc milestone --log "$cf/acc.md" --base "$B" --id M2 --head "$M2" --lanes api,ui)
check "conformance: the last recorded acceptance wins over a newer commit" 'printf %s "$out" | grep -q "range ${B:0:12}..${M2:0:12} .*(from accepted milestone M0"'
out=$(cfc milestone --log "$cf/notes.md" --base "$B" --id M1again --head "$M1" --lanes api,ui)
check "conformance: an empty milestone range sends the chunk review to the combined code" 'printf %s "$out" | grep -q "^range empty: the chunk review reads the combined code"'
: > "$cf/empty.md"; cfc between --log "$cf/empty.md" --base "$B" --lane ui="$U1" > "$cf/out.md"
out=$(cfc between --log "$cf/empty.md" --base "$B" --lane ui="$U1" --start ui="$U1"); rc=$?
check "conformance: --start sets a lane's range start" '[ $rc -eq 0 ] && printf %s "$out" | grep -q "^skip ui@.*nothing since --start"'
out=$(cfc between --log "$cf/out.md" --base "$B" --lane ui="$U1" 2>&1); rc=$?
check "conformance: script output pasted into the notes exits 2 (its record line carries a label)" '[ $rc -eq 2 ] && grep -q "^record as (C1 is the next id now): conformance-check:" "$cf/out.md" && printf %s "$out" | grep -q "out.md:[0-9]*: a conformance-check line must be a bare record line"'
out=$(cfc gate --log "$cf/notes.md" --id M1 --head "$M1" --lanes api,ui --revision "arch@3+plan@4"); rc=$?
check "conformance: a revision may hold any characters but spaces" '[ $rc -eq 1 ]'
# Each bad line 2 must fail for its own reason (the id is otherwise valid, so the sequence check cannot shadow it).
while IFS='|' read -r bad why; do
  printf 'conformance-check: id=C1 verdict=CONFORMS kind=between lanes=api@%s revision=r1 blockers=0 date=2026-12-10\n' "$A2" > "$cf/bad.md"
  echo "conformance-check: verdict=CONFORMS $bad revision=r1 blockers=0 date=2026-12-10" >> "$cf/bad.md"
  out=$(cfc gate --log "$cf/bad.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
  check "conformance: a bad record exits 2: $why" '[ $rc -eq 2 ] && printf %s "$out" | grep -qF "bad.md:2: " && printf %s "$out" | grep -qF "$why"'
done <<EOF
id=C2 kind=between lanes=api@main|main is not a full commit id
id=C2 kind=between lanes=api@${A2:0:12}|${A2:0:12} is not a full commit id
id=C2 kind=between lanes=api@$A2,api@$A2|lane api is listed twice
id=C2 kind=between lanes=api@$A2 blockers=1|blockers is given twice
id=C2 kind=between lanes=api@$A2 reason=x|needs exactly id, verdict
id=C2 kind=between lanes=api@$A2 extra|'extra' is not key=value
kind=between lanes=api@$A2|needs exactly id, verdict
id=C1 kind=between lanes=api@$A2|out of sequence, expected C2
id=C2 kind=milestone:M,1 lanes=api@$A2|kind must be between or milestone
EOF
for bad in "blocker-update: id=C7 blockers=0 date=2026-12-10" "blocker-update: id=C1 blockers=² date=2026-12-10"; do
  printf 'conformance-check: id=C1 verdict=CONFORMS kind=between lanes=api@%s revision=r1 blockers=1 date=2026-12-10\n%s\n' "$A2" "$bad" > "$cf/bad.md"
  out=$(cfc gate --log "$cf/bad.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
  check "conformance: a bad blocker update exits 2 (${bad:16:5})" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "bad.md:2: "'
done
for bad in "--lanes api,api --id M9" "--lanes ,api --id M9" "--lanes api --id M\\ 1"; do
  out=$(eval cfc milestone --log "$cf/empty.md" --base "$B" --head "$M1" $bad 2>&1); rc=$?
  check "conformance: bad milestone names exit 2 ($bad)" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "^error: "'
done
out=$(cfc between --log "$cf/empty.md" --base "$B" --lane api="$A2" --start ap="$A2" 2>&1); rc=$?
check "conformance: a --start lane with no --lane tip exits 2" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "lane ap has no --lane tip"'
out=$(cfc between --log "$cf/empty.md" --base "$B" --lane "api,ui=HEAD" 2>&1); rc=$?
check "conformance: a lane name with a comma exits 2" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "^error: --lane: bad name"'
echo "conformance-check: id=C2 verdict=CONFORMS kind=between lanes=api@$A2 revision=r1 blockers=0 date=2026-12-10" > "$cf/bad.md"
out=$(cfc gate --log "$cf/bad.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: check ids out of sequence exit 2" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "out of sequence, expected C1"'
printf 'conformance-check: id=C1 verdict=CONFORMS kind=milestone:M1 lanes=api@%s revision=r1 blockers=0 date=2026-12-10\nconformance-check: id=C2 verdict=CONFORMS kind=between lanes=api@%s revision=r1 blockers=1 date=2026-12-10\n' "$M1" "$M1" > "$cf/nest.md"
out=$(cfc gate --log "$cf/nest.md" --id M1 --head "$M1" --lanes api --revision r1); rc=$?
check "conformance: a blocking check of another lane set at HEAD holds the gate" '[ $rc -eq 1 ] && printf %s "$out" | grep -q "1 in C2"'
for bad in "ID=C2 verdict=CONFORMS" "C2 verdict=CONFORMS kind=between" "id=C2 verdict=CONFORMS kind=between lanes=api@$M1 revision=r1 blockers=1 date=<YYYY-MM-DD>"; do
  printf 'conformance-check: id=C1 verdict=CONFORMS kind=milestone:M1 lanes=api@%s revision=r1 blockers=0 date=2026-12-10\nconformance-check: %s\n' "$M1" "$bad" > "$cf/bad.md"
  out=$(cfc gate --log "$cf/bad.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
  check "conformance: an unknown key or an unfilled date exits 2 (${bad:0:12})" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "bad.md:2: "'
done
out=$(cfc gate --log "$cf/nest.md" --log "$cf/empty.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: a second --log exits 2" '[ $rc -eq 2 ] && printf %s "$out" | grep -q -- "--log is given twice"'
out=$(cfc gate --log "$cf/nest.md" --id M1 --head "$M1" --lanes ui --lanes api --revision r1 2>&1); rc=$?
out2=$(cfc between --log "$cf/empty.md" --base "$B" --lane api="$A2" --affected "" --revision r2 2>&1); rc2=$?
check "conformance: an empty --affected exits 2 instead of meaning none" '[ $rc2 -eq 2 ]'
check "conformance: a repeated --lanes exits 2 instead of keeping the last" '[ $rc -eq 2 ] && printf %s "$out" | grep -q -- "--lanes is given twice"'
printf '\357\273\277conformance-check: id=C1 verdict=CONFORMS kind=milestone:M1 lanes=api@%s revision=r1 blockers=0 date=2026-12-10\n' "$M1" > "$cf/bom.md"
out=$(cfc gate --log "$cf/bom.md" --id M1 --head "$M1" --lanes api --revision r1); rc=$?
check "conformance: a byte-order mark does not hide the first record" '[ $rc -eq 0 ]'
printf '\377\376 not text\n' > "$cf/bin.md"
out=$(cfc gate --log "$cf/bin.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: notes that are not UTF-8 exit 2" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "not UTF-8 text"'
out=$( cd "$cf/r" && PATH=/var/empty "$(command -v python3)" "$bin/pl-conformance" gate --log "$cf/nest.md" --id M1 --head HEAD --lanes api --revision r1 2>&1 ); rc=$?
check "conformance: git missing from PATH exits 2" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "cannot run git"'
( cd "$cf/r" && git tag amb "$M1" && git branch amb "$M1b" )
out=$(cfc gate --log "$cf/nest.md" --id M1 --head amb --lanes api --revision r1 2>&1); rc=$?
check "conformance: a name that is both a branch and a tag exits 2" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "amb names more than one ref"'
# Only a bare line is a record; anything else that looks like one exits 2, so it never closes or hides a blocker.
c1="conformance-check: id=C1 verdict=CONFORMS kind=milestone:M1 lanes=api@$M1 revision=r1 blockers=1 date=2026-12-10"
c2="conformance-check: id=C2 verdict=DRIFTING kind=between lanes=api@$M1 revision=r1 blockers=1 date=2026-12-10"
bu="blocker-update: id=C1 blockers=0 date=2026-12-10"
ls=$(printf '\342\200\250')  # U+2028, a line separator to Python's splitlines but not to the notes
n=0
while IFS= read -r l; do
  n=$((n+1)); printf '%s\n%s\n' "$c1" "$l" > "$cf/nb$n.md"
  out=$(cfc gate --log "$cf/nb$n.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
  check "conformance: a line that is not a bare record exits 2 ($l)" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "nb$n.md:2: "'
done <<EOF
- $bu
1. > $bu
- [x] $bu
- [	] $c2
-$bu
+ \`$bu\`
\`\`$bu\`\`
\`>\` $bu\`\`
$bu\`\`
conformance-check:\` ${c2#conformance-check: }
**blocker-update:** ${bu#blocker-update: }
record as (C2 is the next id now): $c2
- \`conformance-check:\` ${c2#conformance-check: }
\`conformance-check:\` \`${c2#conformance-check: }\`
- conformance-check: verdict=DRIFTING id=C2 kind=${c2#*kind=}
Fixed: conformance-check: verdict=DRIFTING id=C2 kind=${c2#*kind=}
- conformance-check: id =C2 verdict=${c2#*verdict=}
  $bu
**conformance-check**: ${c2#conformance-check: }
- \`conformance-check\`: ${c2#conformance-check: }
_blocker-update_: ${bu#blocker-update: }
conformance-check : ${c2#conformance-check: }
conformance-check ${c2#conformance-check: }
Conformance-Check: ${c2#conformance-check: }
Example only: ${ls}$bu
\`\`\`$bu
EOF
printf '%s\n- note\r%s\n' "$c1" "$bu" > "$cf/cr.md"
out=$(cfc gate --log "$cf/cr.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: a lone carriage return does not start a record" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "cr.md:2: "'
printf '%s\r\n%s\r\n' "${c1%blockers=1 date=2026-12-10}blockers=0 date=2026-12-10" "$c2" > "$cf/crlf.md"
out=$(cfc gate --log "$cf/crlf.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: CRLF notes read like LF notes" '[ $rc -eq 1 ] && printf %s "$out" | grep -q "1 in C2"'
printf '%s\n- conformance-check:\n  %s\n' "$c1" "${c2#conformance-check: }" > "$cf/wrap.md"
out=$(cfc gate --log "$cf/wrap.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: a record wrapped after its prefix exits 2 on its fields" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "wrap.md:3: a line with id="'
printf '%s\n%s\n' '```` ``` ```` fences never wrap records.' "${c1%blockers=1 date=2026-12-10}blockers=0 date=2026-12-10" > "$cf/span3.md"
out=$(cfc gate --log "$cf/span3.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: an inline span of backticks opens no fence" '[ $rc -eq 0 ] && printf %s "$out" | grep -q "^READY"'
printf '%s\n' "$c1" '```notes``` updated below.' '```' "$bu" '```' > "$cf/flip.md"
out=$(cfc gate --log "$cf/flip.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: an inline span never flips a later fence into records" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "flip.md:4: .*code fence"'
printf '%s\n' "$c1" '```text' "$bu" '```' > "$cf/fence.md"
out=$(cfc gate --log "$cf/fence.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: a record quoted in a code fence exits 2, never clears a blocker" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "fence.md:3: .*code fence"'
printf '%s\n' "$c1" '~~~' 'conformance-check: lines go here' '~~~' "$bu" > "$cf/fence2.md"
out=$(cfc gate --log "$cf/fence2.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: a fence with prose only is read past, and a record after it counts" '[ $rc -eq 0 ] && printf %s "$out" | grep -q "^READY"'
printf '%s\n' "$c1" '- ```text' '  sample' '  ```' '' '```' "$bu" '```' > "$cf/listfence.md"
out=$(cfc gate --log "$cf/listfence.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: a fence opened in a list item never flips a later fence into records" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "listfence.md:7: .*code fence"'
printf '%s\n' "$c1" '```text' "$(printf '``` \302\240')" "$bu" '```' > "$cf/nbsp.md"
out=$(cfc gate --log "$cf/nbsp.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: a no-break space after a fence marker does not close the fence" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "nbsp.md:4: .*code fence"'
printf '%s\n' "$c1" '- ```text' '  sample' '  ```' "$bu" > "$cf/listfence2.md"
out=$(cfc gate --log "$cf/listfence2.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: a record after a fence in a list item stops the script (the two fence readings differ)" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "listfence2.md:5: .*code fence"'
printf '%s\n' "${c1%blockers=1 date=2026-12-10}blockers=0 date=2026-12-10" '**blocker-update:** was corrected above.' '` blocker-update: ` was corrected above.' '- `conformance-check:` line 8 had a misspelled verdict' '- `` conformance-check: `` was fixed on line 1.' 'Notes may mention conformance-check: and milestone-accepted: lines freely.' '## conformance-check:' 'Fixed the line above (`conformance-check:`).' > "$cf/full.md"
out=$(cfc gate --log "$cf/full.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: prose that names a record kind with no = after it is not a record" '[ $rc -eq 0 ] && printf %s "$out" | grep -q "^READY"'
( cd "$cf/r" && git branch "$M1" "$M1b" 2>/dev/null )
out=$(cfc gate --log "$cf/full.md" --id M1 --head "$M1" --lanes api --revision r1 2>&1); rc=$?
check "conformance: a full commit id is accepted even when a branch shares its spelling" '[ $rc -eq 0 ] && printf %s "$out" | grep -q "^READY"'
( cd "$cf/r" && git branch -D "$M1" >/dev/null 2>&1 )
# A partial clone never fetches a recorded commit it lacks: the script stays offline.
( cd "$cf/r" && git config uploadpack.allowFilter true ) && git clone -q --filter=blob:none "file://$cf/r" "$cf/pc" 2>/dev/null
( cd "$cf/r" && git switch -q main && echo z >> base && git commit -qam later )
Z=$(cfg rev-parse HEAD); packs=$(ls "$cf/pc/.git/objects/pack" | wc -l)
echo "conformance-check: id=C1 verdict=CONFORMS kind=milestone:M9 lanes=api@$Z revision=r1 blockers=0 date=2026-12-10" > "$cf/pc.md"
out=$( cd "$cf/pc" && pl-conformance gate --log "$cf/pc.md" --id M9 --head HEAD --lanes api --revision r1 2>&1 ); rc=$?
check "conformance: a partial clone missing a recorded commit exits 2 without fetching" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "is not a commit here" && [ "$(ls "$cf/pc/.git/objects/pack" | wc -l)" -eq $packs ]'
git clone -q --depth 1 "file://$cf/r" "$cf/sh" 2>/dev/null
out=$( cd "$cf/sh" && pl-conformance milestone --log "$cf/empty.md" --base HEAD --id M --head HEAD --lanes api 2>&1 ); rc=$?
check "conformance: a shallow clone exits 2 for a listing" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "shallow clone"'
# A git error while walking history exits 2; it never becomes an empty range.
git init -q -b main "$cf/broken"; ( cd "$cf/broken" && git config user.email t@t && git config user.name t &&
  echo 1 > f && git add f && git commit -qm c1 && git switch -qc side && echo s > s && git add s && git commit -qm s1 &&
  git switch -q main && echo 2 >> f && git commit -qam c2 )
C1=$(git -C "$cf/broken" rev-parse main~1); S1=$(git -C "$cf/broken" rev-parse side); C2=$(git -C "$cf/broken" rev-parse main)
rm -f "$cf/broken/.git/objects/${C1:0:2}/${C1:2}"
echo "milestone-accepted: id=S head=$S1 lanes=api date=2026-12-10" > "$cf/br.md"
out=$( cd "$cf/broken" && pl-conformance milestone --log "$cf/br.md" --base "$C2" --id M --head "$C2" --lanes api 2>&1 ); rc=$?
check "conformance: a git error while walking history exits 2" '[ $rc -eq 2 ] && printf %s "$out" | grep -q "^error: git "'
rm -rf "$cf"

# Manifests and profiles parse, and both manifests agree on identity.
check "manifests and profiles are valid JSON" '(for f in "$plugin"/.claude-plugin/plugin.json "$plugin"/.codex-plugin/plugin.json "$plugin"/profiles/*.json "$plugin"/../.claude-plugin/marketplace.json "$plugin"/../.agents/plugins/marketplace.json; do python3 -m json.tool "$f" >/dev/null || exit 1; done)'
check "Claude and Codex manifests share name and version" 'python3 -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); sys.exit(not (a[\"name\"]==b[\"name\"]==\"delivery-workflow-t3\" and a[\"version\"]==b[\"version\"]))" "$plugin/.claude-plugin/plugin.json" "$plugin/.codex-plugin/plugin.json"'
check "profile routes use known providers and templates" 'python3 "$here/check-profiles.py" >/dev/null'
# A changed copy of default.json must fail the shipped-profile checks (H10, H11, A11, completeness).
pm="$(mktemp -d)"
bad_profile() { python3 -c "import json,sys; p=json.load(open(sys.argv[1])); exec(sys.argv[2]); json.dump(p,open(sys.argv[3],'w'))" "$plugin/profiles/default.json" "$1" "$pm/default.json"; out=$(python3 "$here/check-profiles.py" "$pm"); rc=$?; [ $rc -eq 1 ] && printf %s "$out" | grep -q "$2"; }
check "an implementer off the orchestrator's provider is reported" 'bad_profile "p[\"implementer\"][\"routine\"][\"provider\"]=\"claudeAgent\"" "implementer.routine: provider claudeAgent is not the orchestrator"'
check "a consultant on the planner's provider is reported" 'bad_profile "p[\"consultants\"][\"deep\"][\"provider\"]=\"claudeAgent\"" "consultants.deep: on the planner"'
check "a consultant that is not Astra or Fable at high is reported" 'bad_profile "p[\"consultants\"][\"deep\"][\"model\"]=\"gpt-6-luna\"" "consultants.deep: gpt-6-luna is not the H11 consultant"'
check "an orchestrator on the planner's provider is reported in default (H12)" 'bad_profile "p[\"roles\"][\"orchestrator\"]=dict(p[\"roles\"][\"owner\"], template=\"t3-implementation-orchestrator\")" "default.roles: planner claudeAgent and orchestrator claudeAgent"'
check "a copy of default shipped as codex-planner is reported (H12 direction)" 'cp "$plugin/profiles/default.json" "$pm/codex-planner.json"; out=$(python3 "$here/check-profiles.py" "$pm"); rc=$?; rm "$pm/codex-planner.json"; [ $rc -eq 1 ] && printf %s "$out" | grep -q "codex-planner.roles: planner claudeAgent and orchestrator codex, H12 wants codex and claudeAgent"'
check "a missing implementer fallback is reported" 'bad_profile "del p[\"implementer\"][\"fallback\"]" "implementer.fallback: missing"'
check "an owner off the planner's provider is reported" 'bad_profile "p[\"roles\"][\"owner\"]=dict(p[\"roles\"][\"orchestrator\"], template=\"t3-delivery-owner\")" "roles.owner: provider codex is not the planner"'
check "an empty planning_worker is reported" 'bad_profile "p[\"planning_worker\"]={}" "planning_worker: not a complete route"'
check "a missing openai reviewer group is reported" 'bad_profile "del p[\"verifier\"][\"by_author\"][\"openai\"]" "by_author.openai.ordinary: missing"'
check "a writable second opinion is reported (H18)" 'bad_profile "p[\"verifier\"][\"second\"][\"readOnly\"]=False" "verifier.second: must be a read-only pl-verifier route"'
check "a second opinion without a provider is reported (H18)" 'bad_profile "del p[\"verifier\"][\"second\"][\"provider\"]" "verifier.second: not a complete route"'
check "a second consultant without a provider is reported (H18)" 'bad_profile "del p[\"consultants\"][\"second\"][\"provider\"]" "consultants.second: not a complete route"'
check "a second opinion that is not a route object is reported (H18)" 'bad_profile "p[\"verifier\"][\"second\"]=\"neon\"" "verifier.second: not a complete route"'
check "a second opinion set to null is reported (H18)" 'bad_profile "p[\"verifier\"][\"second\"]=None" "verifier.second: not a complete route"'
check "a second consultant on a non-planner route is reported (H18)" 'bad_profile "p[\"consultants\"][\"second\"][\"template\"]=\"pl-verifier\"" "consultants.second: must be a read-only pl-planner route"'
check "a Codex consultant with the Claude effort key is reported" 'bad_profile "o=p[\"consultants\"][\"deep\"][\"options\"]; o[\"effort\"]=o.pop(\"reasoningEffort\")" "consultants.deep: gpt-6.2-astra is not the H11 consultant"'
check "a reviewer route without a provider is reported" 'bad_profile "del p[\"verifier\"][\"by_author\"][\"other\"][\"ordinary\"][\"provider\"]" "by_author.other.ordinary: not a complete route"'
cp "$pm/default.json" "$pm/my-override.json"; rm "$pm/default.json"
check "a custom profile may carry a human-named override" 'python3 "$here/check-profiles.py" "$pm" >/dev/null'
rm -rf "$pm"
check "profile keys named in skills exist in default.json" 'python3 "$here/check-profile-keys.py"'
check "profile-key checker reports typos (self-test)" 'python3 "$here/check-profile-keys.py" --self-test >/dev/null'
# Frontmatter of agents and skills: an unquoted plain value must not contain ": " or " #" (YAML would reject or cut it).
fm_check() { python3 - "$@" <<'PY'
import sys, re
bad = 0
for f in sys.argv[1:]:
    parts = open(f).read().split("\n---")
    if not parts[0].startswith("---"): continue
    key = None  # the key whose unquoted plain value may continue on indented lines
    for line in parts[0][3:].splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            key, value = m.group(1), m.group(2)
            if value[:1] in ("\"", "'", "[", "{", ">", "|"):
                key = None; continue
        elif key and line[:1] in (" ", "\t"):
            value = line.strip()
        else:
            key = None; continue
        if ": " in value or value.endswith(":") or " #" in value:
            print(f"{f}: {key} has an unquoted ': ' or ' #'"); bad += 1
sys.exit(1 if bad else 0)
PY
}
check "agent and skill frontmatter values parse as YAML" 'fm_check "$plugin"/agents/*.md "$plugin"/skills/*/SKILL.md'
fmt="$(mktemp -d)"; printf -- "---\nname: x\ndescription: a (default: b)\n---\n" > "$fmt/bad.md"
check "frontmatter check reports an unquoted colon (self-test)" '! fm_check "$fmt/bad.md" >/dev/null'
printf -- "---\nname: x\ndescription: a long line\n  with default: b\n---\n" > "$fmt/cont.md"
printf -- "---\nname: x\ndescription: a long line\n  with a # literal suffix\n---\n" > "$fmt/hash.md"
printf -- "---\nname: x\ndescription: >-\n  folded, default: fine\ntools: [\"Read\"]\n---\n" > "$fmt/ok.md"
check "frontmatter check reports a colon or # on a continuation line (self-test)" '! fm_check "$fmt/cont.md" >/dev/null && ! fm_check "$fmt/hash.md" >/dev/null'
check "frontmatter check accepts a folded value (self-test)" 'fm_check "$fmt/ok.md"'
rm -rf "$fmt"
check "every role skill has a Codex openai.yaml without implicit invocation" '(for s in t3-roadmap-planner t3-delivery-owner t3-implementation-orchestrator; do grep -q "allow_implicit_invocation: false" "$plugin/skills/$s/agents/openai.yaml" || exit 1; done)'

check "review metrics count only real T3 role transcripts (self-test)" 'python3 -I "$plugin/../maintenance/tools/dw3-metrics.py" --self-test >/dev/null'

[ $fails -eq 0 ] && echo "all passed" || { echo "$fails failed"; exit 1; }
