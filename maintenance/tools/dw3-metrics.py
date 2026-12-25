#!/usr/bin/env python3
"""dw3-metrics: metadata-only metrics for delivery-workflow-t3 role threads.

Scans the transcripts T3 threads leave on disk, changed since a given time:
  - Claude threads: ~/.claude/projects/**/*.jsonl (subagents included)
  - Codex threads:  ~/.codex/sessions/**/*.jsonl and ~/.codex/archived_sessions/
    (T3 moves a settled Codex thread's session to the archive)
keeps those where a T3 role skill was actually used (a release pin or a role
skill's path), and prints one JSON record per transcript by default.
--role-start FILE ISO splits a verified appointment into two records.
Session counts then cover each segment. The boundary belongs to the role.
The override affects direct usage only, not inferred child lineage. Output carries no
prompt text except the first line of messages that start with a known role tag.

Each record has a `kind` from its first real user message: `role` (a role
launch or a /delivery-workflow-t3: command), `worker` (an implementation or
review brief; `job` says which), or `other` (a human's own session that only
talks about the roles, such as a release or smoke-setup session). A Claude
subagent of a role is a worker; of a human's own session, other. `tokens` are those of messages at or
after --since; `session_tokens` cover the whole transcript. `totals` sums
`tokens` by kind and provider, so `other` never mixes into delivery figures.
A Codex native sub-agent of a role or worker (its session names the parent
thread), a session T3 opens with a context handoff naming a role thread (a
provider switch), and a job a role's delegated thread sent are delivery too.
Codex's own approval reviewer (`codex-auto-review`) is skipped. Usage:

  window_compactions counts dated markers in [since, until). compactions
  counts all markers through that cutoff. Supply --role-thread-id only for
  each independently verified T3 role identity.

  dw3-metrics.py [--until ISO] [--role-thread-id ID ...] --since 2026-12-03T00:00:00Z [--claude-root DIR] [--codex-root DIR ...]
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
            "compactions": 0, "window_compactions": 0, "messages": 0, "relevant": False, "opening": None}


# The first real user message decides the kind. Skip harness preambles
# (system reminders, Codex AGENTS.md and environment blocks) and T3's
# "[T3 Code: the agent in T3 thread ... sent this message, not the user.]" line.
T3_PREFIX = re.compile(r"^\[T3 Code: [^\]]*\]\s*")
# The thread that sent the opening message. A delegated task's thread id
# carries its client request slug, which names the role that launched it
# ("...delegate-task%3Aorchestrator-ateam-hermes-g11"); a planner the human
# started has a bare UUID and says nothing.
SENDER = re.compile(r'^\[T3 Code: the agent in T3 thread "([^"]+)"')
ROLE_TID = re.compile(r"delegate-task(?:%3A|:)[^\s\"]*?(orchestrator|owner|planner)-", re.I)
# A provider switch (t3_thread_configure) starts a new session that opens with
# T3's context handoff naming the thread; it is the same role.
HANDOFF = re.compile(r"^Context handoff \([^)]*\):\s*[^\n]*?\bThread: ([^\s.]+(?:\.[^\s.]+)*)")
# T3's header on a delegated task's brief ("Act as the review sub-agent ...").
TASK_HEADER = re.compile(r"^Act as the [a-z]+ sub-agent for this task")
# Strongest evidence first. A role launch names the role ("You are Owner-x-g1")
# or is a /delivery-workflow-t3: command; a worker brief names its agent file.
# Only then the release pin (worker briefs may carry it too), then T3's
# generic "Act as the ... sub-agent" header, which role launches also carry.
ROLE_NAMED = re.compile(r"\bYou are (Planner|Owner|Orchestrator)-[A-Za-z0-9-]+-g\d+|"
                        r"/delivery-workflow-t3:t3-|"
                        r"\$t3-(roadmap-planner|delivery-owner|implementation-orchestrator)\b")
WORKER_AGENT = re.compile(r"agents/pl-(verifier|ui-reviewer|implementer|planner)\b")
# A brief opens by naming its own job ("You are Verifier-auth-P3-1",
# sessions.md -> Names), after T3's optional "Act as the ... sub-agent" line.
# The same words later in the text (a quotation, another job's findings, a
# human's question) say nothing about this thread, so only the opening counts.
JOB_NAME = re.compile(r"(?:Act as the [a-z]+ sub-agent for this task\.\s*)?You are "
                      r"(Implementer|Verifier|Adjudicator|Design-reviewer|Conformance-reviewer|"
                      r"UI-reviewer|Consultant|Planning-worker|Planning-editor|Researcher)-[A-Za-z0-9]")
REVIEW_WORDS = re.compile(r"read-only (verifier|reviewer)|Act as the review sub-agent")
ROLE_PIN = re.compile(r"Release pin: delivery-workflow-t3")
IMPL_HEADER = re.compile(r"Act as the implementation sub-agent")
JOBS = {"verifier": "review", "ui-reviewer": "review", "implementer": "implement",
        "planner": "plan", "Implementer": "implement", "Verifier": "review",
        "Adjudicator": "review", "Design-reviewer": "review", "Conformance-reviewer": "review",
        "UI-reviewer": "review", "Consultant": "plan", "Planning-worker": "plan",
        "Planning-editor": "plan", "Researcher": "plan"}


def note_opening(r, text):
    if r["opening"] is not None:
        return
    m = SENDER.match(text.lstrip())
    if m and "sender" not in r:
        r["sender"] = m.group(1)
    t = T3_PREFIX.sub("", text.lstrip())
    if not t or t.startswith("# AGENTS.md instructions") or (
            t.startswith("<") and not t.startswith("<command-")):
        return
    r["opening"] = t[:4000]


def job_of(text):
    """The job a brief states, or None when it states none."""
    m = JOB_NAME.match(text) or WORKER_AGENT.search(text)
    if m:
        return JOBS[m.group(1)]
    if REVIEW_WORDS.search(text):
        return "review"
    if IMPL_HEADER.search(text):
        return "implement"
    return None


SUCCESSOR = re.compile(
    r"(?:Act as the [a-z]+ sub-agent for this task\.\s*)?"
    r"(?:You are successor implementation orchestrator for [^\n]{1,200}?\. Canonical name "
    r"|Startup only for \S+ @orchestrator/\S+ g\d+, )Orchestrator-[A-Za-z0-9-]+-g\d+\b")


PAIRED_SUCCESSOR = re.compile(
    r"You are the successor (?:(?P<planner>roadmap planner)|(?P<owner>delivery owner)|implementation orchestrator)"
    r" for [^\r\n]{1,300}\r?\nYour canonical name: "
    r"(?(planner)Planner|(?(owner)Owner|Orchestrator))-[A-Za-z0-9-]+-g\d+\b")


# Match the startup instruction only when its handoff packet independently
# names the same lane and target generation. Classification grants no authority.
LANE_STARTUP = re.compile(
    r"Human-approved (?P<lane>[a-z0-9-]+) g(?P<gen>\d+) successor startup ONLY\. "
    r"Owner-[a-z0-9-]+-g\d+\b[^\r\n]{1,700}?/t3-implementation-orchestrator/SKILL\.md\b"
    r"[^\r\n]{1,500}?/HANDOFF-PACKET-(?P=lane)-g\d+-g(?P=gen)\.md\b", re.I)


def classify(r, role_ids=()):
    """Named role first; then any stated job (a worker brief may carry the
    release pin too); then the pin alone."""
    t = r.pop("opening", None) or ""
    sender = r.pop("sender", None) or ""
    h = HANDOFF.match(t)
    if h:  # a provider switch: only the handed-off thread's id counts, never its summary
        if h.group(1) in role_ids or ROLE_TID.search(h.group(1)):
            return "role", None
        if h.group(1).startswith("thread:delegated-task:"):
            return "worker", None
        return "other", None
    if (SUCCESSOR.match(t) or PAIRED_SUCCESSOR.match(t) or LANE_STARTUP.match(t)
            or ROLE_NAMED.search(t)):
        return "role", None
    job = job_of(t)
    if job and (JOB_NAME.match(t) or WORKER_AGENT.search(t) or REVIEW_WORDS.search(t)):
        return "worker", job
    if ROLE_PIN.search(t):
        return "role", None
    if job:
        return "worker", job
    if ROLE_TID.search(sender) and TASK_HEADER.match(t):
        return "worker", None  # a task a role delegated, whatever its brief says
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


def scan_claude(path, since=None, until=None):
    r = new_record(path, "claude")
    tok, win = collections.Counter(), collections.Counter()
    seen = set()
    for line in open(path, errors="replace"):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        when = ts(o.get("timestamp"))
        if until is not None and when and when >= until:
            continue
        stamp(r, o.get("timestamp"))
        note_cwd(r, o.get("cwd"))
        if o.get("subtype") == "compact_boundary":
            r["compactions"] += 1
            if when and (since is None or when >= since):
                r["window_compactions"] += 1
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


def scan_codex(path, since=None, until=None):
    r = new_record(path, "codex")
    before = {}
    for line in open(path, errors="replace"):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        when = ts(o.get("timestamp"))
        if until is not None and when and when >= until:
            continue
        stamp(r, o.get("timestamp"))
        p = o.get("payload") or {}
        typ, ptyp = o.get("type"), p.get("type")
        if typ in ("session_meta", "turn_context"):
            note_cwd(r, p.get("cwd"))
        if typ == "session_meta" and "cid" not in r:
            # A Codex native sub-agent names its parent thread in its first
            # session_meta (later ones can describe other threads).
            r["cid"], r["parent_cid"] = p.get("id"), p.get("parent_thread_id")
        if typ == "compacted" or ptyp in ("context_compacted", "compacted"):
            r["compactions"] += 1
            if when and (since is None or when >= since):
                r["window_compactions"] += 1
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
        if typ == "response_item" and ptyp == "agent_message":
            for t in texts(p.get("content")):
                note_text(r, t)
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


def split_usage(record, since, start):
    """Subtract the prefix from the same observation, preserving cumulative
    Codex baselines and Claude message-ID deduplication across the boundary."""
    if start is None or start > record["last"]:
        return [record]
    scan = scan_claude if record["provider"] == "claude" else scan_codex
    prefix = scan(record["file"], since, start)
    prefix.pop("opening", None)
    prefix.pop("sender", None)
    prefix.update(kind=record["kind"], job=record["job"], segment="before")
    role = dict(record, kind="role", job=None, segment="appointed",
                first=max(start, record["first"]))
    for key in ("tokens", "session_tokens", "roles", "tags", "models"):
        counts = collections.Counter(record[key])
        counts.subtract(prefix[key])
        role[key] = dict(counts)
    for key in ("compactions", "window_compactions", "messages"):
        role[key] -= prefix[key]
    return [row for row in (prefix, role) if row["last"] and any(row["tokens"].values())]


def collect(since, claude_roots, codex_roots, role_ids=(), until=None, role_starts=None):
    starts = role_starts or {}
    cutoff = since.timestamp()
    out, scanned, parents = [], [], {}
    for roots, fn in ((claude_roots, scan_claude), (codex_roots, scan_codex)):
        for root in roots:
            for path in glob.glob(os.path.join(root, "**", "*.jsonl"), recursive=True):
                try:
                    if os.path.getmtime(path) < cutoff:
                        continue
                    r = fn(path, since, until)
                except OSError as e:
                    out.append({"file": path, "error": str(e)})
                    parents[path] = None
                    continue
                r["kind"], r["job"] = classify(r, role_ids)
                scanned.append(r)
                parents[path] = r

    def parent_record(path):
        """The parent session's record, scanned once; None when unreadable or missing."""
        if path not in parents:
            try:
                p = scan_claude(path, until=until) if os.path.exists(path) else None
            except OSError as e:
                out.append({"file": path, "error": str(e)})
                p = None
            if p is not None:
                p["kind"], p["job"] = classify(p, role_ids)
            parents[path] = p
        return parents[path]

    codex_ids = {r.get("cid"): r for r in scanned if r["provider"] == "codex" and r.get("cid")}

    def codex_record(cid):
        """A Codex thread's record by id, scanned once even when it predates the
        cutoff (rollout file names end with the thread id)."""
        if cid not in codex_ids:
            hit = [f for root in codex_roots for f in glob.glob(os.path.join(root, "**", "*%s.jsonl" % cid), recursive=True)]
            p = None
            if hit:
                try:
                    p = scan_codex(hit[0], until=until)
                    p["kind"], p["job"] = classify(p, role_ids)
                except OSError:
                    p = None
            codex_ids[cid] = p
        return codex_ids[cid]

    def lineage(r):
        """'maintenance', 'delivery' or None, from the record or its nearest
        Codex ancestor that is either; walked to the root, stopping on a cycle."""
        seen = set()
        while r is not None and id(r) not in seen:
            seen.add(id(r))
            if r.get("maintenance"):
                return "maintenance"
            if r["relevant"] and r["kind"] in ("role", "worker"):
                return "delivery"
            r = codex_record(r["parent_cid"]) if r.get("parent_cid") else None
        return None

    for r in scanned:
        # A Codex native sub-agent of a role or worker, at any depth, is that role's worker.
        if r["provider"] == "codex" and r["kind"] == "other" and r.get("parent_cid"):
            p = codex_record(r["parent_cid"])
            got = lineage(p) if p is not None else None
            if got == "maintenance":
                r["maintenance"] = True
            elif got == "delivery":
                r["relevant"], r["kind"] = True, "worker"
        parent = subagent_parent(r["file"])
        if parent:
            p = parent_record(parent)
            if p is not None:
                if p.get("maintenance"):
                    r["maintenance"] = True
                elif p["relevant"] and p["kind"] in ("role", "worker"):
                    # A subagent of a role is that role's worker, marker or not.
                    r["relevant"] = True
                    r["kind"] = "worker"  # job stays None when nothing states it
                else:
                    r["kind"], r["job"] = "other", None
            # A parent that is missing or unreadable decides nothing: the
            # subagent keeps its own classification.
        if not r["relevant"] or r.get("maintenance") or not r["last"] or r["last"] < since:
            continue
        if r["models"] and set(r["models"]) <= {"codex-auto-review"}:
            continue
        if not any(r["tokens"].values()):
            continue  # touched in the window (T3 settles old threads) but no work
        start = starts.get(os.path.realpath(r["file"])) if starts else None
        out.extend(split_usage(r, since, start))
    # Parents are read above, so the records are only reshaped now.
    for r in out:
        if "error" in r:
            continue
        for k in ("relevant", "maintenance", "cid", "parent_cid"):
            r.pop(k, None)
        r["first"], r["last"] = r["first"].isoformat(), r["last"].isoformat()
        for k in ("roles", "tags", "models"):
            r[k] = dict(r[k])
    totals = collections.defaultdict(collections.Counter)
    for r in out:
        if "kind" in r:
            totals["%s/%s" % (r["kind"], r["provider"])].update(r["tokens"])
    out.sort(key=lambda r: r.get("first") or "")
    return out, {k: dict(v) for k, v in sorted(totals.items())}


def self_test():
    import builtins, tempfile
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
        # A role's subagent whose own text names no marker and no brief.
        write(cl, "role/subagents/agent-1.jsonl", line("Fix the typo in cli.py and run the tests."), work)
        # A human session's subagent that mentions a skill path.
        write(cl, "human/subagents/agent-2.jsonl", line("First read /p/delivery-workflow-t3/agents/pl-verifier.md and review my draft"), work)
        # An orphan subagent (no parent file) that only mentions a skill path.
        write(cl, "gone/subagents/agent-3.jsonl", line("Summarize skills/t3-delivery-owner/SKILL.md"), work)
        # An unreadable parent, older than the window (so only the subagent
        # lookup reads it), must not abort the report.
        locked = os.path.join(cl, "locked.jsonl")
        write(cl, "locked.jsonl", line(cases["pin"]), work)
        old = ts("2026-12-01T00:00:00Z").timestamp()
        os.utime(locked, (old, old))
        write(cl, "locked/subagents/agent-4.jsonl", line("Act as the review sub-agent. Read /p/delivery-workflow-t3/agents/pl-verifier.md"), work)
        # Worker briefs: a UI review, and a verifier brief that carries a release pin.
        write(cl, "ui.jsonl", line("Act as the implementation sub-agent for this task. First read /p/delivery-workflow-t3/agents/pl-ui-reviewer.md"), work)
        write(cl, "pinned-verify.jsonl", line("Release pin: delivery-workflow-t3 1.8.0 at /p. First read /p/delivery-workflow-t3/agents/pl-verifier.md"), work)
        # A T3 review header with a release pin and no agent file; a
        # conformance reviewer's real opening (its job name only).
        write(cl, "pinned-header.jsonl", line("Act as the review sub-agent for this task.\n\nRelease pin: delivery-workflow-t3 1.8.0 at /p. Verify P2."), work)
        write(cl, "orch/subagents/agent-5.jsonl", line("You are Conformance-reviewer-dw3r4-1, a fresh read-only reviewer. Repository: /x"), work)
        write(cl, "orch/subagents/agent-6.jsonl", line("Look at cli.py and tell me what it prints."), work)
        write(cl, "impl-header.jsonl", line("Act as the implementation sub-agent for this task.\n\nAdd --upper. See /p/delivery-workflow-t3/skills/t3-implementation-orchestrator/references/agent-prompts.md"), work)
        # Other jobs' names in a brief or a human's question decide nothing.
        write(cl, "names-impl.jsonl", line("You are Verifier-auth-P3-2. Review the diff Implementer-auth-P3-1 left; see /p/delivery-workflow-t3/skills/t3-implementation-orchestrator/references/agent-prompts.md"), work)
        write(cl, "fix-findings.jsonl", line("Act as the implementation sub-agent for this task.\n\nFix the findings of Verifier-auth-P3-1 (see /p/delivery-workflow-t3/skills/t3-implementation-orchestrator/references/agent-prompts.md)."), work)
        write(cl, "quotes-brief.jsonl", line('Why did the brief say "You are Verifier-auth-P3-1" for P3? skills/t3-implementation-orchestrator/ explains?'), work)
        write(cl, "fix-template.jsonl", line('Act as the implementation sub-agent for this task.\n\nFix the template in /p/delivery-workflow-t3/skills/t3-implementation-orchestrator/references/agent-prompts.md that reads "You are Verifier-auth-P3-1".'), work)
        write(cl, "asks-about.jsonl", line("Why did Verifier-auth-P3-1 block P3? skills/t3-implementation-orchestrator/ says what?"), work)
        # An orchestrator launch through T3's generic header is a role.
        write(cl, "orch.jsonl", line("Act as the implementation sub-agent for this task.\n\nYou are Orchestrator-E-g1. Release pin: delivery-workflow-t3 1.8.0"), work)
        # A provider switch opens with T3's handoff naming a role thread; a job a
        # role sent with a brief that states no known job title.
        write(cl, "handoff.jsonl", line("Context handoff (full_thread_summary):\nProvider context handoff. Thread: thread:delegated-task:command%3Amcp%3Aab%3Adelegate-task%3Aorchestrator-x-g2. Read skills/t3-implementation-orchestrator/SKILL.md"), work)
        write(cl, "sent-job.jsonl", line('[T3 Code: the agent in T3 thread "thread:delegated-task:command%3Amcp%3Aab%3Adelegate-task%3Aorchestrator-x-g2" sent this message, not the user.]\n\nAct as the design sub-agent for this task.\n\nDesign review of slice B. See /p/delivery-workflow-t3/skills/t3-implementation-orchestrator/references/agent-prompts.md'), work)
        write(cl, "handoff-quoted.jsonl", line("Context handoff (full_thread_summary):\nProvider context handoff. Thread: thread:project:p1:9f2e. The human pasted the brief: You are Owner-cart-g2. Release pin: delivery-workflow-t3 1.10.0, in skills/t3-delivery-owner/."), work)
        write(cl, "handoff-human.jsonl", line("Context handoff (full_thread_summary):\nProvider context handoff. Thread: thread:project:p1:9f2e. The human asked what Owner-cart-g2 did in skills/t3-delivery-owner/."), work)
        write(cl, "sent-notice.jsonl", line('[T3 Code: the agent in T3 thread "thread:delegated-task:command%3Amcp%3Aab%3Adelegate-task%3Aowner-x-g2" sent this message, not the user.]\n\nMilestone M1 is ready; see skills/t3-delivery-owner/SKILL.md.'), work)
        write(cl, "sent-by-human-planner.jsonl", line('[T3 Code: the agent in T3 thread "6dae60ee-8d40" sent this message, not the user.]\n\nWhat does skills/t3-delivery-owner/ say about this?'), work)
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
              cx_line("2026-12-04T10:00:00Z", "response_item", {"type": "message", "role": "user", "content": [{"type": "input_text", "text": cases["pin"]}]}),
              cx_tok("2026-12-04T10:01:00Z", 50))
        # A Codex native sub-agent: its task comes as an agent message, and its
        # session names the parent thread.
        write(cx, "rollout-c.jsonl",
              cx_line("2026-12-04T10:00:00Z", "session_meta", {"id": "par-1", "cwd": "/x"}),
              cx_line("2026-12-04T10:00:00Z", "response_item", {"type": "message", "role": "user", "content": [{"type": "input_text", "text": cases["pin"]}]}),
              cx_tok("2026-12-04T10:01:00Z", 50))
        write(cx, "rollout-d.jsonl",
              cx_line("2026-12-04T10:00:00Z", "session_meta", {"id": "kid-1", "parent_thread_id": "par-1", "cwd": "/x"}),
              cx_line("2026-12-04T10:00:00Z", "response_item", {"type": "agent_message", "content": [{"type": "input_text", "text": "Message Type: NEW_TASK. Read skills/t3-implementation-orchestrator/SKILL.md"}]}),
              cx_tok("2026-12-04T10:01:00Z", 40))
        # A grandchild scanned before its unmarked parent, and a child whose
        # role parent predates the cutoff (found by its id in the file name).
        write(cx, "rollout-0-kid-2.jsonl",
              cx_line("2026-12-04T10:00:00Z", "session_meta", {"id": "kid-2", "parent_thread_id": "kid-1", "cwd": "/x"}),
              cx_line("2026-12-04T10:00:00Z", "response_item", {"type": "agent_message", "content": [{"type": "input_text", "text": "Run the tests in skills/t3-implementation-orchestrator/"}]}),
              cx_tok("2026-12-04T10:01:00Z", 30))
        # Chains deeper than any fixed cap, written child-first and parent-first.
        for name, ids in (("down", ["dn-%02d" % i for i in range(30)]), ("up", ["up-%02d" % i for i in range(30)])):
            for i, cid in enumerate(ids):
                meta = {"id": cid, "cwd": "/x"}
                if i:
                    meta["parent_thread_id"] = ids[i - 1]
                text = cases["pin"] if i == 0 else "Step %d in skills/t3-implementation-orchestrator/" % i
                kind = {"type": "message", "role": "user"} if i == 0 else {"type": "agent_message"}
                order = (29 - i) if name == "down" else i
                write(cx, "rollout-%s-%02d-%s.jsonl" % (name, order, cid),
                      cx_line("2026-12-04T10:00:00Z", "session_meta", meta),
                      cx_line("2026-12-04T10:00:00Z", "response_item", dict(kind, content=[{"type": "input_text", "text": text}])),
                      cx_tok("2026-12-04T10:01:00Z", 5))
        write(cx, "rollout-old-par-2.jsonl",
              cx_line("2026-12-01T10:00:00Z", "session_meta", {"id": "par-2", "cwd": "/x"}),
              cx_line("2026-12-01T10:00:00Z", "response_item", {"type": "message", "role": "user", "content": [{"type": "input_text", "text": cases["pin"]}]}),
              cx_tok("2026-12-01T10:01:00Z", 50))
        os.utime(os.path.join(cx, "rollout-old-par-2.jsonl"), (old, old))
        write(cx, "rollout-kid-3.jsonl",
              cx_line("2026-12-04T10:00:00Z", "session_meta", {"id": "kid-3", "parent_thread_id": "par-2", "cwd": "/x"}),
              cx_line("2026-12-04T10:00:00Z", "response_item", {"type": "agent_message", "content": [{"type": "input_text", "text": "Check skills/t3-implementation-orchestrator/ wording"}]}),
              cx_tok("2026-12-04T10:01:00Z", 20))
        for lane, gen in (("ops", 14), ("coord", 22), ("ui", 39), ("coord", 23)):
            start = (f"Startup only for D @orchestrator/{lane} g{gen}, " if gen == 23 else
                     f"You are successor implementation orchestrator for D @orchestrator/{lane} g{gen}. Canonical name ")
            opening = start + f"Orchestrator-d-{lane}-g{gen}."
            expect(opening, classify({"opening": opening})[0] == "role")
            expect("quoted " + lane, classify({"opening": "Explain this: " + opening})[0] == "other")
        for role, name, wrong in (("delivery owner", "Owner", "Planner"),
                                  ("roadmap planner", "Planner", "Orchestrator"),
                                  ("implementation orchestrator", "Orchestrator", "Planner")):
            opening = (f"You are the successor {role} for CT-259: continue the plan.\n"
                       f"Your canonical name: {name}-ct259-g15. Overseer: the human.")
            expect(role, classify({"opening": opening})[0] == "role")
            expect("wrong " + role, classify({"opening": opening.replace(name, wrong)})[0] == "other")
            expect("quoted " + role, classify({"opening": "You are Verifier-x-1.\n" + opening})
                   == ("worker", "review"))
        startup = ("Human-approved API g4 successor startup ONLY. Owner-demo-g2 oversees. "
                   "Use /skills/t3-implementation-orchestrator/SKILL.md per packet. "
                   "Read /plans/HANDOFF-PACKET-api-g3-g4.md SHA256 ...")
        expect("lane startup", classify({"opening": startup})[0] == "role")
        for bad in ("Quote: " + startup, startup.replace("-api-", "-ui-"),
                    startup.replace("-g4.md", "-g40.md"), startup.split("Read")[0]):
            expect("unverified startup", classify({"opening": bad})[0] == "other")
        expect("worker quoting startup", classify({"opening": "You are Verifier-x-1. " + startup})
               == ("worker", "review"))
        switch = "Context handoff (full_thread_summary):\nProvider context handoff. Thread: actual-id. Covered app runs: 1-436."
        expect("verified Planner", classify({"opening": switch}, {"actual-id"})[0] == "role")
        expect("unknown Planner", classify({"opening": switch + " actual-id"}, {"other-id"})[0] == "other")
        with tempfile.TemporaryDirectory() as markers:
            times = ["2026-12-0%dT10:00:00Z" % i for i in (1, 2, 3)]
            for provider, scan in (("claude", scan_claude), ("codex", scan_codex)):
                rows = []
                for i, t in enumerate(times):
                    if provider == "claude":
                        rows.extend([json.dumps({"timestamp": t, "subtype": "compact_boundary"}) + "\n",
                                     line("test", t=t, typ="assistant", mid=str(i), usage={"input_tokens": 10})])
                    else:
                        rows.extend([cx_line(t, "compacted", {}), cx_tok(t, (i + 1) * 10)])
                write(markers, provider, *rows)
                rec = scan(os.path.join(markers, provider), ts(times[1]), ts(times[2]))
                expect("matched window " + provider, rec["compactions"] == 2 and
                       rec["window_compactions"] == 1 and sum(rec["tokens"].values()) == 10)
                # Neither quoted appointments nor the skill marker assign a role.
                quote = "Quote: appoint me Planner. Read skills/t3-roadmap-planner/SKILL.md"
                first = (line(quote, t=times[0]) if provider == "claude" else
                         cx_line(times[0], "response_item", {"type": "message", "role": "user",
                                 "content": [{"type": "input_text", "text": quote}]}))
                root = os.path.join(markers, provider + "-split")
                path = os.path.realpath(os.path.join(root, "sample.jsonl"))
                write(root, "sample.jsonl", first, *rows)
                roots = ([root], []) if provider == "claude" else ([], [root])
                begin, cut, end = map(ts, times)
                plain, _ = collect(begin, *roots)
                expect("quoted appointment " + provider, [x["kind"] for x in plain] == ["other"])
                parts, sums = collect(begin, *roots, until=end, role_starts={path: cut})
                expect("appointment boundary " + provider,
                       [(x["kind"], sum(x["tokens"].values()), x["window_compactions"])
                        for x in parts] == [("other", 10, 1), ("role", 10, 1)]
                       and sum(sum(v.values()) for v in sums.values()) == 20)
                later, _ = collect(end, *roots, role_starts={path: cut})
                expect("appointment before window " + provider, len(later) == 1
                       and later[0]["kind"] == "role" and sum(later[0]["tokens"].values()) == 10)
        real_open = builtins.open
        def guarded_open(path, *a, **k):
            if os.path.abspath(str(path)) == locked:
                raise PermissionError(13, "Permission denied", locked)
            return real_open(path, *a, **k)
        builtins.open = guarded_open
        try:
            out, totals = collect(since, [cl], [cx])
        except OSError as e:
            out, totals = [], {}
            fails.append("unreadable parent aborted the report: %s" % e)
        finally:
            builtins.open = real_open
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
        expect("a human session's subagent is other", by.get("claude/human/subagents/agent-2.jsonl", {}).get("kind") == "other")
        expect("an orphan subagent keeps its own kind", by.get("claude/gone/subagents/agent-3.jsonl", {}).get("kind") == "other")
        expect("unreadable parent: error kept, child still listed",
               any(r.get("file") == locked and "error" in r for r in out)
               and by.get("claude/locked/subagents/agent-4.jsonl", {}).get("job") == "review")
        expect("a verifier naming an implementer is a review",
               by.get("claude/names-impl.jsonl", {}).get("job") == "review")
        expect("an implementer given a verifier's findings is an implement",
               by.get("claude/fix-findings.jsonl", {}).get("job") == "implement")
        expect("a human quoting a brief is other",
               by.get("claude/quotes-brief.jsonl", {}).get("kind") == "other")
        expect("an implementer fixing a quoted template is an implement",
               by.get("claude/fix-template.jsonl", {}).get("job") == "implement")
        expect("a human asking about a verifier is other",
               by.get("claude/asks-about.jsonl", {}).get("kind") == "other")
        expect("implementation header alone is an implement worker",
               (by.get("claude/impl-header.jsonl", {}).get("kind"), by.get("claude/impl-header.jsonl", {}).get("job")) == ("worker", "implement"))
        expect("review header with a pin is a review worker",
               (by.get("claude/pinned-header.jsonl", {}).get("kind"), by.get("claude/pinned-header.jsonl", {}).get("job")) == ("worker", "review"))
        expect("conformance reviewer under a role is a review",
               by.get("claude/orch/subagents/agent-5.jsonl", {}).get("job") == "review")
        expect("a role's subagent with no stated job keeps job unknown",
               (by.get("claude/orch/subagents/agent-6.jsonl", {}).get("kind"), by.get("claude/orch/subagents/agent-6.jsonl", {}).get("job")) == ("worker", None))
        expect("UI review brief is a review", (by.get("claude/ui.jsonl", {}).get("kind"), by.get("claude/ui.jsonl", {}).get("job")) == ("worker", "review"))
        expect("pinned verifier brief is a worker", by.get("claude/pinned-verify.jsonl", {}).get("kind") == "worker")
        expect("orchestrator launch is a role", by.get("claude/orch.jsonl", {}).get("kind") == "role")
        expect("a provider switch's handoff session is a role", by.get("claude/handoff.jsonl", {}).get("kind") == "role")
        expect("a job a role thread sent is a worker", by.get("claude/sent-job.jsonl", {}).get("kind") == "worker")
        expect("a message from a bare-UUID thread decides nothing", by.get("claude/sent-by-human-planner.jsonl", {}).get("kind") == "other")
        expect("a Codex sub-agent of a role is a worker", by.get("archived/rollout-d.jsonl", {}).get("kind") == "worker")
        expect("a human's provider switch quoting a role's launch is other", by.get("claude/handoff-quoted.jsonl", {}).get("kind") == "other")
        expect("30-deep Codex chains are workers in either scan order",
               sorted(v.get("kind") for k, v in by.items() if k.startswith(("archived/rollout-down-", "archived/rollout-up-")))
               == ["role"] * 2 + ["worker"] * 58)
        expect("a human's provider switch naming a role in its summary is other", by.get("claude/handoff-human.jsonl", {}).get("kind") == "other")
        expect("a role's notice without a task header is other", by.get("claude/sent-notice.jsonl", {}).get("kind") == "other")
        expect("a Codex grandchild scanned first is a worker", by.get("archived/rollout-0-kid-2.jsonl", {}).get("kind") == "worker")
        expect("a Codex child of a role older than the cutoff is a worker", by.get("archived/rollout-kid-3.jsonl", {}).get("kind") == "worker")
        expect("no sender id in the output", all("sender" not in r for r in out))
        expect("totals keep other apart", "other/claude" in totals and "worker/codex" in totals)
    ok = not fails
    print("self-test", "ok" if ok else "FAIL: %s" % "; ".join(fails))
    sys.exit(0 if ok else 1)


def main():
    if "--self-test" in sys.argv[1:]:
        self_test()
    ap = argparse.ArgumentParser()
    ap.add_argument("--role-thread-id", action="append", default=[])
    ap.add_argument("--role-start", nargs=2, action="append", default=[], metavar=("FILE", "ISO"),
                    help="exact transcript and verified role appointment time, once per file")
    ap.add_argument("--until", help="exclusive end of observation window")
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
    until = ts(a.until)
    if a.until is not None and (not until or not until.tzinfo or not since.tzinfo or until <= since):
        ap.error("require timezone-aware --since < --until")
    starts = {}
    for path, timestamp in a.role_start:
        path = os.path.realpath(path)
        start = ts(timestamp)
        if not start or not start.tzinfo or not since.tzinfo:
            ap.error("role start and since require timezone-aware timestamps")
        if path in starts or not os.path.isfile(path) or not path.endswith(".jsonl"):
            ap.error("role start requires a unique existing JSONL transcript")
        starts[path] = start
    out, totals = collect(since, [a.claude_root], codex_roots, set(a.role_thread_id), until, starts)
    json.dump({"since": a.since, "until": a.until, "totals": totals, "transcripts": out}, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
