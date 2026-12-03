# one_day_map_counts.py · re-derives every number in METHODOLOGY_ONE_DAY_MAP_r1 (Ludus methodology paper, release staging).
# Standard library only (git is called for the Wicked Wyoming commit count). Read-only: it opens logs and lists folders.
# Window: 2026-12-02 12:00Z to 2026-12-03 12:00Z, end exclusive.
# Roots are settings, not paths baked in:
#   LUDUS_DRIVE_ROOT  the shared Drive folder that holds MULTIVERSE_REPORTS, HOSTILE TAKEOVER, WW_NEON, WW_REPORTS ...
#   LUDUS_DATA_ROOT   the local data folder that holds the game working copies (WW, WW_astra, WW_HARNESS_COUNT_2026-12-03 ...)
#   LUDUS_HT_REPO     the Hostile Takeover git working copy;  LUDUS_WW_REPO  the Wicked Wyoming git working copy
# Usage: set both variables, then:  python -I -X utf8 one_day_map_counts.py
import os, re, json, statistics, subprocess, collections, datetime as dt
UTC = dt.timezone.utc; EST = dt.timezone(dt.timedelta(hours=-5))
W0 = dt.datetime(2026, 12, 2, 12, tzinfo=UTC); W1 = dt.datetime(2026, 12, 3, 12, tzinfo=UTC)
DRIVE = os.environ["LUDUS_DRIVE_ROOT"]; DATA = os.environ["LUDUS_DATA_ROOT"]
inw = lambda t: t is not None and W0 <= t < W1
mtime = lambda p: dt.datetime.fromtimestamp(os.stat(p).st_mtime, UTC)
J = os.path.join; out = collections.OrderedDict()

# ---------------- PHYSICS ----------------
V2 = J(DRIVE, "MULTIVERSE_REPORTS", "V2_MODEL"); TH = J(V2, "MULTIVERSE_V2_DISCUSSION"); IC = J(V2, "INSPECTOR_CHANNEL")
CR = J(V2, "STAGING_PREP", "code_reports"); PP = J(V2, "STAGING_PREP", "planner_pushes")
entries = collections.defaultdict(list); replies = []
for f in sorted(os.listdir(TH)):          # R3: seat and time from the entry's file name (UTC)
    m = re.match(r"^(\d{3,4}[A-Z]?)_([A-Z]+)_(\d{4}-\d{2}-\d{2})_(\d{4})\.txt$", f)
    if not m: continue
    t = dt.datetime.strptime(m.group(3) + m.group(4), "%Y-%m-%d%H%M").replace(tzinfo=UTC)
    if not inw(t): continue
    entries[m.group(2)].append(f)
    if m.group(2) == "ARGON":           # R5: the planner entry Argon's entry names in "Replying to"
        with open(J(TH, f), encoding="utf-8", errors="replace") as fh:
            head = [next(fh, "") for _ in range(5)]
        rt = [l for l in head if re.search(r"Repl(y|ies|ying) to", l)]
        replies.append((f, rt[0].strip()[:80] if rt else "not stated"))
out["physics_thread_entries"] = {k: len(v) for k, v in entries.items()}
out["physics_argon_replies_to"] = replies
out["physics_planner_pushes_by_mtime"] = sum(1 for f in os.listdir(PP) if f.startswith("PLANNER_PUSH_") and inw(mtime(J(PP, f))))
out["physics_code_reports_by_mtime"] = sum(1 for f in os.listdir(CR) if f.startswith("CODE_REPORT_") and inw(mtime(J(CR, f))))
sl = collections.Counter()                 # R2: STATUS_LOG lines by writer field
for ln in open(J(CR, "STATUS_LOG.txt"), encoding="utf-8", errors="replace"):
    m = re.match(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})Z \| ([^|]+?) \|", ln)
    if not m: continue
    t = dt.datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S").replace(tzinfo=UTC)
    if not inw(t): continue
    w = m.group(2).strip()
    auto = w.startswith("NEON replied") or (w.startswith("NEON ") and "ASTRA" in ln and "CODE" in ln)
    sl["automatic 3-minute line" if auto else ("Code" if w == "Code" else "other event line")] += 1
out["physics_status_log_lines"] = dict(sl); out["physics_status_log_total"] = sum(sl.values())
starts, kinds = [], collections.Counter()  # R1: Codex Inspector receipts
for ln in open(J(IC, "INSPECTOR_RECEIPTS.txt"), encoding="utf-8", errors="replace"):
    m = re.match(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})Z \| INSPECTOR \|", ln)
    if not m: continue
    t = dt.datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S").replace(tzinfo=UTC)
    if not inw(t): continue
    k = "START" if "| START:" in ln else ("FINISH" if "| FINISH:" in ln else "OTHER"); kinds[k] += 1
    if k == "START": starts.append(t)
gaps = [(b - a).total_seconds() / 60 for a, b in zip(starts, starts[1:])]
out["physics_codex_inspector_receipts"] = dict(kinds)
out["physics_codex_inspector_start_gap_min"] = {"median": statistics.median(gaps) if gaps else None, "max": max(gaps) if gaps else None}
for pre in ("DOCTORE_TO_INSPECTOR", "INSPECTOR_TO_DOCTORE"):   # R4: by file time
    out["physics_" + pre] = sum(1 for f in os.listdir(IC) if f.startswith(pre + "_") and inw(mtime(J(IC, f))))

# ---------------- HOSTILE TAKEOVER ----------------
HT = J(DRIVE, "HOSTILE TAKEOVER", "HT REPORTS")
rc, flows = {}, collections.Counter()
for f in ("RECEIPTS_CODE.txt", "RECEIPTS_NEON.txt", "NEON_RECEIPTS.txt", "RECEIPTS_ASTRA.txt", "RECEIPTS_INSPECTOR.txt"):
    c = collections.Counter()
    for ln in open(J(HT, f), encoding="utf-8", errors="replace"):
        m = re.match(r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})(?:\.\d+)?Z \| (\w+) \| (\w+) \|", ln)
        if not m: continue
        t = dt.datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M:%S").replace(tzinfo=UTC)
        if not inw(t): continue
        c[m.group(3)] += 1
        rd = re.search(r"\| read: ([^|]*)", ln)       # R6: another seat's numbered file named as read
        if rd:
            for s in set(re.findall(r"\b\d{4}_([A-Z]+)_", rd.group(1))):
                if s != m.group(2): flows["%s->%s" % (s, m.group(2))] += 1
    rc[f] = dict(c)
out["ht_receipts_by_status"] = rc; out["ht_read_flows"] = dict(flows.most_common())
posted, untimed = collections.Counter(), collections.Counter()
for f in os.listdir(HT):
    m = re.match(r"^(\d{4})_([A-Z]+)_(\d{4}-\d{2}-\d{2})_(\d{4})_EST_", f)
    if m:
        if inw(dt.datetime.strptime(m.group(3) + m.group(4), "%Y-%m-%d%H%M").replace(tzinfo=EST)): posted[m.group(2)] += 1
    elif re.match(r"^\d{4}_[A-Z]+_\d{4}-\d{2}-\d{2}_", f) and inw(mtime(J(HT, f))):
        untimed[f.split("_")[1]] += 1
out["ht_posted_by_name_time"] = dict(posted); out["ht_posted_no_time_in_name_by_mtime"] = dict(untimed)

# ---------------- WICKED WYOMING ----------------
WN = J(DRIVE, "WW_NEON"); ww = collections.Counter()
for f in os.listdir(WN):
    m = re.match(r"^\d{4}_([A-Z]+)_\d{4}-\d{2}-\d{2}.*_FOR_([A-Z]+)", f)
    if m and inw(mtime(J(WN, f))): ww["%s -> %s" % (m.group(1), m.group(2))] += 1
out["ww_handoff_files"] = dict(ww)
SYSTEM_FILES = {"desktop.ini", ".ds_store", "thumbs.db"}   # OS bookkeeping files, not seat artifacts
def walk_count(root):
    n = 0
    for d, _, fs in os.walk(root):
        n += sum(1 for f in fs if f.lower() not in SYSTEM_FILES and inw(mtime(J(d, f))))
    return n
for name, root in (("WW_CARBON", J(DRIVE, "WW_CARBON")), ("WW_astra", J(DATA, "WW_astra")), ("WW_REPORTS", J(DRIVE, "WW_REPORTS")),
                   ("WW Beta", J(DRIVE, "WW Beta")), ("WW_HARNESS_COUNT out", J(DATA, "WW_HARNESS_COUNT_2026-12-03", "out")),
                   ("WW_HARNESS_COUNT scripts", J(DATA, "WW_HARNESS_COUNT_2026-12-03", "scripts"))):
    out["ww_files_modified_in_window: " + name] = walk_count(root) if os.path.isdir(root) else "folder not present"
for label, var in (("ht", "LUDUS_HT_REPO"), ("ww", "LUDUS_WW_REPO")):
    try:
        g = subprocess.run(["git", "-C", os.environ[var], "log", "--all", "--since=2026-12-02T12:00:00Z", "--until=2026-12-03T12:00:00Z",
                            "--format=%an"], capture_output=True, text=True, check=True).stdout.split("\n")
        out[label + "_git_commits_by_author"] = dict(collections.Counter(a for a in g if a))
    except Exception as e:
        out[label + "_git_commits_by_author"] = "not run: %s" % type(e).__name__
print(json.dumps(out, indent=1, ensure_ascii=False))
