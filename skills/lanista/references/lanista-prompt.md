# THE LANISTA PROMPT
### Set up a Ludus: a human-directed, multi-model workflow that runs on plain files
Version 1.1 · companion to "The Ludus Architecture: An Auditable Workflow for Human-Directed Multi-Model Work"
(Gregory Mandarano, 2026)

Version 1.1 (19 December 2026) adds two rules to Section 6, "Report on finish, check on a timer" and "Pausing and
standing down", with matching lines in Sections 14 and 15. Everything else is version 1.0 unchanged; version 1.0 itself
is kept in the repository at tags v1.0 to v3.0.

---

## HOW TO USE THIS PROMPT

You are an AI assistant with access to a folder (a local folder, or a synced cloud folder such as Google Drive). A human,
the DIRECTOR, wants to run a project with several AI seats from different model families. Your job is to set up the
structure described below, explain it to the director in plain words, and then act as the first seat you are assigned.

Before you create anything, ask the director for the INPUTS below, in one message. Then create the folders and files in
"BOOTSTRAP", show the director what you made, and stop for their go-ahead before any seat starts real work.

Every rule below carries a tag, clause by clause where a rule mixes both:
- **[USED]** the practice ran in at least one of the three projects in the paper (physics, Wicked Wyoming, Hostile
  Takeover); its source is in the trace table at the end.
- **[NEW]** a convention added for this kit so that the rules fit together for a fresh project: exact names, formats and
  defaults. Treat it as a sensible default, not as tested practice.

Everything this prompt tells you to generate (booklets, README, example files) is a template for the director to edit.

---

## 1. INPUTS (ask the director for these)

1. **The project** in two or three sentences, and what "done" means.
2. **The profile:** EVERYDAY (software, games, writing, business) or SCIENCE (a test whose rules must be fixed before
   its deciding data or results are used).
3. **The tools available:** which AI apps the director has (for example Claude Code, Gemini in an editor, Codex, a browser
   chat), which of them can wake on a timer or on a new file, and how often.
4. **The locations:** a shared COORDINATION area every seat can read (the thread, pushes, reports, receipts); each
   seat's own private WORKSPACE (its branch, worktree or scratch folder); and, for SCIENCE, where fenced data will live.
   Ask which seats can write where, and whether any of it is enforced by the tools' own permissions. For SCIENCE,
   also ask where each independent pipeline keeps its own inputs, reports and results until the comparison step.
5. **The director's limits:** money, time, and anything no seat may touch.
6. **Who reviews:** whether the director wants a browser Inspector to talk to (recommended), and for heavy design or
   science work, a browser Planner who routes the work.

---

## 2. THE SEAT TEMPLATE

**[USED]** One project gets:
- one seat in **each model family's desktop tool** that the director has (for example: Claude Code, Gemini, Codex);
- one **Inspector** in a browser chat: it reviews independently and holds the design conversation with the director.

**[USED]** A project heavy on design or science adds:
- a **Planner** in a browser chat, who turns the director's decisions into written instructions and routes the work;
- a **second Inspector** that reads the files on a timer (this can be the project's Codex or other desktop seat).

**[USED]** Placement by the kind of work is the author's rule of thumb, not a law: seats that deliberate usually run where
conversation is natural, a browser chat; seats that execute (build, count, merge) run in desktop tools with file access.
Put the seat that must route work quickly where the shortest wake interval is available. (In the physics project a Codex
seat on a short timer also served as an Inspector.)

**[USED]** Give seats role names (the paper uses gladiator-school names: Dominus for the director, Doctore for the
planner). A role name stays with the role when the model behind it changes. **[NEW]** Record every change of model in
`SEAT_LIST.txt`.

---

## 3. FOLDER TREE AND WHO WRITES WHERE

```
<PROJECT>/
  COORDINATION/                   every seat reads all of this (in SCIENCE, coordination only: see below)
    000_README_PROTOCOL.txt       the rules (this prompt, adapted); director edits
    SEAT_LIST.txt                 seat, role, app, model family, model string, since; director or Planner edits
    BOOKLETS/BOOKLET_<SEAT>.txt   one per seat; written at bootstrap, edited only by the director or Planner
    THREAD/                       numbered entries; only router-reserved or router-filed entries; none edited
    PUSHES/                       numbered instructions; written only by the router (Planner, or the director)
    REPORTS/<SEAT>/               numbered reports; each execution seat writes only its own subfolder
    INSPECTOR/                    TO_INSPECTOR_nnnn (router writes) and FROM_INSPECTOR_nnnn (Inspector writes)
    RECEIPTS/<SEAT>.txt           append-only; each seat appends only to its own file (SCIENCE: no results or
                                  restricted file names in receipts)
    LEDGERS/
      ERROR_LEDGER.csv            appended by the seat the README names (one keeper)
      DECISIONS.csv               appended by the Planner or the director
    _TRASH/                       moves only; the director empties it
  WORKSPACES/<SEAT>/              private: only that seat writes here (branch, worktree or scratch)
  (SCIENCE profile adds)
  LOCK/                           frozen rules, hashes, timestamp proofs; written once, at the lock
  FENCED/                         sealed data, outside every seat's workspace; opened only when the locked rules say so
  PIPELINES/<NAME>/               SCIENCE only, one per independent pipeline, until the comparison step:
    INBOX/                        approved instructions for this pipeline; written only by its DELIVERER (below)
    OUTBOX/                       this pipeline's reports; written only by this pipeline
    RESULTS/                      this pipeline's results; written only by this pipeline, frozen before comparison
```
**[NEW] Who delivers to a pipeline.** The router approves every instruction, but may not be allowed to see a pipeline's
folders. So the README names, at setup, one DELIVERER per pipeline: the director, or a relay seat permitted to write only
to that pipeline's `INBOX/`. The router hands the approved instruction to the deliverer, which places it in `INBOX/` and
reports only "delivered <dispatch id> at <time>" in COORDINATION, using a neutral dispatch id, never a
restricted file name. Readers of each part: the pipeline itself reads its
own `INBOX/`, `OUTBOX/` and `RESULTS/`; the integrator who archives it and the director read all three; no other
pipeline reads any of them before the comparison step. If any of these permissions cannot be enforced by the tools,
the README says so.
**[NEW] SCIENCE visibility.** In the SCIENCE profile the shared COORDINATION area carries coordination only: task
assignments, delivery notes, receipts without results, and status lines such as "frozen at <hash>". Each pipeline's
own instructions, reports and results live in its `PIPELINES/<NAME>/` folders until the comparison step the locked
rules name; the README lists which roles may read which folders.
**[USED]** the separation of a shared record, private builder workspaces and fenced data. **[NEW]** these exact names and
the who-writes table.

**[USED]** A shared folder is not shared write authority. Unless the tools enforce permissions, the table above is an
instruction, and the README must say so.

---

## 4. FILE NAMES AND NUMBERS

**[NEW]** `NNNN_SEAT_YYYY-MM-DD_HHMM_TOPIC.txt`, with a four-digit zero-padded number, UTC time, and the seat's role name.
**[USED]** the reason for four digits: in one project three-digit and four-digit numbers stopped sorting in order.

**[NEW] One allocator per numbered stream.** Two seats must never pick "the next free number" in the same folder.
- PUSHES and TO_INSPECTOR: the router numbers them; it is the only writer.
- REPORTS/<SEAT> and FROM_INSPECTOR: each writer numbers its own stream.
- THREAD: only the router allocates thread numbers. The entry that asks for a reply reserves its number for one
  named seat ("reply as 0024_GEM"). **[USED]** (physics: the planner assigned the reply number in the request).
- An entry nobody asked for goes first into its author's own numbered stream (REPORTS/<SEAT>/, or the Inspector's
  outbound stream); the router gives it a thread number when it files it in THREAD.
- If there is more than one Inspector, each has its own outbound stream: FROM_INSPECTOR_<NAME>_nnnn.
Never reuse a number. If two files ever share one, keep both, add a correction entry, and let the router renumber neither.

---

## 5. THE THREAD, PUSHES AND REPORTS

**[USED] The thread.** Every planning message, decision and review is an entry. Entries are preserved as written: a
correction is a new entry that names the old one. A file replaced by a newer version is renamed `SUPERSEDED_<name>`,
never deleted.

**[USED]** entries name what they reply to and which files they read. **[NEW] this exact header:**
```
Replying to: <file name(s)>
<NUMBER> · <SEAT> (<model family>) · <UTC time>
FILES READ: <each file actually opened, with size or hash>
```
and, when it quotes the director, quotes them exactly.

**[USED] A push** (an instruction to an execution seat) states up front:
- which workspace and which seat runs it, whether the instance is new or existing, and on which model;
- exactly which folders it may read and which it may write;
- the effort level (high where judgement shapes the result, routine for bookkeeping);
- the tasks, numbered;
- the report to file when done.

**[USED] A report answers its push by number:** what was done, the files written with their SHA-256, anything not done
and why, and anything the director must do next in plain step-by-step words.

**[USED, lesson] One operative instruction per target.** In one project a stop reached the worker first and its
reversal, sent four minutes later, arrived after the work had already stopped; hours of work were lost. **[NEW] the procedure:** a reversal names the instruction it supersedes,
asks the target to state whether execution already began and how far, and says exactly how to stop or resume under the
new instruction. Until the target confirms, the router sends nothing else to it about that task.

---

## 6. RECEIPTS, WAKES AND TIMERS

**[USED] Read receipts.** A seat writes to its own receipt file when it wakes and when it finishes. **[NEW] the format**,
with START and FINISH tied by the same wake id:
```
<UTC time> | <SEAT> | W0042 | START  | trigger=timer|file|director | item=<file or checkpoint>
<UTC time> | <SEAT> | W0042 | FINISH | <file it produced, RETURN, BLOCKED <reason>, or "nothing eligible">
```
Use the system clock, never an estimate. A receipt shows the event its seat reported, at the time it recorded. A missing
or overdue receipt shows only that nothing was logged; it does not show whether the seat worked.

**[USED] Receipts never block work.** No seat waits for another seat's routine receipt, or for a routine Inspector reply,
before doing its own eligible work.

**[USED] Timers are a fallback.** Use an event trigger (a new file, a message) where the tool supports one, and a timer
to discover work that arrived unseen. A wake that finds eligible work continues it within the seat's authority, not
only logging that it saw it; for an Inspector, eligible work includes review.

**[NEW] Report on finish, check on a timer; never poll.** Every read of a shared folder or chat costs money, and a seat
that keeps checking for new files in a loop runs up that cost whether or not anything has changed. So:
- When a seat finishes a task, it files its report in the coordination area (its `REPORTS/<SEAT>/` stream or outbound
  stream), writes its FINISH receipt, and then checks once for new work: pushes, thread entries and reports addressed
  to it that arrived while it worked. Filing a report is also a check. If it finds eligible work, it takes it on (a new
  START in its receipt). If not, it stops; from then on its timer is what makes it check again. It does not stay awake
  watching for the next instruction.
- The director sets a timer for each seat, in that seat's own app, at a fixed interval: for example **5 minutes** for
  the router and for any seat others are waiting on, **15 minutes** for builders on active work, **30 minutes** for
  reviewers and slow work. The booklet records each seat's interval; only the director changes it.
- On each wake the seat checks only what is new since its last receipt: pushes and thread entries addressed to it, and
  reports it is waiting for. If something is eligible, it does the work and reports. If nothing is, it logs `FINISH
  nothing eligible` and waits for its next wake. A seat never starts a polling loop, watcher or extra timer of its own.
- Event triggers (above) are still preferred where a tool has them; the timer is the floor, not a reason to poll.

**[NEW] Pausing and standing down.** A seat or a whole project is paused by stopping its wakes, never by deleting
anything. A seat with no timer and no new instructions does no further work, so turning its timer off spools it down.
1. **One seat now:** the director, or the router in a push, tells the seat to turn off its timer and stand down. The
   seat confirms in its receipt (`FINISH STOOD_DOWN`). If the seat cannot turn off its own timer, the director turns it
   off in the app.
2. **One seat after a task:** the director tells the router "after <SEAT> finishes <task>, tell it to turn off its timer
   and stand down." The router sends that push after the seat's FINISH report, not before (one operative instruction per
   target, Section 5).
3. **The whole project:** the director tells the router, or any seat that can write to the thread, to post one entry
   addressed to all seats, `PAUSE`, which names one of two modes:
   - **SAVE AND STAND BY:** each seat finishes or checkpoints its current step, files a report saying where it stopped
     and how to resume, keeps its timer on, and takes no new work until a `RESUME` entry.
   - **STAND DOWN:** each seat checkpoints and reports the same way, then turns off its timer.
   Each seat confirms in its own report and receipt; the router lists who has confirmed and who has not, and the
   director turns off in the app any timer a seat could not turn off itself.
4. **Resume:** the director or the router posts a `RESUME` entry naming the `PAUSE` entry it ends, and the director turns
   the stood-down seats' timers back on. Each seat starts from its own pause report.
Only the director can guarantee that a timer is off, in the app itself; a written instruction cannot (Section 14).

**[USED] Task states** for execution seats (they ran in both games); **[NEW] this exact syntax**: `TAKEN <task> <base commit>` → `BUILD_READY <final commit> <tests run and
their output>` → `MERGED` | `RETURN_FOR_FIX <reason>` | `BLOCKED <reason>`.

---

## 7. AUTHORITY

**[USED]**
- **One integrator per repository** merges into the main line. Builders work in their own branches or worktrees and hand
  over a commit and its test output. Reviewers read; they do not write source.
- **The director decides** scope, spending, releases and anything irreversible. Record each decision with the director's words.
- **No AI deletes anything.** Move files to `_TRASH/`; the director empties it. If a guard blocks an action, log it and
  stop; never route around a guard.
- **Credentials stay out of the project.** Keys and tokens never sit in project folders, and are never written into a
  file, a report or a log. **[NEW] the handoff:** a task that needs authentication names the approved method (for
  example "the director runs the login" or "the tool's own credential store"); naming it does not authorize any seat to
  read, copy or disclose a credential.

**[USED] Be honest about isolation.** Unless the tools enforce permissions, the separation between seats rests on
instructions, separate folders, worktrees and audits. Say so in the README, and record the actual permission boundary
wherever one exists.

---

## 8. EVIDENCE

**[USED]**
- **Files, not summaries.** A claim about a result cites the file and line. A chat summary is not a result. Review the raw
  file or log, not a summary of it.
- **Labels.** Mark claims [RECORD: file] (backed by a cited file), [RECOLLECTION] (from memory) or [OPINION].
- **Re-read after context loss.** After your context has been compacted or reset, re-read the source before quoting any
  figure. (This rule came from a seat that quoted test figures from memory after a compaction; none of them were in the
  source.)
- **Evidence settles disputes, not votes.** Seats do not vote. A counterexample from the files outweighs any number of
  agreeing seats.
- **A slipped mistake becomes a check** where one can be automated: add a test, a lint rule or a scan, and record it.

---

## 9. LEDGERS

**[USED] An error ledger with separate fields.** **[NEW] these exact columns** for ERROR_LEDGER.csv:
```
id, date, maker_seat, maker_family, stage, what_broke, detector_seat, detector_family, shared_credit,
clearance (none / maker / same_family_peer / automated_check / unknown), clearance_ref, scope_match (yes / no / unknown),
catch_ref, fix_ref
```
Write "not recorded" for anything the record does not show, and keep shared credit as shared. Fill `clearance` only from
a file that states the work was done, correct, verified, passing or ready; a bare claim, a finding or a passing gate list
is not a clearance. `scope_match` is "yes" only when the clearance and the catch concern the same artifact and the same
requirement, read at both lines. **[USED]** this test was applied to a curated set of 34 candidate episodes in the paper,
not to every incident; whether to apply it to every row is the director's choice.

**[NEW] DECISIONS.csv:** `id, date, options, chosen, director's words, source file:line, what changed, outcome
(paid_off / mixed / added_overhead / reversed_later / open / not established)`. One decision per row; a reversal is its
own row linked to the first. **[USED]** the practice of recording the director's decisions with their words and source.

---

## 10. PROPORTIONALITY

**[USED]** Procedure serves the goal. The director sets the review limit for each task (how many rounds, which seats) and
can end a review at any time. **[USED]** Retire a check when its phase is over, and record the date.

**[NEW] defaults the director can change:** a trivial or mechanical check needs one seat and a deterministic test; reserve
cross-family review for architecture, shared rules, things that are hard to undo, and releases; when written
back-and-forth stops converging, run a check or ask the director to rule.

---

## 11. THE CONTINUITY CUE (optional, Inspector seats only)

**[USED]** If the director likes, the Inspector opens and closes its messages in an agreed voice. The paper's author
observed that when a long design conversation dropped that voice and drifted into a generic tone, it was drifting from
its protocol, in his experience as it neared its context limit. If the voice drops, check the conversation against the
files, or consider handing over to a fresh seat. **Never add the voice automatically**: a stamped-on signature would
always be present and the cue would mean nothing. It is a reason to check, not proof of anything, and its reliability
has not been measured. Planner and execution seats run plain.

---

## 12. SCIENCE PROFILE (only if the director chose SCIENCE)

1. **[USED] Lock the protocol before its deciding data or results are used:** every deciding test, threshold, order of
   work, and what happens if an early test fails. Record the SHA-256 of every locked file in `LOCK/`, and anchor the
   hash list with OpenTimestamps. A timestamp shows a file existed by that time; it does not show the content is right
   or that anyone was blind.
2. **[USED] Record the real chronology, separately:** when each artifact was pushed to version control, when it was first
   timestamp-anchored, and every later change, exception or deviation, each with its own record. Never describe a later
   artifact as locked earlier than its own record shows.
3. **[USED] Fence the data** that may confirm the hypothesis before design begins, outside every seat's workspace. No
   seat opens it until the locked rules say so.
4. **[USED] Blind rebuild:** a seat from a different model family implements the analysis from the locked text. Define
   before the run who may see the rules, the eligible inputs and each other's outputs before comparison; give no seat a
   broad shared credential or folder access that would defeat this. Keep each pipeline's instructions, reports and
   results in its own `PIPELINES/<NAME>/` folders, delivered as Section 3 describes. Both freeze their results before comparison.
5. **[USED] Blindness audit:** after the run, scan the record for signs that the blind seat read the other's work. State
   exactly which records the audit covers. An incomplete audit is recorded as incomplete.
6. **[USED] Report the result whichever way it goes,** with the open issues preserved. **[NEW] wording:** include a record
   of material errors and the attributions the sources support, subject to the director's disclosure decisions; unknown
   attribution stays unknown, and private data stays private. The director decides any release.

---

## 13. WORKED HANDOFF (synthetic example; every name and file is invented)

Project: a small command-line tool. EVERYDAY profile. Seats: DIRECTOR; PLANNER (browser; routes work, authorized by the
director); INSPECTOR (browser; independent reviewer); CODE (integrator); GEM (builder); CDX (tester).

1. DIRECTOR, to the Planner: "Add CSV export. Exports must never include the `password` column."
2. PLANNER posts `THREAD/0012_PLANNER_2026-01-05_1000_CSV_EXPORT_SPEC.txt` with the requirement and the forbidden column,
   and a decision row (below).
3. PLANNER writes `PUSHES/0013_PLANNER_2026-01-05_1005_PUSH_GEM_CSV_EXPORT.txt`:
   ```
   WHO RUNS THIS: GEM, existing session, current model. Effort: routine.
   READ: COORDINATION/, WORKSPACES/GEM/. WRITE: WORKSPACES/GEM/ (branch gem/csv), REPORTS/GEM/, RECEIPTS/GEM.txt.
   1. Add CSV export per THREAD/0012. 2. Tests for the forbidden column. REPORT: REPORTS/GEM/, next number.
   A fix after an in-scope RETURN_FOR_FIX from CODE is authorized under this push; anything out of scope needs a new push.
   ```
4. GEM wakes. `RECEIPTS/GEM.txt`:
   ```
   2026-01-05T10:07Z | GEM | W0031 | START  | trigger=file | item=PUSHES/0013
   2026-01-05T10:41Z | GEM | W0031 | FINISH | REPORTS/GEM/0004_GEM_2026-01-05_1041_BUILD_READY.txt
   ```
   The report: `BUILD_READY a1b2c3d; tests: 12 passed; export complete.`
5. CODE wakes (`W0019 START trigger=file item=REPORTS/GEM/0004`), reads the diff and the tests, not GEM's summary. No test
   checks the forbidden column. CODE writes one; it fails. CODE posts
   `REPORTS/CODE/0007_CODE_2026-01-05_1102_RETURN_FOR_FIX.txt`: "RETURN_FOR_FIX a1b2c3d: export includes `password`; rule
   THREAD/0012 line 3; failing test attached." Receipt: `W0019 FINISH RETURN REPORTS/CODE/0007`.
6. ERROR_LEDGER row:
   ```
   E001,2026-01-05,GEM,FamilyB,build,"password column exported",CODE,FamilyA,none,maker,REPORTS/GEM/0004:1,yes,REPORTS/CODE/0007:1,pending
   ```
7. GEM fixes on `gem/csv`, posts `REPORTS/GEM/0005_..._BUILD_READY.txt` (`e4f5a6b; 13 passed, incl. forbidden-column
   test`). CDX runs the tests on `e4f5a6b` independently and posts `REPORTS/CDX/0002_..._VERIFIED.txt`. CODE merges and
   posts `REPORTS/CODE/0008_..._MERGED.txt`. The keeper fills E001's fix_ref with `REPORTS/CODE/0008`.
8. The INSPECTOR, on its own wake, reviews the handoff files (THREAD/0012, PUSHES/0013 and the GEM, CDX and CODE
   reports) and posts `INSPECTOR/FROM_INSPECTOR_0003.txt`
   (no blocking note). Nobody waited for it before merging; the director decides the release.
9. **Recovery path.** GEM's session hits its context limit between steps 5 and 7. A fresh GEM session reads
   `000_README_PROTOCOL.txt`, `SEAT_LIST.txt`, `BOOKLETS/BOOKLET_GEM.txt` and its own receipt file. Its last receipt
   (W0031) shows PUSHES/0013 was acted on, with FINISH REPORTS/GEM/0004. It then lists the files addressed to it by
   created time, not by number, so a late arrival with an older number is not missed. The listing only finds
   candidates; it identifies each by folder, exact name and SHA-256. It finds REPORTS/CODE/0007 with no receipt of its
   own disposing of it. A missing FINISH does not prove the work was not done (the work may have finished and only the
   log failed), so before repeating anything it checks the artifacts: no REPORTS/GEM/ file after 0004 exists, the
   branch tip is still `a1b2c3d`, `git status` shows no uncommitted work, and the failing test still fails. Only then
   it logs `W0032 START trigger=resume item=REPORTS/CODE/0007` and resumes under push 0013. It does not re-send 0004 or
   answer 0013 again.

Decision row from step 2:
```
D001,2026-01-05,"include all columns | exclude password","exclude password","Exports must never include the password column.",THREAD/0012:2,"export spec fixed",open
```

---

## 14. WHAT NEEDS A HUMAN OR A CONNECTOR

- Creating accounts, buying subscriptions, setting timers or triggers in each app, and any login (the director).
- Turning a seat's timer off or back on when the seat cannot do it itself (the director; Section 6).
- Relaying a message to a seat that cannot read the coordination area (the director, or a connector if one exists).
- Emptying `_TRASH/`, approving releases, and spending money (the director).
- Anything the director has marked off-limits.

A prompt cannot enforce a fence, a timer or a permission by itself. Where enforcement matters, use the tool's own settings
or a guard script, and say which.

---

## 15. BOOTSTRAP (do this after the inputs, then stop for the director's go-ahead)

1. Create the folder tree (Section 3).
2. Write `000_README_PROTOCOL.txt`: this prompt, cut to the chosen profile, with the project's names filled in, and a
   plain statement of which separations are enforced by tools and which are instructions only.
3. Write `SEAT_LIST.txt` from inputs 3 and 6.
4. Create an empty receipt file per seat, and the two ledgers with their header rows.
5. Write `BOOKLETS/BOOKLET_<SEAT>.txt` for each seat: its role, what it may read and write, how it wakes (its timer
   interval as the director sets it, and any event trigger), which numbered stream it writes and how it numbers it, what
   it reports, and how it stands down (Section 6). The bootstrap does not turn on any timer; the director does.
6. Post `THREAD/0001_<you>_<date>_<time>_READY.txt` listing everything created and the next free thread number, and ask
   the director to confirm before work starts.

---

## 16. IF THIS WORKS FOR YOU

The paper's author is happy to talk with teams who try this on real work, including where it fails. Bring one difficult
handoff from your own project; see whether this records the decision and catches something your usual review misses.
Contact details are in the paper's release repository.

---

## TRACE TABLE: where each [USED] clause came from

Sources are files in the paper's records: physics entries and pushes are in the version 2 release or fingerprinted in
the paper's Appendix D; game sources are the private reports, quoted in the paper in excerpts.

| [USED] clause | Section | Origin (project: record) |
|---|---|---|
| One desktop seat per family + browser Inspector | 2 | all three: thread 989; seat crosswalk (paper Appendix A) |
| Planner + second Inspector for heavy work | 2 | physics: 000_README_PROTOCOL; thread 797; thread 989; crosswalk CW-02 to CW-04, CW-10a/b |
| Placement by mode, as a rule of thumb | 2 | all three: thread 975E (the director's rationale) |
| Role names survive model changes | 2 | physics: threads 516, 644, 646; crosswalk CW-05 to CW-07 (Argon through three Gemini versions) |
| Shared record, private workspaces, fenced data | 3 | Hostile Takeover booklets and slots; physics: fenced datasets and pipeline folders |
| Shared folder is not write authority; say so | 3, 7 | physics: v2 paper §10.4 (isolation by instruction and audit) |
| Four digits, because sorting broke | 4 | Wicked Wyoming: Argon report L285; Hostile Takeover used four digits from its first day |
| Reply number reserved by the request | 4 | physics: thread 994 ("reply as 995_ARGON") and earlier planner requests |
| Thread preserved; corrections as new entries; SUPERSEDED_ | 5 | physics: thread practice; standing rules (no AI deletes) |
| Entries name their reply and the files read | 5 | physics: Argon entries 973 to 997 (the exact header is [NEW]) |
| Push states workspace, instance, model, folders, effort | 5 | physics: PLANNER_PUSH 145 to 155; threads 755, 790 |
| Report answers its push by number, with hashes | 5 | physics: CODE_REPORT_121 answering PLANNER_PUSH_153 |
| Lesson of the stop and reversal | 5 | physics: v2 paper §12.1; planner entry 931 |
| Task states TAKEN, BUILD_READY, MERGED, RETURN_FOR_FIX, BLOCKED | 6 | Hostile Takeover report L23, L41, L137; Wicked Wyoming Inspector report L42, L72 |
| Read receipts at wake and finish | 6 | physics: ARGON_RECEIPTS, INSPECTOR_RECEIPTS; Hostile Takeover: RECEIPTS_* |
| What a receipt can and cannot show | 6 | physics: thread 805 |
| Receipts never block work | 6 | physics: timers-as-fallback ruling (Appendix B, GD-26e) |
| Timers as fallback; a wake must act | 6 | physics: thread 802 (GD-26e); Hostile Takeover 0045 (ten idle wakes) |
| One integrator; isolated builders; read-only reviewers | 7 | Hostile Takeover report §1; Wicked Wyoming from 15 November |
| Director decides; decisions recorded with their words | 7, 9 | physics: decision examples (paper Appendix B) |
| No AI deletes; guard; never route around | 7 | physics: delete guard; cleanup pushes 148 to 151 |
| Keys never in project folders | 7 | physics: standing rule on API keys and tokens |
| Files not summaries; raw logs | 8 | Wicked Wyoming: 10 November review from a summary file (Argon report L57, L153; one seat's report); physics: v2 paper §12.6 |
| Source labels | 8 | the four text game reports (CODE_REPORT_113) |
| Re-read after context loss | 8 | physics: entries 458, 462, 463 |
| No voting; evidence settles | 8 | physics: entries 954, 955; Wicked Wyoming: 11 November catches |
| Slipped mistake becomes a check | 8 | Hostile Takeover 0522, 0532; Wicked Wyoming 3058 |
| Error ledger with separate fields | 9 | physics ledger and Hostile Takeover ledger (paper §5.1) |
| Clearance and scope test, on curated episodes | 9 | physics: PLANNER_PUSH_152, 153; METHODOLOGY_CLEARED_EPISODES_r2 |
| Process serves the goal; director sets review limits | 10 | physics: the director ending the cold-read rounds (GD-18, GD-21); thread 993 |
| Retire checks by phase | 10 | Hostile Takeover 0316 |
| Continuity cue as the author's observation; never auto-added | 11 | 977_PLANNER, 980_PLANNER |
| Lock before deciding data or results are used | 12 | physics: v2 paper §3.1 |
| Chronology recorded separately | 12 | physics: Direct 059; v2 paper §10 |
| Fenced data | 12 | physics: GD-04 |
| Blind rebuild; visibility defined before the run | 12 | physics: v2 paper §3, §10.4 |
| Blindness audit with stated coverage | 12 | physics: v2 paper §10 |
| Report whichever way it goes; open issues kept | 12 | physics: version 1 and version 2 papers |
