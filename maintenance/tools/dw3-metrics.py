#!/usr/bin/env python3
"""dw3-metrics: metadata-only metrics for delivery-workflow-t3 role threads.

Scans the transcripts T3 threads leave on disk, changed since a given time:
  - Claude threads: ~/.claude/projects/**/*.jsonl
  - Codex threads:  ~/.codex/sessions/**/*.jsonl
keeps those where a T3 role skill was actually used (a release pin or a role
skill's path), and prints one JSON record per transcript. Output carries no prompt text except the first line of
messages that start with a known role tag. Usage:

  dw3-metrics.py --since 2026-12-03T00:00:00Z [--claude-root DIR] [--codex-root DIR]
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
            "models": collections.Counter(), "tokens": {}, "compactions": 0,
            "messages": 0, "relevant": False}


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


def scan_claude(path):
    r = new_record(path, "claude")
    tok = collections.Counter()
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
                for k in ("input_tokens", "output_tokens", "cache_read_input_tokens",
                          "cache_creation_input_tokens"):
                    tok[k] += int(u.get(k) or 0)
    r["tokens"] = dict(tok)
    return r


def scan_codex(path):
    r = new_record(path, "codex")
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
                r["tokens"] = {k: v for k, v in total.items() if isinstance(v, int)}
        if typ == "response_item" and ptyp in ("function_call", "custom_tool_call"):
            note_call(r, p.get("arguments") or p.get("input") or "")
        if typ == "response_item" and ptyp == "message":
            if p.get("role") == "assistant":
                r["messages"] += 1
            for t in texts(p.get("content")):
                note_text(r, t)
    return r


def self_test():
    import tempfile
    since = "2026-12-03T00:00:00Z"
    def line(text, cwd="/Users/x/dev/dw3-smoke"):
        return json.dumps({"type": "user", "timestamp": "2026-12-04T10:00:00Z", "cwd": cwd,
                           "message": {"role": "user", "content": text}}) + "\n"
    with tempfile.TemporaryDirectory() as d:
        cases = {"listing": "skills: delivery-workflow-t3:t3-roadmap-planner, delivery-workflow-t3:pl-verifier",
                 "pin": "You are Owner-x-g1. Release pin: delivery-workflow-t3 1.5.0 at /p",
                 "path": "Read /p/delivery-workflow-t3/skills/t3-delivery-owner/SKILL.md now",
                 "worker": [{"type": "tool_use", "name": "Read",
                             "input": {"file_path": "/p/delivery-workflow-t3/agents/pl-verifier.md"}}]}
        for name, text in cases.items():
            with open(os.path.join(d, name + ".jsonl"), "w") as f:
                f.write(line(text))
        with open(os.path.join(d, "review.jsonl"), "w") as f:
            f.write(line(cases["path"], cwd=SKIP_CWD[0]))
        with open(os.path.join(d, "scheduled.jsonl"), "w") as f:
            f.write(line(SKIP_TEXT[0] + " ... skills/t3-delivery-owner/", cwd="/tmp"))
        with open(os.path.join(d, "lookalike.jsonl"), "w") as f:
            f.write(line(cases["pin"], cwd=SKIP_CWD[0] + "-smoke"))
        got = {os.path.basename(p)[:-6] for p in glob.glob(os.path.join(d, "*.jsonl"))
               if scan_claude(p)["relevant"] and not scan_claude(p).get("maintenance")}
    ok = got == {"pin", "path", "worker", "lookalike"}
    print("self-test", "ok" if ok else "FAIL: matched %s" % sorted(got))
    sys.exit(0 if ok else 1)


def main():
    if "--self-test" in sys.argv[1:]:
        self_test()
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", required=True)
    ap.add_argument("--claude-root", default=os.path.expanduser("~/.claude/projects"))
    ap.add_argument("--codex-root", default=os.path.expanduser("~/.codex/sessions"))
    a = ap.parse_args()
    since = ts(a.since)
    if not since:
        sys.exit("bad --since")
    cutoff = since.timestamp()
    out = []
    for root, fn in ((a.claude_root, scan_claude), (a.codex_root, scan_codex)):
        for path in glob.glob(os.path.join(root, "**", "*.jsonl"), recursive=True):
            try:
                if os.path.getmtime(path) < cutoff:
                    continue
                r = fn(path)
            except OSError as e:
                out.append({"file": path, "error": str(e)})
                continue
            if not r["relevant"] or r.pop("maintenance", False) or not r["last"] or r["last"] < since:
                continue
            r.pop("relevant")
            r["first"], r["last"] = r["first"].isoformat(), r["last"].isoformat()
            for k in ("roles", "tags", "models"):
                r[k] = dict(r[k])
            out.append(r)
    out.sort(key=lambda r: r.get("first") or "")
    json.dump({"since": a.since, "transcripts": out}, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
