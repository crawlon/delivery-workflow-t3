#!/usr/bin/env python3
"""dw3-metrics: metadata-only metrics for delivery-workflow-t3 role threads.

Scans the transcripts T3 threads leave on disk, changed since a given time:
  - Claude threads: ~/.claude/projects/**/*.jsonl (subagents included)
  - Codex threads:  ~/.codex/sessions/**/*.jsonl and ~/.codex/archived_sessions/
    (T3 moves a settled Codex thread's session to the archive)
keeps those where a T3 role skill was actually used (a release pin or a role
skill's path), and prints one JSON record per transcript. Output carries no
prompt text except the first line of messages that start with a known role tag.

Each record has a `kind` from its first real user message: `role` (a role
launch or a /delivery-workflow-t3: command), `worker` (an implementation or
review brief; `job` says which), or `other` (a human's own session that only
talks about the roles, such as a release or smoke-setup session). A Claude
subagent of a role is a worker; of a human's own session, other. `tokens` are those of messages at or
after --since; `session_tokens` cover the whole transcript. `totals` sums
`tokens` by kind and provider, so `other` never mixes into delivery figures.
Codex's own approval reviewer (`codex-auto-review`) is skipped. Usage:

  dw3-metrics.py --since 2026-12-03T00:00:00Z [--claude-root DIR] [--codex-root DIR ...]
  dw3-metrics.py --self-test
"""
import argparse, collections, datetime as dt, glob, json, os, re, sys

# Only the T3 edition counts. Role names alone also match the Claude and Codex
# editions' runs, and the bare plugin name is in every Claude session's skill
# list once the plugin is installed (review 2026-12-07: 352 matches, 38 real).
# So a transcript must carry a launch prompt's release pin or a role skill's path.
# Tool calls count too (a role or worker reading its SKILL.md or agent file).
MARKERS = ("Release pin: delivery-workflow-t3", "skills/t3-roadmap-planner/",
           "skills/t3-delivery-owner/", "skills/t3-implementation-orchestrator/",
           "delivery-workflow-t3/agents/pl-")


# Sessions that work on this repository (reviews, releases) name skill paths
# too; they are maintenance, not deliveries. Skip a session whose working
# directory is the repository or one of its T3 worktrees, and a scheduled
# review started anywhere (its prompt's first words). A review run from some
# other folder with a hand-written prompt still counts: say so in the report.
SKIP_CWD = (os.path.expanduser("~/dev/delivery-workflow-t3"),
            os.path.expanduser("~/.t3/worktrees/delivery-workflow-t3/"))
SKIP_TEXT = ("You run the twice-weekly review of the user's T3 Code plugin",)


def note_cwd(r, cwd):
    if isinstance(cwd, str) and (cwd == SKIP_CWD[0] or cwd.startswith(SKIP_CWD[0] + "/")
                                 or cwd.startswith(SKIP_CWD[1])):
        r["maintenance"] = True


def note_call(r, args):
    """Relevance only: a tool call whose arguments name a marker."""
    s = args if isinstance(args, str) else json.dumps(args)
    if any(m in s for m in MARKERS):
        r["relevant"] = True
ROLE = re.compile(r"\b(Planner|Owner|Orchestrator)-[A-Za-z0-9-]+-g\d+\b")
TAGS = re.compile(r"^(ACK|CONTINUE|DECISION NEEDED|BLOCKED|NO ACTION|HANDOFF_DUE|"
                  r"PHASE \S+ GREEN|PLAN COMPLETE|CONFORMANCE DUE|VERDICT: \S+)")


def ts(s):
    try:
        return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def texts(content):
    if isinstance(content, str):
        return [content]
    out = []
    if isinstance(content, list):
        for b in content:
            if isinstance(b, dict):
                t = b.get("text") or b.get("input_text") or b.get("output_text")
                if isinstance(t, str):
                    out.append(t)
    return out


def new_record(path, provider):
    return {"file": path, "provider": provider, "first": None, "last": None,
            "roles": collections.Counter(), "tags": collections.Counter(),
            "models": collections.Counter(), "tokens": {}, "session_tokens": {},
            "compactions": 0, "messages": 0, "relevant": False, "opening": None}


# The first real user message decides the kind. Skip harness preambles
# (system reminders, Codex AGENTS.md and environment blocks) and T3's
# "[T3 Code: the agent in T3 thread ... sent this message, not the user.]" line.
T3_PREFIX = re.compile(r"^\[T3 Code: [^\]]*\]\s*")
ROLE_START = re.compile(r"Release pin: delivery-workflow-t3|/delivery-workflow-t3:t3-|"
                        r"\$t3-(roadmap-planner|delivery-owner|implementation-orchestrator)\b|"
                        r"\bYou are (Planner|Owner|Orchestrator)-[A-Za-z0-9-]+-g\d+")
REVIEW_START = re.compile(r"agents/pl-verifier|Act as the review sub-agent|fresh read-only verifier")
WORKER_START = re.compile(r"agents/pl-(implementer|planner|ui-reviewer)|Act as the implementation sub-agent")


def note_opening(r, text):
    if r["opening"] is not None:
        return
    t = T3_PREFIX.sub("", text.lstrip())
    if not t or t.startswith("# AGENTS.md instructions") or (
            t.startswith("<") and not t.startswith("<command-")):
        return
    r["opening"] = t[:4000]


def classify(r):
    t = r.pop("opening", None) or ""
    if ROLE_START.search(t):
        return "role", None
    if REVIEW_START.search(t):
        return "worker", "review"
    if WORKER_START.search(t):
        return "worker", "implement"
    return "other", None


def note_text(r, text):
    if any(text.lstrip().startswith(m) for m in SKIP_TEXT):
        r["maintenance"] = True
    if any(m in text for m in MARKERS):
        r["relevant"] = True
    for m in ROLE.finditer(text):
        r["roles"][m.group(0)] += 1
    first = text.lstrip().split("\n", 1)[0]
    m = TAGS.match(first)
    if m:
        r["tags"][m.group(1).split(":")[0]] += 1


def stamp(r, t):
    t = ts(t) if t else None
    if t:
        r["first"] = min(r["first"], t) if r["first"] else t
        r["last"] = max(r["last"], t) if r["last"] else t


def scan_claude(path, since=None):
    r = new_record(path, "claude")
    tok, win = collections.Counter(), collections.Counter()
    seen = set()
    for line in open(path, errors="replace"):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        stamp(r, o.get("timestamp"))
        note_cwd(r, o.get("cwd"))
        if o.get("subtype") == "compact_boundary":
            r["compactions"] += 1
        msg = o.get("message") if isinstance(o.get("message"), dict) else None
        if not msg:
            continue
        for t in texts(msg.get("content")):
            note_text(r, t)
            if o.get("type") == "user":
                note_opening(r, t)
        if isinstance(msg.get("content"), list):
            for b in msg["content"]:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    note_call(r, b.get("input"))
        if o.get("type") == "assistant":
            r["messages"] += 1
            if msg.get("model"):
                r["models"][msg["model"]] += 1
            u = msg.get("usage") or {}
            mid = msg.get("id")
            if u and mid not in seen:
                seen.add(mid)
                t = ts(o.get("timestamp")) if o.get("timestamp") else None
                for k in ("input_tokens", "output_tokens", "cache_read_input_tokens",
                          "cache_creation_input_tokens"):
                    tok[k] += int(u.get(k) or 0)
                    if since is None or (t and t >= since):
                        win[k] += int(u.get(k) or 0)
    r["session_tokens"], r["tokens"] = dict(tok), dict(win)
    return r


def scan_codex(path, since=None):
    r = new_record(path, "codex")
    before = {}
    for line in open(path, errors="replace"):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        stamp(r, o.get("timestamp"))
        p = o.get("payload") or {}
        typ, ptyp = o.get("type"), p.get("type")
        if typ in ("session_meta", "turn_context"):
            note_cwd(r, p.get("cwd"))
        if typ == "compacted" or ptyp in ("context_compacted", "compacted"):
            r["compactions"] += 1
        if typ == "turn_context" and p.get("model"):
            r["models"][p["model"]] += 1
        if typ == "event_msg" and ptyp == "token_count":
            total = ((p.get("info") or {}).get("total_token_usage")) or {}
            if total:
                total = {k: v for k, v in total.items() if isinstance(v, int)}
                t = ts(o.get("timestamp")) if o.get("timestamp") else None
                if since is not None and t and t < since:
                    before = total
                r["session_tokens"] = total
        if typ == "response_item" and ptyp in ("function_call", "custom_tool_call"):
            note_call(r, p.get("arguments") or p.get("input") or "")
        if typ == "response_item" and ptyp == "message":
            if p.get("role") == "assistant":
                r["messages"] += 1
            for t in texts(p.get("content")):
                note_text(r, t)
                if p.get("role") == "user":
                    note_opening(r, t)
    # Codex counts are cumulative: the window is the last total minus the
    # last total before --since.
    r["tokens"] = {k: v - before.get(k, 0) for k, v in r["session_tokens"].items()}
    return r


def subagent_parent(path):
    """A Claude subagent lives in <session>/subagents/; its parent is <session>.jsonl."""
    d = os.path.dirname(path)
    if os.path.basename(d) == "subagents":
        return os.path.dirname(d) + ".jsonl"
    return None


def collect(since, claude_roots, codex_roots):
    cutoff = since.timestamp()
    out, kinds = [], {}
    for roots, fn in ((claude_roots, scan_claude), (codex_roots, scan_codex)):
        for root in roots:
            for path in glob.glob(os.path.join(root, "**", "*.jsonl"), recursive=True):
                try:
                    if os.path.getmtime(path) < cutoff:
                        continue
                    r = fn(path, since)
                except OSError as e:
                    out.append({"file": path, "error": str(e)})
                    continue
                kind, job = classify(r)
                if fn is scan_claude:
                    kinds[path] = kind
                if not r["relevant"] or r.pop("maintenance", False) or not r["last"] or r["last"] < since:
                    continue
                if r["models"] and set(r["models"]) <= {"codex-auto-review"}:
                    continue
                if not any(r["tokens"].values()):
                    continue  # touched in the window (T3 settles old threads) but no work
                r.pop("relevant")
                r["kind"], r["job"] = kind, job
                r["first"], r["last"] = r["first"].isoformat(), r["last"].isoformat()
                for k in ("roles", "tags", "models"):
                    r[k] = dict(r[k])
                out.append(r)
    for r in out:
        parent = subagent_parent(r.get("file", ""))
        if parent and "kind" in r:
            if parent not in kinds and os.path.exists(parent):
                p = scan_claude(parent)
                p.pop("maintenance", None)
                kinds[parent] = classify(p)[0]
            # A subagent of a human's own session is "other"; of a role, a worker.
            if kinds.get(parent) == "other":
                r["kind"], r["job"] = "other", None
            elif r["kind"] != "worker":
                r["kind"], r["job"] = "worker", r["job"] or "implement"
    totals = collections.defaultdict(collections.Counter)
    for r in out:
        if "kind" in r:
            totals["%s/%s" % (r["kind"], r["provider"])].update(r["tokens"])
    out.sort(key=lambda r: r.get("first") or "")
    return out, {k: dict(v) for k, v in sorted(totals.items())}


def self_test():
    import tempfile
    since = ts("2026-12-03T00:00:00Z")
    def line(text, cwd="/Users/x/dev/dw3-smoke", t="2026-12-04T10:00:00Z", typ="user", usage=None, mid=None):
        o = {"type": typ, "timestamp": t, "cwd": cwd,
             "message": {"role": typ, "content": text}}
        if usage:
            o["message"].update(id=mid, model="claude-opus-5-5", usage=usage)
        return json.dumps(o) + "\n"
    def write(d, name, *lines):
        os.makedirs(os.path.dirname(os.path.join(d, name)), exist_ok=True)
        with open(os.path.join(d, name), "w") as f:
            f.writelines(lines)
    fails = []
    def expect(what, ok):
        if not ok:
            fails.append(what)
    with tempfile.TemporaryDirectory() as d:
        cl, cx = os.path.join(d, "claude"), os.path.join(d, "archived")
        cases = {"listing": "skills: delivery-workflow-t3:t3-roadmap-planner, delivery-workflow-t3:pl-verifier",
                 "pin": "You are Owner-x-g1. Release pin: delivery-workflow-t3 1.5.0 at /p",
                 "path": "Read /p/delivery-workflow-t3/skills/t3-delivery-owner/SKILL.md now",
                 "worker": [{"type": "tool_use", "name": "Read",
                             "input": {"file_path": "/p/delivery-workflow-t3/agents/pl-verifier.md"}}]}
        for name, text in cases.items():
            write(cl, name + ".jsonl", line(text))
        write(cl, "review.jsonl", line(cases["path"], cwd=SKIP_CWD[0]))
        write(cl, "scheduled.jsonl", line(SKIP_TEXT[0] + " ... skills/t3-delivery-owner/", cwd="/tmp"))
        write(cl, "lookalike.jsonl", line(cases["pin"], cwd=SKIP_CWD[0] + "-smoke"))
        got = {os.path.basename(p)[:-6] for p in glob.glob(os.path.join(cl, "*.jsonl"))
               if scan_claude(p)["relevant"] and not scan_claude(p).get("maintenance")}
        expect("relevance %s" % sorted(got), got == {"pin", "path", "worker", "lookalike"})
        # Kinds and window tokens.
        u = {"input_tokens": 10, "output_tokens": 5}
        write(cl, "human.jsonl",
              line("<system-reminder>scratch</system-reminder>"),
              line("Why did round 4 skip skills/t3-delivery-owner/ checks?"),
              line("ok", typ="assistant", t="2026-12-02T10:00:00Z", usage=u, mid="a"),
              line("ok", typ="assistant", t="2026-12-04T10:00:00Z", usage=u, mid="b"),
              line("ok", typ="assistant", t="2026-12-04T10:00:00Z", usage=u, mid="b"))
        work = line("ok", typ="assistant", usage=u, mid="w")
        write(cl, "role.jsonl", line('[T3 Code: the agent in T3 thread "x" sent this message, not the user.]\n\n' + cases["pin"]), work)
        write(cl, "verify.jsonl", line("Act as the review sub-agent for this task. First read /p/delivery-workflow-t3/agents/pl-verifier.md"), work)
        write(cl, "role/subagents/agent-1.jsonl", line("Implement P1. Read /p/delivery-workflow-t3/agents/pl-implementer.md"), work)
        write(cl, "idle.jsonl", line(cases["pin"]), line("ok", typ="assistant", t="2026-12-02T10:00:00Z", usage=u, mid="i"),
              line("settled", t="2026-12-04T10:00:00Z"))
        # Codex archive: cumulative counts, one auto-review rollout.
        def cx_line(t, typ, payload):
            return json.dumps({"timestamp": t, "type": typ, "payload": payload}) + "\n"
        def cx_tok(t, n):
            return cx_line(t, "event_msg", {"type": "token_count", "info": {"total_token_usage": {"total_tokens": n}}})
        write(cx, "rollout-a.jsonl",
              cx_line("2026-12-02T10:00:00Z", "turn_context", {"model": "gpt-6.2-sol", "cwd": "/x"}),
              cx_line("2026-12-02T10:00:00Z", "response_item", {"type": "message", "role": "user", "content": [{"type": "input_text", "text": "# AGENTS.md instructions\n..."}]}),
              cx_line("2026-12-02T10:00:01Z", "response_item", {"type": "message", "role": "user", "content": [{"type": "input_text", "text": "Act as the implementation sub-agent for this task. Read /p/delivery-workflow-t3/agents/pl-implementer.md"}]}),
              cx_tok("2026-12-02T10:01:00Z", 100), cx_tok("2026-12-04T10:00:00Z", 160))
        write(cx, "rollout-b.jsonl",
              cx_line("2026-12-04T10:00:00Z", "turn_context", {"model": "codex-auto-review", "cwd": "/x"}),
              cx_line("2026-12-04T10:00:00Z", "response_item", {"type": "message", "role": "user", "content": [{"type": "input_text", "text": cases["pin"]}]}))
        out, totals = collect(since, [cl], [cx])
        by = {os.path.relpath(r["file"], d): r for r in out}
        h = by.get("claude/human.jsonl", {})
        expect("human session is other", h.get("kind") == "other")
        expect("window tokens skip old and repeated messages", h.get("tokens", {}).get("input_tokens") == 10
               and h.get("session_tokens", {}).get("input_tokens") == 20)
        expect("role kind", by.get("claude/role.jsonl", {}).get("kind") == "role")
        expect("review worker", (by.get("claude/verify.jsonl", {}).get("kind"), by.get("claude/verify.jsonl", {}).get("job")) == ("worker", "review"))
        expect("a role's subagent is a worker", by.get("claude/role/subagents/agent-1.jsonl", {}).get("kind") == "worker")
        a = by.get("archived/rollout-a.jsonl", {})
        expect("archived Codex job found, window from cumulative counts", a.get("kind") == "worker" and a.get("tokens", {}).get("total_tokens") == 60)
        expect("codex-auto-review skipped", "archived/rollout-b.jsonl" not in by)
        expect("touched without work in the window skipped", "claude/idle.jsonl" not in by)
        expect("totals keep other apart", "other/claude" in totals and "worker/codex" in totals)
    ok = not fails
    print("self-test", "ok" if ok else "FAIL: %s" % "; ".join(fails))
    sys.exit(0 if ok else 1)


def main():
    if "--self-test" in sys.argv[1:]:
        self_test()
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", required=True)
    ap.add_argument("--claude-root", default=os.path.expanduser("~/.claude/projects"))
    ap.add_argument("--codex-root", action="append",
                    help="repeatable; default ~/.codex/sessions and ~/.codex/archived_sessions")
    a = ap.parse_args()
    since = ts(a.since)
    if not since:
        sys.exit("bad --since")
    codex_roots = a.codex_root or [os.path.expanduser("~/.codex/sessions"),
                                   os.path.expanduser("~/.codex/archived_sessions")]
    out, totals = collect(since, [a.claude_root], codex_roots)
    json.dump({"since": a.since, "totals": totals, "transcripts": out}, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
