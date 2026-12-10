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
