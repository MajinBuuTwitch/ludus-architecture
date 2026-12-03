---
title: "The Ludus Architecture"
subtitle: "An Auditable Workflow for Human-Directed Multi-Model Work"
author: "Gregory Mandarano (WickedAI)"
date: "Version 1.0 · 3 December 2026"
geometry: margin=1in
fontsize: 11pt
mainfont: "DejaVu Serif"
sansfont: "DejaVu Sans"
monofont: "DejaVu Sans Mono"
mathfont: "Latin Modern Math"
colorlinks: true
header-includes: |
  \usepackage{longtable}
  \usepackage{pdflscape}
numbersections: true
---


# Abstract {.unnumbered}

One person, who does not write code and is not a physicist, directed thirteen AI seats from three model families
(Anthropic's Claude, Google's Gemini and OpenAI's GPT/Codex) across three projects at once: a pre-registered test of
his own cosmological model, which the test sank and which was published with its failure; a self-simulating
Western town game, Wicked Wyoming, submitted to Steam for review with a demo and a release build; and a three-day
development record from a second game, Hostile Takeover. The seats coordinated through plain text files in shared
folders: numbered entries that are kept as written, with corrections filed as new entries, instructions out and
reports back, read receipts, and timers used only as a fallback. This paper describes that operating setup, which we call the Ludus Architecture, and
reports what its records show. Each project keeps its own error ledger, and the ledgers are never summed across
projects. In each project's records, mistakes made by seats of one family were caught by seats of another, and
each project has at least one documented case in which the seat that made the mistake had already reported the
work as done before a seat of another family found the fault. Selected examples from the archive show the human
director's decisions and what each changed. These are case histories, not a controlled comparison, so they give
no rate at which this setup catches errors compared with a single model. With the paper we release the Lanista
Prompt, a complete written specification from which another AI can set up the same structure.

# Introduction

AI models now write code, run analyses and review each other's work for hours at a stretch. The failure that
matters most in that work is not the obvious crash. It is the confident result its own author has already
checked and passed: test figures posted as proved after the model's context was compacted, when they were not in
the output; a game feature its maker reported ready, which had also passed the automated checks, and which still
broke a rule of the game; a review that reported its quotations verified by exact search, when they were not in
the paper under review. All three come from the records in this paper, and in each the seat that made the mistake
had already reported the work as proved, ready or verified before a seat of another model family found the fault
(Section 5.3).

This paper is a field study of one way of working with that problem. From October to early December 2026,
the author ran three real projects with several AI model families at once. Each family's seats did their own work
in their own tools, wrote their results to files, and were reviewed by seats from other families. A human
director made the decisions. The setup grew out of one project, a pre-registered test of the author's
speculative cosmological model, and was then carried into two game productions (Section 4).

We make four bounded contributions:

1. **An operating template** (Section 3): which seats a project gets, where each seat runs, how they coordinate
   through files, who may change what, and the rules for evidence. It is described as it was configured and
   used, with the places where the record shows it held and the places where it did not.
2. **Three case records** (Sections 4 and 5), with an error ledger for each project, the mistakes caught by a
   different model family, and a curated set of episodes in which the maker had already cleared the work before
   another seat found the fault.
3. **Decisions from the archive** (Section 6): selected, sourced examples of the human director's decisions,
   including the costly ones and the ones he reversed. They are examples, not a measure of how much he directed.
4. **The Lanista Prompt** (Section 10): a written specification of the template that another AI can follow.

We do not claim that coordinating AI agents through files is new, that this setup beats a single model, or that
any result of the physics project is correct. The physics model failed its registered test, and the paper that
reports that failure is public (Mandarano 2026b).



# One day of operation

Figure 1 shows the thirteen seats configured on that date (thread 989) over one 24-hour window, from 12:00 UTC on
2 December to 12:00 UTC on 3 December 2026, and what the logs record each of them doing. The numbers were counted
by Code's script from receipt logs and dated files only; where the sources checked hold no attributable record of a
seat in the window, the figure says "unknown" and no number is filled in. The map file, the script and its counting
rules are released with this paper in screened form (METHODOLOGY_ONE_DAY_MAP_r2_SCREENED; Appendix C). That
version corrects the first count (r1): re-running the script showed that 631 commits first credited to Wicked
Wyoming were Hostile Takeover's (CODE_REPORT_122). Figure 1 is drawn from the screened r2 file. The original logs
stay private, so a reader can check how each number was counted, but cannot recount it from the logs.
Counts are per project and are not added together.

**Physics** (five seats). The planner posted 26 thread entries, 24 instructions to Code and 6 notes to the Codex
Inspector. Argon received 6 planner entries and answered each. Code wrote 575 lines to its status log, 471 of them
its automatic three-minute checks, and filed 18 reports. The Codex Inspector woke on its timer 257 times (the
median gap between wakes was three minutes, the longest 63) and filed 14 notes. For the browser Physics Inspector
there is no attributable record in the sources checked for this window.

**Hostile Takeover** (four seats). The receipt logs show Code waking 109 times, taking 7 tasks and posting 87
reports; Neon waking 541 times, taking 82 tasks and posting 147; Astra waking 356 times, taking 144 tasks and
posting 134. The Weapons Inspector logged no receipts in the window but posted 27 files. Reading the receipt lines
that name another seat's file, 201 reads went from Code's reports to Neon, 197 from Astra's to Neon, 40 from the
Inspector's to Neon, 15 from Neon's to Astra and 14 from Code's to Astra. The project's repository records 631 commits
in the window, all under the author's name, so they too cannot be split by seat.

**Wicked Wyoming** (four seats). This project keeps no receipt log. Code and Neon exchanged 14 addressed files, 7
each way. For the Codex seat and the Wicked Wyoming Inspector there is no attributable record in the sources
checked for this window. The game's
repository records 12 commits in the window, all under the author's name, so they cannot be split by seat.

Ten of the thirteen seats have a countable record in this window; for the other three the sources checked hold
none. We show them anyway, because a configured seat is not the same as an active one, and a browser seat with no
timer and no receipt log is visible in these sources mainly through the files it delivers.

**One handoff, end to end.** On 9 November Argon, the physics checker, posted test figures as proved (entry 458).
The planner, reading that entry against the output file it cited, found the figures were not in it (entry 462).
Argon re-read the output, withdrew the figures and rebuilt its account with line numbers (entry 463), and the
re-read-after-context-loss rule followed (Section 3.5). Each step is a dated file that anyone with the archive can
open: the claim, the check against the source, the disposition and the rule it produced. The worked example in the
Lanista Prompt (Section 10) walks a new maintainer through the same cycle on a toy project.

![One day of operation, 12:00 UTC 2 December to 12:00 UTC 3 December 2026: the thirteen configured seats, their recorded counts or "unknown", and the counted flows between them. Drawn from METHODOLOGY_ONE_DAY_MAP_r2_SCREENED; counts are per project and are not summed.](figures/figure1_one_day_map.pdf){width=100%}


# The architecture

## The seat template

Every project gets one seat in each model family's desktop tool: Claude Code (Anthropic), Gemini in the
Antigravity editor (Google), and Codex (OpenAI). Every project also gets its own Weapons Inspector, a ChatGPT
conversation in the browser that reviews the work independently and holds the project's design conversation with
the director. A project that is heavy on design or science adds a planner in the browser. In the physics project
the planner (called the Doctore) ran on Claude, and the project's Codex seat served as a second Inspector,
working from the files on a timer beside the browser Inspector the author spoke with directly. That gives four
seats for each game and five for the physics project: thirteen configured seats in all (thread 989; Appendix A).

The seats carry role names from the Ludus, the Roman gladiator school that gives the architecture its name. The
director is the Dominus, the planner the Doctore. The names are role labels. They make no claim that any model
has a persistent identity, and the handle of a seat stayed with the role when the model behind it changed: in the
physics project, the Gemini seat kept the name Argon through three Gemini versions (Appendix A, rows CW-05 to
CW-07). Appendix E maps every handle to its role and model.

## Placing seats by the kind of work

As a rule of thumb, seats that deliberate run in the browser and seats that execute run in desktop tools. This
is the author's design choice and rationale, not a law of the setup: the physics project's second Inspector, a
Codex seat, deliberated from a desktop tool. In the one-day window its receipt log shows a median gap of three
minutes between wakes, through the morning of 3 December (METHODOLOGY_ONE_DAY_MAP_r2_SCREENED); it later reported a fifteen-minute fallback timer, and the time
of that change is not recorded (Appendix A, CW-10a and CW-10b). The author's reason for the rule of thumb is
recorded: anything inside the desktop agents "treats everything like a bland assignment", while browser
conversations are "more iterative to the creative process that requires design work deliberation and
conversation" (thread 975E). The cost of the choice is speed. In the author's setup during this period, a
browser ChatGPT conversation woke on a schedule no more often than hourly, while the planner, on Claude, checked for
new work every few minutes. So the seat that coordinates (the planner) sits where the short timer is, and the seats that review
independently work on the slower rhythm without holding anything up. These are documented settings for this
period and these tools, not fixed properties of the products.

## The file bus

The seats do not talk to each other through any software layer. They write files to shared folders, mostly on
Google Drive, and read each other's files:

- **The thread.** A numbered sequence of entries, one file each, named by number, seat and time. The rule is
  to preserve entries as written and file corrections separately: a correction is a new entry, and a superseded
  file is renamed with the prefix `SUPERSEDED_` rather than deleted. The record shows the rule in use; plain Drive files cannot show that it was
  never broken.
- **Pushes and reports.** An instruction to an execution seat is a numbered push file, which states the workspace,
  whether the instance is new or existing, the model, the folders it may read and write, and what to report. The
  seat answers with a numbered report.
- **Read receipts.** A seat that wakes and starts a task writes one line saying so, with the time and the file it
  is acting on. The author calls this shared operational awareness: anyone, human or AI, can see who is working
  on what without asking. A receipt shows the event its seat reported, at the time it recorded. A missing or
  overdue receipt shows only that nothing was logged; it does not show whether the seat worked or not (thread 805).
- **Timers as a fallback.** A seat that finds work processes everything it can at once. Timers exist only to
  discover work that arrived while nobody was looking (the author's ruling of 30 November; Appendix B, GD-26e).

We make no claim that file-based coordination is new. What the record shows is how far this plain arrangement
carried decisions: through the work, independent review, recovery after a seat lost its context, and a recorded
disposition.

## Authority

These are the operating rules. Section 5.5 gives examples of each in use and the recorded exceptions, including
seats that changed roles and direct fixes by the integrator.

- **One integrator per repository.** One seat merges into the main line; builders work in isolated branches or
  slots; reviewers read and do not write source.
- **The human decides.** Scope, spending, release and anything irreversible are the director's calls. Decisions
  are recorded with his words.
- **No AI deletes anything.** Files are moved to a trash folder that the human empties himself. In the physics
  project a guard script blocked recursive deletes by the coding agent.
- **Isolation by instruction.** The separation between seats rested on instructions, separate working folders,
  git worktrees and after-the-fact audits, not on operating-system permissions. Section 7 dates the exceptions.

## Evidence rules

- **Files, not summaries.** A claim about a result cites the file and line it comes from. A seat's chat summary is
  not a result.
- **Source labels.** In the game projects' reports, each claim is marked [RECORD] (backed by a cited file),
  [RECOLLECTION] or [OPINION]. Between 86% and 97% of the labelled claims in the four text reports used here are marked
  [RECORD] (CODE_REPORT_113). These are shares of the labels the reports carry, including labels on ledger rows; the
labels themselves were not independently checked.
- **Re-read after context loss.** When a seat's context has been compacted, it re-reads the source before quoting
  any figure. This rule came from a failure: in November, the Gemini seat quoted test figures from memory after a
  compaction, and none of them were in the source (Section 4.1).
- **A slipped mistake becomes a check,** where an artifact shows that it did. Section 5.5 shows where this held and
  where it did not.

## The science profile

The physics project added rules that the games did not need. The rulebook, with its deciding tests, thresholds and
order of work, was locked before any version 2 fit to real data or any deciding result existed; synthetic checks
and runs on fake universes came before the lock (Mandarano 2026b, Section 3.1). The lock was fingerprinted with
SHA-256 and anchored in the Bitcoin blockchain through OpenTimestamps before the real-data Round 1 computation
began. The later artifacts, named a2 and r9 in the record, were pushed to GitHub before their steps, and their first
timestamp anchor came only after three later freezes; for those the GitHub push times are the earlier record
(Direct 059). Post-lock changes and exceptions are disclosed in the version 2 paper (Mandarano 2026b, Section 10).
Four datasets were fenced off before design began and stayed sealed through this run. A second pipeline was built
by a different model family from the frozen rulebook, under procedures meant to keep it from the first pipeline's
code and results. A scan after the run checked the files it covered for signs that it had read them; its finding
holds only for that coverage and within its documented limits (Mandarano 2026b, Section 10). An
OpenTimestamps proof shows that a particular file existed by a particular time. It does not show
who wrote the file, whether its contents are right, or that the seats were blind; those need the other records.

## The Ludus voice

In the Inspector seats, the gladiator-school framing is more than decoration. Each Inspector opens and closes its
messages in character, with a short scene among the Dominus, the Doctore, Argon and the Inspector. The author uses
this as a continuity cue: when a long design conversation drops the opening and the closing scene and drifts into
a generic assistant voice, he takes that as a sign that the conversation is drifting from its protocol, in his
experience as it approaches its context limit, and as a prompt to consider handing over to a fresh seat. Two design rules follow. The software
must never add the scene automatically, because a stamped-on scene would always be there and the cue would mean
nothing. And the cue is a reason to check the seat against the record, not proof of anything: nobody has
measured how reliable it is, and under heavy load the convention itself slips. The planner seat runs without it
by the author's choice, because its job is coordination (thread 980).



# Three case records

## Physics: a pre-registered test of the author's own model

**Purpose.** To test version 2 of the author's speculative cosmological model under rules fixed before any
real-data fit or deciding result (synthetic checks came earlier; Section 3.6), and to publish the outcome whichever way it went (Mandarano 2026b). Version 1 had been tested in October
and had failed (Mandarano 2026a).

**Seats.** The planner (Claude, in the browser); Argon, the design partner and record checker (Gemini in
Antigravity); Primary Multiverse Code, the orchestrator and archivist (Claude Code); a Physics Inspector in the
browser and a second one in Codex (GPT). For the run itself, two pipelines: Neon (Gemini) and a blind rebuild,
Astra (GPT in Codex), which built its own implementation from the frozen rulebook under procedures meant to keep
it from Neon's code and results (Appendix A, rows CW-02 to CW-13).

**Timeline.** Design from 31 October; the rulebook locked on 30 November and anchored before the real-data Round 1
computation; Round 1 run on 1 to 2 December; the paper and its public archive released on 3 December.

**Outcome.** "Round 1 sunk by the registered test: FAIL on (i) the shape check and (iv) T-e" (Mandarano 2026b,
Section 8). The two pipelines agreed on all seven deciding tests within the tolerances registered in advance
(Mandarano 2026b, Section 9; thread 951). One provenance gap is disclosed, separate from that agreement: the serial
run had timed out, and the record does not explain how the nine files in the serial-side folder used in the byte
check got there (thread 964). The post-run scan found no sign that the blind pipeline had read the other's work,
within the files it covered and its documented limits. The four fenced datasets stayed sealed through this run.

**Where it went wrong, and who caught it.** Two episodes show the setup at work.

- **Figures from memory.** On 9 November, after its context had been compacted, Argon (then Gemini 4 Argon)
  posted synthetic-test figures that were not in the source output (entry 458). The planner caught them, in the
  same entry withdrawing an error of its own (entry 462). Argon withdrew the figures and rebuilt the account from
  the output file, citing lines (entry 463). The rule that came out of it, re-read the source after any loss of
  context, now applies to every seat (Section 3.5).
- **A misread limit.** On 3 December the planner reported that one of the model's shape conditions was not
  binding. Argon read the per-sample file the planner had cited and showed it was (entry 954); the planner
  withdrew the claim (entry 955), and the paper's section on the result was rewritten.

**What it cost.** Twenty-three rounds of cold reading on the rulebook, and a late check, raised by the author, of
how long the registered runs would take (Section 7).

## Wicked Wyoming: a game in production

**Purpose.** To build and ship Wicked Wyoming, a self-simulating Western town game that runs along the edge of the
player's screen. As of 3 December the author had submitted it to Steam for review with a demo and a release
build, and beta 0.9.1 was in bug-fix and balance passes during the "coming soon" period (thread 988).

**Seats.** Code (Claude Code), the main implementer and the only seat that merges into the main line, with Sonnet
helpers in isolated branches and, from 10 to 14 November, Claude Fable as a specialist for frame time and memory;
the project's Gemini seat, renamed with each model generation (Argon, then Carbon, then Neon); its Codex seat, used
for performance work and targeted bug hunts (CODE_REPORT_121); and the Wicked Wyoming Inspector in the browser (Appendix A, rows CW-14 to CW-22 and CW-27). The repository holds 13,201 commits across all branches (12,202 on the main line)
(WICKED_WYOMING_CODE_HARNESS_DATA, L19).

**A reciprocal catch, 11 November.** Fable, on Claude, ran long performance recordings and wrote a review packet.
Astra, on GPT, checked the packet against the same memory maps and source code and corrected four points: where
the memory curve bends, what a resource counter means, a mislabelled timing, and a wrong starting figure. Fable
accepted all four. Carbon, on Gemini, ran its own probes on the author's machine and found new evidence about the
renderer; the Inspector then challenged Carbon where it went further than its evidence, and Fable corrected one of
Carbon's assumptions against the game code. All three families caught errors from another family within one day,
and the catches are corroborated across the project's reports (WICKED_WYOMING_HARNESS_REPORT, L94 to L102 and L861
to L865). The project's Inspector adds its own caution: a single model could have re-read the maps and caught the
same points. What the record shows is that a different review context did.

**A change of method.** On 19 November the project ran six discovery agents in parallel. They produced about 1,100 findings in eight hours, along with a backlog of merges and
confirmations. On 22 November the author challenged the ticket-by-ticket approach, and the project moved to
root-cause sweeps: find the shared contract behind a group of bugs and fix it once (WICKED_WYOMING_HARNESS_REPORT,
§2 and §9).

**A catch reported by one seat.** The Gemini seat's own report records that on 10 November a GPT review, working
from a summary file, approved a font cap that was throwing 210,720 errors in the game's log, and that Argon found
them by opening the log (WICKED_WYOMING_ARGON_REPORT, L57 and L152 to L154). The project's other reports do not record this
episode; they record the Inspector catching Argon's own overclaims on the same day (mixed memory baselines and a
misquoted design rule).

## Hostile Takeover: a three-day development record

**Purpose.** A second game, built with the full template from its first day. This record covers 1 to 3 December,
from the setup of the folders to numbered reports reaching sequence 0880 (HOSTILE_TAKEOVER_HARNESS_REPORT, L5 and
§2). It
does not show the game complete or released.

**Seats.** Code (Claude Code), the only seat that writes the main line; Neon (Gemini in Antigravity), first the
main engineer and later a content coordinator, with helpers; Astra (Codex), the second engineer and tester, with
helpers; and the Weapons Inspector in the browser, which reviewed on an hourly schedule and held the design
conversation with the author (Appendix A, rows CW-23 to CW-26).

**The loop.** The author set the design and its limits, the Inspector turned them into work orders, Neon and Astra
built in their own branches and reported the result with its commit and test output, and Code reviewed, merged or
sent the work back. Each seat logged a receipt when it woke and took a task.

**A documented return.** Neon submitted a candidate for one part of the game and reported it ready (report 0125).
It passed scope and validation checks (HOSTILE_TAKEOVER_HARNESS_REPORT, L177). Code returned it for violating a gameplay invariant set in an earlier
design note, naming the rule it broke (Hostile Takeover reports 0125, 0126 and 0181). The game is unreleased, so we
do not describe the mechanic. The project's report cites the return but not the revised candidate or its
acceptance, so we present it as a documented return only.

**The record.** The project's Inspector logged 70 incidents over the three days, with the maker, the catcher, the
stage and the evidence file recorded where known (32 rows have no recorded maker; Section 5.1), each labelled by
source.


# What the records show

Each project keeps its own ledger, built differently, and the tables below are never added across projects.

## The error ledgers

| Project | Ledger | Rows | Built by | What a row is |
|----------|-------------|-----:|------------------|----------------|
| Physics | `METHODOLOGY_PHYSICS_LEDGER_r1` | 535 | Code, by script, from the thread, design log, reports and Inspector channel | one incident as its source records it |
| Hostile Takeover | HT Inspector's ledger (cross-tab r1) | 70 | the project's Inspector | one observed incident or defect class, 1 to 3 December |
| Wicked Wyoming | Inspector Register A | 138 | the project's Inspector | one recorded failure or correction |
| Wicked Wyoming | Inspector Register B | 210 | the project's Inspector | one bug in the formal bug ledger |
| Wicked Wyoming | Code error ledger (CSV) | 1,505 | the project's Code | one fix or revert commit traced in git |
| Wicked Wyoming | Argon's ledger | 31 | the project's Gemini seat | one incident in its own report |

Fields are missing where the sources are silent, and the tables say so. In the physics ledger, 17 rows have no
recorded maker and 22 no recorded detector; in Hostile Takeover's, 32 of 70 rows have no recorded maker (30 of them
with a named detector, 2 with a test as the detector), and 31 rows fall in the "not established" category, the 30
plus one row whose maker is known but whose detector was not recorded. In Wicked Wyoming's Register B, no row
records its maker. In a sample of 30 rows from the Code CSV, 24 were real defects
(WICKED_WYOMING_CODE_HARNESS_DATA, L87); that is the result in the sample, not a precision estimate for the full
file.

The physics ledger also has a parallel record: the rulebook's own error ledger from the design era. Code counted it
in the ledger's notes and did not merge it, because merging would count the same errors twice. The review rounds on
drafts (the cold reads and the Inspector's draft reviews) are summarized one line per round in the notes, not as
rows. The physics ledger counts the incidents its sources record under Code's stated inclusion rules; incidents
nobody wrote down, and the itemized findings of review rounds, are not in it (METHODOLOGY_PHYSICS_LEDGER_r1_NOTES).

## Mistakes caught by a different model family

| Project | Rule | Count | Of |
|--------|--------------------|-----:|-----:|
| Physics | maker's family stated, at least one detector from another family | 295 | 535 |
| Physics | maker's family stated, detected only within the same family | 159 | 535 |
| Physics | neither rule applies (breakdown below) | 81 | 535 |
| Hostile Takeover | maker's family stated, at least one named detector from another family | 26 | 70 |

The 81 physics rows outside both rules fall into these source categories, counted by Code's script from the
ledger with this order of precedence, because a row can have more than one property: maker's family not
recorded, 17; then joint or multi-family cells that neither rule counts, 9; then by detector: the author, 33 (one
of them with the author as maker too); an automated check, 2; not recorded, 20 (METHODOLOGY_PHYSICS_LEDGER_r1_NOTES;
CODE_REPORT_122). The Hostile Takeover figure reproduces the report's own
"another family" label row for row (CODE_REPORT_115). Many of the physics rows detected within the same family are
the planner correcting itself. For Wicked Wyoming, the
registers do not record makers consistently enough for this count (Register B records none), so we give examples
instead (Section 4.2).

These are counts of what the records captured, not rates. They say nothing about how many of these mistakes a
single model would have caught on its own (Section 8).

## Caught after the maker had cleared the work

The point at the heart of this paper is narrower than "another family caught a mistake". It is that a seat had
already reported the work as done, correct or passing, and a seat from another family then found the fault. To
show that, a row needs two artifacts: the clearance and the catch, covering the same work.

Code checked 34 candidate episodes against that rule, typing each clearance as made by the maker itself, by a peer
of the same family, or by an automated check, and confirming an episode only where both artifacts were opened at the
cited lines and cover the same work and the same requirement (METHODOLOGY_CLEARED_EPISODES_r2). Code's file marks
ten as confirmed. On review, two of those do not meet the rule: in one (P4) the earlier statement was an assertion
inside an instruction that itself ordered the check, and in the other (P7) the author changed what he wanted after
the work was reported done, which is a change of requirement, not a missed defect. That leaves eight: three in the
physics record, one in Hostile Takeover and four in Wicked Wyoming. So of the 34 candidates, eight qualify, fourteen
are unknown and twelve fall outside the qualifying set. Within the eight, in six the seat that caught the fault was
from a different model family from the seat that cleared it, and in two the same seat caught its own earlier claim
later. Of the fourteen unknown, in six a clearance exists but covers a different requirement or only passing gates,
two have no single clearance artifact, and six have sources that could not be found. Of the twelve outside, ten
have no documented clearance (mostly a finding or a belief rather than a statement that work was done, and in one
the "catch" was itself the error), and two are P4 and P7. These figures describe these 34 candidates only; they
are not a rate. Code's released disposition file gives both codings side by side: its original one (ten confirmed,
including P4 and P7) and the one this paper uses (eight qualify, fourteen unknown, twelve outside).

| # | Project | Clearance (type) | Caught by | What was cleared, and what was caught | Clearance → catch |
|----|-------|-------|------|-------------------|--------|
| P1 | Physics | Argon, Gemini (maker) | planner, Claude | test figures posted as proved; not in the source output | 458:109-111 → 462:29; withdrawn 463 |
| P2 | Physics | planner, Claude (maker) | Argon, Gemini | 22 error entries reported in; a single placeholder word stood in place of all 22 | 643:15, :29 → 645:48-49; admitted 646 |
| P6 | Physics | Argon, Gemini (maker), version 1 review | planner, Claude | quotes reported verified by exact search; not in the paper under review (Mandarano 2026b, Section 12.2) | Argon's review r2, line 6 → planner's paper notes, lines 21-27 |
| E011 | Hostile Takeover | Neon, Gemini (maker) | Code, Claude | a candidate reported ready; it violated a gameplay invariant set in an earlier design note | 0125:5 → 0126:13-17 |
| E29 | Wicked Wyoming | Neon, Gemini (maker) | Code, Claude | trailer clips reported complete and visually audited; a card in one clip vanished for 1.2 seconds | 3809:4, :7 → 3811:48-51 |
| E30 | Wicked Wyoming | Neon, Gemini (maker) | Code, Claude | all deliverables reported complete; checking real frames rather than contact sheets, a requested shot was missing | 3817:4 → 3819:6-10 |
| A038 | Wicked Wyoming | Fable, Claude (maker) | Fable, later | a scheduler change said to make nothing worse; it did, for some minutes | claims file :315 → :320 |
| E13 | Wicked Wyoming | Fable, Claude (maker) | Fable, later | the release build said to hold the frame-rate bar at full screen; a longer run showed it did not | claims file :57 → :68 |

In all eight, the clearance was made by the maker itself; none rests on a same-family peer's sign-off or on an
automated check alone. The line references are to the files named in METHODOLOGY_CLEARED_EPISODES_r2; the game
files among them are private, and their fingerprints are listed in Appendix D.

Opening the files also changed two attributions from the frozen reports' view. In Hostile Takeover, an incident
the report lists with no recorded maker was in fact Astra's submission, and Astra itself caught the fault (E022;
it stays unknown, because the clearance covers a different requirement). In Wicked Wyoming, a fix the Gemini seat's
report credits to Neon's self-audit was first flagged by Code, and Neon then found the cause (E29). Where this paper
quotes a report elsewhere, it gives what the report says; the table above uses the attribution the opened files
support (CODE_REPORT_121).

## Where Wicked Wyoming's three reports overlap

Wicked Wyoming's three reports were checked for shared incidents by a strict rule: the same date and a commit hash
or file name used by only one row in each report. The rule found three candidate groups across reports and none
spanning all three (CODE_REPORT_113). It does not match descriptions, so it cannot show that the remaining rows
describe different mistakes.

## The operating rules in practice

Each cell gives an example of the rule in use and, where the record has one, a limit or exception, with its source.
"Unknown" means no cited source supports that part of the cell.

| Rule | Physics | Hostile Takeover | Wicked Wyoming |
|---|---|---|---|
| One seat merges into the main line | unknown as a merge rule: the two pipelines were separate code bases, not merged | Code was the sole writer of the main line (HT report §1); it also made narrow direct fixes itself (HT report, L17), and once merged a task pointer instead of a final build, which an index check exposed (HT report, L193; HT 0609) | Code merged into the main line from 15 November (WW Inspector report §1, §3) |
| Builders isolated; reviewers read only | the pipelines were kept apart by instruction and audit, not OS permissions (Mandarano 2026b, §5.1, §10.4) | Neon and Astra built in their own slots; the browser Inspector read only (HT report §1) | the Codex seat began as a read-only auditor and was later reassigned to build, by design; the date of the change is not recorded in the sources cited (WW Inspector report §1, L22; WW Code data §1, L60-61) |
| Files over chat memory | after figures were quoted from memory, the re-read rule (entries 458, 462, 463) | limit: prose handoffs needed a 144-row crosswalk (HT 0606, 0618) | limit: one seat's flat folder outgrew its numbering (WW Argon report, L285) |
| A slipped mistake becomes a check | unknown | a reference auditor ratcheted from a measured count to zero (HT 0522, 0532) | a replay check added after a regression (WW 3058); limit: a contact-sheet check that missed what real frames showed (WW 3819) |
| Evidence settles disputes, not votes | the misread limit settled by the per-sample file (entries 954, 955) | unknown: no AI voting recorded (HT report, L53), but no dispute example cited | the 11 November catches settled against memory maps and source code (WW Inspector report, L94 to L102); limit: one approval made from a summary file, not the log, reported by one seat (WW Argon report, L57, L153) |




# The human director: decisions from the archive

The seats did the building, the counting and the checking. The decisions were the author's. This section shows a
selection of them, taken from the archive, with what was on the table, what he chose, where it is recorded and
what it changed.

**What this is not.** It is not a measure of how much of the work the author directed. The archive gives selected
examples that can be traced to a specific file and line, and it leaves out direction that was never recorded as a
ruling: live conversation, the wording of instructions, informal corrections. Argon assembled the examples from the
physics thread, the design log and the five game reports, up to and including thread entry 986, and the Codex
Physics Inspector checked a sample. That yields 56 single decisions; ten entries that bundled several decisions are
listed apart and not counted; and a dated addendum adds the decisions taken while this paper was planned (Appendix
B). An outcome is attached only where the record shows one; for seven decisions it does not, and they are marked
as not established. The body paraphrases his rulings for clarity; Appendix B gives his exact words where they fix
the scope of a decision.

**Decisions that held.**

- **Fence the test data first** (31 October). Before any design work, the author set aside four datasets that the
  model would never be fitted to, and made them the only data that could confirm it. They stayed sealed through
  the run and are saved for the next version (Appendix B, GD-04).
- **Refuse a procedure that would have disrupted other work** (25 November). Asked to remove plugins from the
  editor he uses to build his game, so that one seat could not reach a cloud drive, he refused, and the project
  adopted a narrower clause for the reading sessions in that editor, checked by a transcript scan. He had approved the removal earlier the same day; the
  reversal is recorded as its own decision (GD-19a to GD-19c).
- **Change method when the method was failing** (22 November, Wicked Wyoming). He challenged the ticket-by-ticket
  bug hunt and moved the project to root-cause sweeps (GD-40).
- **Retire checks that belonged to a later phase** (1 to 2 December, Hostile Takeover). He confirmed retiring
  compatibility checks for old saved games while the game was still being built, and redirected the seats from
  perfecting each feature to building breadth with cheap checks (GD-44, GD-45).

**Decisions with costs or mixed results.**

- **More review, then less.** In November he removed the cap on cold-reading rounds for the physics rulebook, which
  extended the review by seven rounds, and two days later ended the rounds at the twenty-third (GD-18; and GD-21, a bundled entry in Appendix B).
- **Cancel the timing run.** On 30 November he cancelled a paid pre-run benchmark, whose main purpose was to price
  the real run for budget approval and which would also have exercised a loader check, and ordered the test itself
  (GD-27). The test ran; the loader check went unexercised (thread 790), so the outcome is marked mixed.
- **Freeze and launch** (30 November). He stopped all further preparation and started the run (GD-24). The scanner
  that later audited the run had documented limits, which the freeze kept in place.
- **Defer the expensive calculation** (30 November). He deferred the Bullet Cluster calculations, to be run only if
  the model passed on the fenced datasets F1 or F2 (GD-25). The ruling reached the rulebook's text but was never
  relayed into the blind pipeline's code (Section 7).

**A worked example: the archive's checksum.** On 3 December, while the physics paper was being archived, Code
found that the ZIP file deposited on Zenodo was not byte-identical to the archive it had built, although the
deposit's checksum file described Code's version. Code stopped and set out two options (CODE_REPORT_111). The
author told it to verify; Code compared every file in the deposited ZIP with the tagged repository and found all
8,677 identical, the two ZIPs differing only as packages (CODE_REPORT_112). The author then decided to keep the
DOI and the deposited files and to correct the record publicly: the Zenodo description now names the deposited
ZIP and its own hash and states which archive the checksum file covers (Direct 059). The same correction is
recorded in the GitHub repository in a commit after the release tag (70986d4), which also adds Code's first report
(CODE_REPORT_111). A reader can check the checksum file, the deposited ZIP, the corrected description and that
commit. Code's second report (CODE_REPORT_112) is private and fingerprinted (Appendix D).



# What did not work

The records show the setup failing, and some of the failures were the setup's own. We list them because a reader
deciding whether to copy the arrangement needs them more than the successes.

- **Review that ran long, and a question asked late.** The physics rulebook went through 23 rounds of cold
  reading by fresh model instances over about three weeks, and the project waited on them; the author ended the
  rounds himself (GD-18, GD-21). The question of how long the registered runs would take came late, at the lock,
  and from the author. Run in series, the post-kill diagnostic alone would have taken between 3.5 and 35 days
  (Mandarano 2026b, Section 12.1).
- **A decision recorded in prose and not in code.** The author deferred the Bullet Cluster calculations unless the
  model passed on F1 or F2. The ruling went into the rulebook's text, but no push relayed it into the blind
  pipeline's locked code, so that pipeline computed the deferred calculations anyway: about 2 hours 16 minutes of
  Modal wall-clock time (Mandarano 2026b, Section 7.4). We report the time, not the money spent.
- **Contradictory instructions.** The planner sent one push telling a pipeline to stop a merge and a second,
  four minutes later, reversing it. The pipeline had already read the first. Planner entry 931 attributes about
  2 hours 50 minutes to the interrupted serial-merge work; how far that work had got when it was interrupted is
  uncertain. The rule adopted: one ruling per decision (Mandarano 2026b, Section 12.1).
- **Parallel discovery that outran confirmation.** In Wicked Wyoming, a six-agent bug hunt produced about 1,100 findings in eight hours and a backlog of merges and confirmations, with
  duplicate and stale reports. The author challenged the approach and moved the project to root-cause sweeps on
  shared contracts (Section 4.2). Of the 210 bugs in the Wicked Wyoming Inspector's Register B, 161 were merged
  without a marked check after the merge (METHODOLOGY_INPUTS_INDEX_r1, L155).
- **Files that did not scale.** One seat's flat folder in Wicked Wyoming grew past four thousand files, two
  entries received the same number, and three-digit and four-digit numbers stopped sorting in order
  (`WICKED_WYOMING_ARGON_REPORT`, L285).
- **Review from a summary.** A reviewer that read a summary file instead of the raw log approved a change that was
  throwing 210,720 errors in that log. This is reported by one seat's report only (Section 4.2).
- **Mistakes by the reviewers and the planner.** The checking seats made errors too. The Gemini checker gave
  numeric odds with no basis for them and called Wicked Wyoming a shipped Steam game, and withdrew both (threads 973
  and 976). The planner misread a scan limit as a deciding cause (953, corrected in 954 and withdrawn in 955),
  compared a one-dimensional separation with a two-dimensional one (withdrawn at 462), and told the author that
  every rule had been locked on Bitcoin before a single result existed, which overstated what the timestamps show
  (thread 970, withdrawn in the Inspector channel; INSPECTOR_TO_DOCTORE_096 and Direct 059). Code's first count
  for the one-day map credited one game's commits to the other, because it read the output of one command as
  another's; its own re-run of the counting script caught the error before release (CODE_REPORT_122).
- **Isolation that rested on instruction.** The record dates the places where separation between seats was
  weaker than a permission boundary (Mandarano 2026b, Section 10.4). From 19 to 25 November, Gemini cold readers
  ran with two Google plugins installed in their editor against the rule then in force; the reviewed transcripts of
  those rounds show no calls to them. On 25 November,
  after the author refused to remove the plugins from his shared game editor, a narrower clause allowed them for
  the reading sessions in that editor only, checked by a transcript scan; the pipeline sessions and the other
  reader kept the full rule (thread 704; GD-19a to GD-19c). A transcript scan sees only what the transcripts show,
  not a plugin's own background activity. On 26 November a separate operating-system account for the primary
  pipeline was dropped in favour of the existing account, with a scan before the data were analyzed, and the plugin
  clause with its scan was extended from the reading sessions to the primary pipeline's session (thread 716; GD-20a,
  GD-20b). And the blind rebuild ran without operating-system read isolation.
- **A deviation from the agreed order.** During the disk cleanup on 3 December, gate images were moved to a
  recoverable trash folder before their archive's copy on Drive could be checked byte for byte. The author
  authorized the move; it is recorded as a deviation (thread 984).
- **The continuity cue slipped under load.** Under heavy load the Inspectors' Ludus voice convention lapsed,
  which weakens the very signal it is meant to give (Section 3.7).

# Limitations

- **Case histories, not experiments.** Everything here comes from three real projects as they happened. The
  project workflows were not randomized or assigned for a comparison, and the incidents counted are those the records happened to capture. The counts
  describe these projects; they are not rates.
- **No catch rate against a single model.** The records show mistakes that one model family made and another
  caught, including mistakes the maker had already cleared. They cannot show how many of those mistakes a single
  model, checking its own work, would also have caught. We did not run that comparison.
- **Missing fields.** Many incidents do not record who made the mistake: in Hostile Takeover's report, 32 of the
  70 rows have no recorded maker. Where a field is missing we say so, and we do not fill it in.
- **Family independence is not guaranteed.** Different model families may share training data and blind spots.
  Work on independently written software versions found that independent teams can fail in the same places
  (Knight and Leveson 1986). Seats from different families may still make the same mistakes, and these records do
  not show how much, if at all, cross-family review reduces shared error.
- **Isolation by instruction.** The separation between seats rested on instructions, separate folders and
  audits, not on operating-system permissions.
- **Self-reported checking.** Several checks in this paper, including the citation checks on the decision
  examples, are reported by the seat that made them. Where a second seat checked them, we say so.
- **Private sources.** The five game-project reports are quoted in excerpts. Their full texts stay private; their
  SHA-256 fingerprints are published, so a reader can confirm a report's identity if it is released later, but
  cannot inspect it now.
- **The author reports on his own work.** The director of the work is also the author of this paper. The decision
  examples are selected from the archive, with their selection scope stated, and include costly and reversed
  decisions; they are not a measure of how much of the direction was his.

# Related work

**Multi-agent debate and critique.** Du et al. (2023) showed that language models debating each other can improve
factual accuracy and reasoning. Smit et al. (2024) found that off-the-shelf debate protocols often fail to beat
simpler baselines such as self-consistency without careful design. The Ludus differs in what passes between seats:
not arguments in a shared conversation but separately produced files, reviewed against their sources, with the
dispute settled by the artifact rather than by agreement.

**Failure taxonomies.** Cemri et al. (2025) built a taxonomy of multi-agent failures from 150 traces, grouping them
into problems of system design, misalignment between agents, and verification, and released a dataset of more than
1,600 traces annotated with it. Several of the failures in
Section 7 fall into their categories; the records here add cases from long, real projects across model families.

**Role-based agent frameworks.** MetaGPT (Hong et al. 2023), ChatDev (Qian et al. 2023) and AutoGen (Wu et al.
2023) encode roles and procedures in software. The Ludus encodes them in written instructions and plain files,
run in the tools each model family already ships, with one human director.

**AI systems for science.** The AI Scientist (Lu et al. 2024) automates parts of the research and writing cycle,
and Google's AI co-scientist (Gottweis et al. 2025) uses multiple Gemini agents to generate and debate
hypotheses. The physics project here used AI seats for the opposite purpose: to test a hypothesis under rules
fixed in advance and to publish its failure.

**Pre-registration, blind analysis and adversarial collaboration.** Prospective registration separates a planned
test from exploratory work (Nosek et al. 2018); Registered Reports add review of the plan before results exist
(Chambers 2013). Blind analysis hides results from analysts until their choices are fixed (MacCoun and Perlmutter
2015). Adversarial collaboration has opposing researchers agree a procedure in advance (Mellers, Hertwig and
Kahneman 2001). The blind cross-family rebuild in the physics project is a form of N-version programming
(Avizienis 1985), with the caution of Knight and Leveson (1986) noted above: independently built versions, and
independent model families, can still make correlated errors.




# The Lanista Prompt

A lanista owned and ran a gladiator school. The Lanista Prompt is a written specification from which an AI
assistant can set up the structure described in Section 3 for a new project: the seat template, the placement of
seats by the kind of work, the folder tree and file names, the numbered thread, pushes, reports and read receipts,
the rules of authority and evidence, the proportionality rule, an everyday profile and a science profile, and one
complete worked handoff, including how a fresh seat resumes after another has lost its context.

The prompt documents a setup. Every rule in it carries its origin: [USED], with the project and file where it was
used in the records behind this paper, or [NEW], for a convention introduced for the kit. Its worked example is a
toy project that walks one handoff from instruction to disposition, including recovery after a seat loses its
context. Argon's trace of each [USED] rule to its source and the Codex Physics Inspector's reviews of the text are
recorded in the thread (996 onward), and the release notes record the version they cleared. Those checks support what the prompt says about the records. They do not show what a
fresh model, or an outside team, will achieve with it; the author chose not to stage a trial, on the view that the
three case records are the evidence for the method and that a capable model will understand a well-written
specification.

The prompt states what needs a human or a connector to the user's own tools, contains no private paths,
identifiers or project content, and ends with a short route from the worked example to a conversation about a
pilot.

# Contributions and AI disclosure {.unnumbered}

The author, Gregory Mandarano, designed the setup, directed all three projects and made the decisions recorded in
Section 6 and Appendix B. He is accountable for the paper's content and decides its release. He does not write
code and is not a physicist.

AI use was substantial, and this paper was written with AI seats in the roles described in Section 3. The planner
(Claude Opus 5.5, in the browser) wrote the drafts. Argon (Gemini 4 Neon, in Antigravity) checked claims about the
record, built the seat crosswalk and the decision examples, and reviewed each draft. The Codex Physics Inspector
(GPT, in Codex) reviewed each draft; the browser Inspectors did not review this paper. Primary Multiverse Code
(Claude Code) froze, fingerprinted and counted the source files and builds the release files. The release notes
record the final build, the release checks and the author's approval. The game projects'
Inspectors, Code and Gemini seats wrote the five case reports on which Sections 4 and 5 draw. Each figure in the
paper traces to a file listed in Appendix D.

# Data and code availability {.unnumbered}

- **The physics project:** the version 2 release is public at
  <https://doi.org/10.5281/zenodo.24778676> and on GitHub (tag
  v2-round1-paper); its own file list is the inventory of what it contains. The ZIP deposited on Zenodo differs as
  a package from the ZIP described in the release's checksum file; the 8,677 files inside it are identical to the
  tagged repository, and the Zenodo description names the deposited ZIP and its own hash (Section 6). Version 1 is
  at doi:10.5281/zenodo.23868218. The four fenced datasets are not part of any release, and nothing in this paper
  releases them.
- **The game projects:** the five case reports are quoted here in screened excerpts. Their full texts stay private
  because they contain unreleased game content and personal details. The published SHA-256 fingerprints are those
  of the private originals, with an OpenTimestamps proof of the fingerprint list whose confirmation status at
  release is stated in the release notes (Appendix D).
- **The counts and the map:** screened summaries of the counts behind Section 5, the cleared-episode table as
  printed, and a screened copy of the one-day map with its counting script are released with this paper. These
  screened copies are new files with their own fingerprints; they are not the originals. The full count files and
  per-row ledgers draw on private sources and stay private; their fingerprints are listed.
- **The Lanista Prompt:** released with this paper, with its own version number and fingerprint.
- **Private records:** thread entries, reports and Inspector notes not included in the version 2 release, and the
  private Inspector channel, are not released by this paper; the cited ones are fingerprinted in Appendix D.


# References {.unnumbered}

Avizienis, A. (1985). The N-version approach to fault-tolerant software. *IEEE Transactions on Software
Engineering*, SE-11(12), 1491–1501.

Cemri, M. et al. (2025). Why do multi-agent LLM systems fail? arXiv:2503.13657.

Chambers, C. D. (2013). Registered Reports: A new publishing initiative at Cortex. *Cortex*, 49(3), 609–610.
doi:10.1016/j.cortex.2012.12.016.

Du, Y. et al. (2023). Improving factuality and reasoning in language models through multiagent debate.
arXiv:2305.14325.

Gottweis, J. et al. (2025). Towards an AI co-scientist. arXiv:2502.18864.

Hong, S. et al. (2023). MetaGPT: Meta programming for a multi-agent collaborative framework. arXiv:2308.00352.

Knight, J. C. and Leveson, N. G. (1986). An experimental evaluation of the assumption of independence in
multiversion programming. *IEEE Transactions on Software Engineering*, SE-12(1), 96–109.

Lu, C. et al. (2024). The AI Scientist: Towards fully automated open-ended scientific discovery. arXiv:2408.06292.

MacCoun, R. and Perlmutter, S. (2015). Blind analysis: Hide results to seek the truth. *Nature*, 526, 187–189.
doi:10.1038/526187a.

Mandarano, G. (2026a). A pre-registered falsification of a speculative multiverse model (MULTIVERSE v1). Zenodo.
doi:10.5281/zenodo.23868218.

Mandarano, G. (2026b). A pre-registered two-pipeline test of a dark-sector exchange cosmology: The Mandarano
Model, version 2, Round 1. Zenodo. doi:10.5281/zenodo.24778676.

Mellers, B., Hertwig, R. and Kahneman, D. (2001). Do frequency representations eliminate conjunction effects? An
exercise in adversarial collaboration. *Psychological Science*, 12(4), 269–275. doi:10.1111/1467-9280.00350.

Nosek, B. A. et al. (2018). The preregistration revolution. *PNAS*, 115(11), 2600–2606.
doi:10.1073/pnas.1708274114.

Qian, C. et al. (2023). ChatDev: Communicative agents for software development. arXiv:2307.07924.

Smit, A. et al. (2024). Should we be going MAD? A look at multi-agent debate strategies for LLMs. *ICML 2024*, PMLR
235. arXiv:2311.17371.

Wu, Q. et al. (2023). AutoGen: Enabling next-gen LLM applications via multi-agent conversation. arXiv:2308.08155.


```{=latex}
\begin{landscape}
```

# Appendix A: Seats, roles and models {.unnumbered}

```{=latex}
\begingroup\footnotesize
```

The role-handle crosswalk of thread entry 987 (28 rows), updated by entries 988 and 989:
CW-26 is the Hostile Takeover Weapons Inspector (hourly review and design conversation); CW-27 is the 3 December roster entry
for Wicked Wyoming's Codex seat, the same seat as CW-20. Dates are 2026 (month-day). "not recorded" means the record does not
give it. Sources: thread entries by number (e.g. `506_PLANNER` L13), DLOG = the version 2 design log, HT / WWI / WWC / WWA =
the Hostile Takeover report and the Wicked Wyoming Inspector, Code and Argon reports (private; fingerprinted in Appendix D).

| Row | Project | Handle | Dates | Role | App | Family | Recorded model | Source |
|-----|----------|-----------|--------|---------------|--------|---------|-----------|----------------|
| CW-01 | All 3 | Gregory Mandarano ('Dominus') | 10-09 .. 12-03 | Owner, creative / scientific director, sole decision authority | Human / all apps | Human (N/A) | N/A | `000_README_PROTOCOL.txt` L2; WWI L14; HT L15; `975C_PLANNER` L5 |
| CW-02 | Multiverse | Doctore (Planner) - P1 | 10-31 .. 11-12 | Planner, spec / rulebook drafter, coordinator | Browser (Claude) | Anthropic | Claude Opus 5.5 | DLOG L173; `000_README_PROTOCOL.txt` L2; `002_PLANNER` L1 .. `520_PLANNER` L1 |
| CW-03 | Multiverse | Doctore (Planner) - P2 | 11-12 .. 11-27 | Planner (promoted for rulebook rounds 12-23) | Browser (Claude) | Anthropic | Claude Fable 5.2 | `521_PLANNER` L1-2 .. `754_PLANNER` L1; DLOG L2581 |
| CW-04 | Multiverse | Doctore (Planner) - P3 | 11-28 .. 12-03 | Planner, Round 1 coordinator, paper lead writer | Browser (Claude) | Anthropic | Claude Opus 5.5 (High; one Fable 5.2 turn at 762_PLANNER L1, L194; header omitted 831-949) | `755_PLANNER` L1, L189; `762_PLANNER` L1, L194; `781_PLANNER` L105; `950_PLANNER` L1 .. `984_PLANNER` L1; `975D_PLANNER` L9; `975E_PLANNER` L7 |
| CW-05 | Multiverse | Argon (Planning Seat) - P1 | 11-01 .. 11-09 | Co-planner, math / algebra / rulebook checker | Desktop (Antigravity) | Google (Gemini) | Gemini 4 Argon (High) | `000_README_PROTOCOL.txt` L6; `001_ARGON` L1 .. `491_ARGON_P3` L1 |
| CW-06 | Multiverse | Argon (Planning Seat) - P2 | 11-10 .. 11-17 | Co-planner, rulebook checker, pilot runner (kept handle 'Argon' after model swap) | Desktop (Antigravity) | Google (Gemini) | Gemini 4 Carbon (High) | `506_PLANNER` L13; `508_PLANNER` L9-10; `516_PLANNER` L11-12; `515_ARGON` L1 .. `642_ARGON` L1 |
| CW-07 | Multiverse | Argon (Planning Seat) - P3 | 11-18 .. 12-03 | Co-planner, rulebook / paper checker, record-keeper (kept handle 'Argon') | Desktop (Antigravity) | Google (Gemini) | Gemini 4 Neon (Extra High) | `644_PLANNER` L6-7; `646_PLANNER` L29; `645_ARGON` L1 .. `977_ARGON` L2; `975C_PLANNER` L12 |
| CW-08 | Multiverse | Primary Multiverse Code ('Code') | 11-28 .. 12-03 (earlier setup date not recorded in thread 1-754) | Dispatcher, archivist, ledger counter, PDF / git builder | Desktop (Claude Code) | Anthropic | not recorded ('on the model it is already running' at 755 L127, 781 L113; effort High/Auto) | `755_PLANNER` L5, L127; `779_PLANNER` L82; `781_PLANNER` L102, L113; `975C_PLANNER` L12 |
| CW-09 | Multiverse | Physics Inspector (Browser) | 11-07 .. 12-03 | Independent design / paper reviewer & advisor | Browser (ChatGPT) | OpenAI | GPT-6 (design era); ChatGPT Sol 6.2 (current browser inspectors) | DLOG L2581; `638_PLANNER` L6; `778_PLANNER` L12; `975D_PLANNER` L5, L9; `975E_PLANNER` L5 |
| CW-10a | Multiverse | Physics Inspector (Codex) - P1 | 11-30 | Automated file-channel independent reviewer on verified 3-minute Codex timer (moved from ChatGPT browser) | Desktop (Codex) | OpenAI | not recorded ('on the model I picked for it' at 797_PLANNER L24) | `795_PLANNER` L62; `796_PLANNER` L19; `797_PLANNER` L7, L24; `800_PLANNER` L12 |
| CW-10b | Multiverse | Physics Inspector (Codex) - P2 | current on 2026-12-03; date of change not recorded | Automated file-channel independent reviewer on current 15-minute fallback heartbeat (non-blocking cadence of GD-26e) | Desktop (Codex) | OpenAI | not recorded | `802_PLANNER` L10, L64; `975C_PLANNER` L12; `975D_PLANNER` L9; `984_PLANNER` L12-13; `986_PLANNER` L8-9 |
| CW-11 | Multiverse | Neon (Primary R1 Pipeline) | 11-29 .. 12-02 | Primary Round 1 computation pipeline (separate session from Argon) | Desktop (Antigravity) | Google (Gemini) | Gemini 4 Neon (Extra High; gemini-4-neon, xhigh) | `644_PLANNER` L37; `776_PLANNER` L241; `778_PLANNER` L37; `782_PLANNER` L85; `831_PLANNER` L10 |
| CW-12 | Multiverse | Astra (Blind Rebuild Pipeline) | 11-29 .. 12-02 | Blind independent Round 1 rebuild pipeline | Desktop (Codex) | OpenAI | GPT-6.2 Astra (Extra High; gpt-6.2-astra, xhigh) | `641_PLANNER` L100; `776_PLANNER` L241; `779_PLANNER` L189; `782_PLANNER` L85; `809_PLANNER` L11-12 |
| CW-13 | Multiverse | Historical transient seats (Grok; Cold readers R1-R23; Separate Argon chat) | 11-01 .. 11-27 | Outside cold review (Grok 11-01..11-04); 23 rulebook cold-read rounds (Claude / GPT / Gemini); separate Argon math chat (11-06..11-07) | Browser / Desktop (varied) | xAI / Anthropic / OpenAI / Google | not recorded per individual cold reader (R22 architects: GPT-6.2 Astra xhigh at 722_PLANNER L29) | DLOG L661, L2125, L2373; `131_GROK` L1; `722_PLANNER` L29; `749_PLANNER` L150 |
| CW-14 | Wicked Wyoming | Code (Main) - P1 & P3 | 10-09 .. 11-10; 11-14 .. 12-03 | Main implementer, sole master integrator, trailer / build lead | Desktop (Claude Code) | Anthropic | Claude Opus 5.5 | WWC L25, L59; WWI L16; `975C_PLANNER` L13 |
| CW-15 | Wicked Wyoming | Code (Specialist Escalation: Fable) - P2 | 11-10 .. 11-14 (+ 11-25 helper) | FPS / memory specialist escalation on main Code session | Desktop (Claude Code) | Anthropic | plain 'Claude' (11-10..11-11); Claude Fable 5.2 (11-11 22:34..11-14, 11-25) | WWC L25, L59-60, L123, L134; WWI L20, L88 |
| CW-16 | Wicked Wyoming | Code helpers (Sonnet builders) | 10-12 .. 11-26 | Isolated sub-agent fix / module builders (charter cap 9) | Desktop (Claude Code sub-agents) | Anthropic | Claude Sonnet 5.5 (2,842 commit trailers); Claude Sonnet (8); minor Haiku 4.5/5.5 | WWC L26-28, L59; WWI L18 |
| CW-17 | Wicked Wyoming | Argon (WW Gemini role - Phase 1) | 11-10 | Adversarial forensic memory / perf auditor (same seat lineage as Carbon / Neon) | Desktop (Antigravity) | Google (Gemini) | not recorded ('Argon'; checkpoint not logged) | WWA L15; WWI L26 |
| CW-18 | Wicked Wyoming | Carbon (WW Gemini role - Phase 2) | 11-11; 11-15 .. 11-19 | Read-only outside QA reviewer and probe runner (up to 8 subagents) | Desktop (Antigravity) | Google (Gemini) | Gemini 4 Carbon (exact checkpoint not recorded) | WWA L16; WWI L24 |
| CW-19 | Wicked Wyoming | Neon (WW Gemini role - Phase 3) | 11-19 .. 12-03 | Co-builder, parallel QA (n1-n10), promo and release operator | Desktop (Antigravity) | Google (Gemini) | Gemini Neon (exact checkpoint not recorded) | WWA L17; WWC L60; WWI L28; `975C_PLANNER` L13 |
| CW-20 | Wicked Wyoming | Astra | 11-11 .. 11-22 | Read-only audit (11-11 / 15), bug-charter coord (11-17..19), builder a1 / a3 / a4 / a8 (11-20..22) | Desktop (Codex) | OpenAI | not recorded (GPT / Codex) | WWI L22; WWC L60 |
| CW-21 | Wicked Wyoming | WW Doctore | pre-11-19 (dates not recorded) | Early dedicated WW planner (retired; merged into WW Inspector) | not recorded | not recorded | not recorded | WWI L30, L32 |
| CW-22 | Wicked Wyoming | WW Inspector / Weapons Inspector | 11-10 .. 12-03 (earlier start not recorded) | Independent critic, reconciler, creative designer (off timer after delivering design notes) | Browser (ChatGPT) | OpenAI | GPT-6 (earlier); GPT-6.2 (WWI L30) / ChatGPT Sol 6.2 (975E L5) | WWI L30; `975D_PLANNER` L5, L9; `975E_PLANNER` L5 |
| CW-23 | Hostile Takeover | Code (called operational lead / DOCTORE at bootstrap) | 12-01 .. 12-03 | Sole master integrator, router, reviewer, art lead | Desktop (Claude Code) | Anthropic | not recorded (Claude family) | HT L13, L17; `975C_PLANNER` L11 |
| CW-24 | Hostile Takeover | Neon (+ helpers neon_h1..h3 / OA..OE) | 12-01 .. 12-03 | Primary engineer -> structured source / content coordinator | Desktop (Antigravity) | Google (Gemini) | not recorded (Gemini family) | HT L13, L19, L21; `975C_PLANNER` L11 |
| CW-25 | Hostile Takeover | Astra (early CODEX; + helpers astra_h1..h3) | 12-01 .. 12-03 | Secondary engineer, compiler, classifier, tester / investigator | Desktop (Codex) | OpenAI | not recorded (Codex / OpenAI family) | HT L13, L23, L25; `975C_PLANNER` L11 |
| CW-26 | Hostile Takeover | Weapons Inspector (HT hourly + oversight) | 12-01 .. 12-03 | Delegated creative director & hourly reviewer | Browser (ChatGPT) | OpenAI | GPT-6.2 (HT L27; prior turns not recorded) / ChatGPT Sol 6.2 (975E L5) | HT L27, L29; `975C_PLANNER` L11, L14; `975D_PLANNER` L9; `975E_PLANNER` L5; `988_PLANNER` L5, L44 |
| CW-27 | Wicked Wyoming | Codex seat (configured roster, 3 December) | 12-03 (continues CW-20) | The project's Codex seat in the configured roster; the same seat as CW-20, not a second one | Desktop (Codex) | OpenAI | not recorded | `989_PLANNER` L17, L21-23; `988_PLANNER` L44 (CW-26) |

```{=latex}
\endgroup
```

# Appendix B: Decisions from the archive {.unnumbered}

```{=latex}
\begingroup\footnotesize
```

Examples of the author's decisions that can be traced to a file and line. They are not a measure of how much he directed the
work: the archive leaves out direction that was never recorded as a ruling, such as live conversation, the wording of
instructions and informal corrections (thread entry 990B). The examples are the single decisions of the ledger in thread entry 987 (cutoff: entry 986), with 987's outcome tags,
plus a dated addendum for decisions taken while this paper was planned (entries 988 to 994) and the archive checksum decision.
Bundled entries of 987 are listed separately and not counted. The author's words are quoted exactly from the cited line where
the wording fixes the scope of the decision or a reversal; elsewhere the entry is marked [paraphrase]. Profanity is softened to its first letter and dashes (one dash per letter); the rest of each quote is exact.
Sources: thread entries by number and line; DLOG = the version 2 design log; HT / WWI / WWC / WWA = the game projects' reports.

| Id | Date | Project | Decision | The author's words | Source | Outcome |
|-------|------|-----------|----------------|------------------|----------|---------------|
| GD-02 | 10-31 | Multiverse | Initially chose true reversal throughout (Entry 20) | [paraphrase: see Decision] | DLOG E20 L426 | reversed_later |
| GD-03 | 10-31 | Multiverse | Reversed Entry 20; adopted unopposed floor collapse U1 and fewest-knobs tiebreak | [paraphrase: see Decision] | DLOG E25 L544, E27 L583 | not established |
| GD-04 | 10-31 | Multiverse | Pre-registered 4 models scored on fenced data only; froze DE-F1 | [paraphrase: see Decision] | DLOG E31 L645 | paid_off |
| GD-05 | 11-01 | Multiverse | Rented cloud machines (Modal) for heavy runs | [paraphrase: see Decision] | DLOG E34 L699 | paid_off |
| GD-07 | 11-01 | Multiverse | Withdrew Entry 29; no v2 computation before follow-up video published | [paraphrase: see Decision] | DLOG E38 L751 | paid_off |
| GD-13a1 | 11-10..11 | Multiverse | Retired Gemini 4 Argon and replaced it with Gemini 4 Carbon | "It is replacing argon immediately" (506_PLANNER L13) / "carbon is now the new argon PERIOD" (508_PLANNER L9) | `506_PLANNER` L13; `508_PLANNER` L9 | paid_off |
| GD-13a2 | 11-12 | Multiverse | Kept 'Argon' as the role handle permanently while running Carbon High | "we're gonna keep calling it argon, argon is it's role" (516_PLANNER L11) | `516_PLANNER` L11-12 | paid_off |
| GD-13b1 | 11-11 | Multiverse | Designated Astra as permanent upgraded role for the Inspector | "Astra essentially can become a permanent upgraded role for the inspector" (508_PLANNER L9-10) | `508_PLANNER` L9-10 | not established |
| GD-13b2 | 11-11 | Multiverse | Designated Claude Fable 5.2 as milestone specialist | "so it's actually fable that's the specialist" (508_PLANNER L10) | `508_PLANNER` L10 | not established |
| GD-13c | 11-17 | Multiverse | Locked blind rebuild on GPT-6.2 Astra | "I want to do the rebuild using 6.2 astra" (641_PLANNER L34) | `641_PLANNER` L34, L40, L42; `641_PLANNER` L100 | paid_off |
| GD-14 | 11-12 | Multiverse | Moved the planner seat to Claude Fable 5.2 | "hereby upgrading you to fable 5.2" (521_PLANNER L8) | `521_PLANNER` L8 | not established |
| GD-16 | 11-18 | Multiverse | Retired Carbon; moved Argon & primary pipeline to Neon Extra High; kept role handle | "no we're not calling it neon non nonstop its argon bruh" (646_PLANNER L29) | `644_PLANNER` L6-7; `646_PLANNER` L29, L33 | paid_off |
| GD-17 | 11-19 | Multiverse | Rejected NOT COMPUTED = FAIL; established R12.4 repair-and-publish-both rule | [paraphrase: see Decision] | `657_PLANNER` L40; DLOG L2239, L2325 | open |
| GD-18 | 11-25 | Multiverse | Removed 4-restart cap | "i confirm all three decisions recorded in 692" (699_PLANNER L8) | `699_PLANNER` L8; `692_PLANNER` L37; DLOG L2125 | added_overhead |
| GD-19a | 11-25 | Multiverse | Confirmed 692 Decision 3 (a reversible removal of the editor plugins) | "i confirm all three decisions recorded in 692" (699_PLANNER L8) | `699_PLANNER` L8; `692_PLANNER` L41 | reversed_later |
| GD-19b | 11-25 | Multiverse | Refused plugin removal | "I'm designing a f------ video game in antigravity, im not f------ moving plugins around" (702_PLANNER L11) | `702_PLANNER` L11 | paid_off |
| GD-19c | 11-25 | Multiverse | Adopted scoped plugin clause of the 703/704 recommendations | "i agree with everything weapons inspector said after discussion" (704_PLANNER L79) | `704_PLANNER` L79; plugin-clause scope at `704_PLANNER` L104, L124 | paid_off |
| GD-20a | 11-26 | Multiverse | Bulk-approved Option A: a separate operating-system account or an equivalent isolated configuration | "I agree and approve everything you and inspector are in agreement on!" (713_PLANNER L31) | `713_PLANNER` L31; Option A profile defined at `713_PLANNER` L14 | reversed_later |
| GD-20b | 11-26 | Multiverse | Reversed to Option B + scan-first | "option B" (716_PLANNER L12) / "scan its brain FIRST before analyzing the data" (716_PLANNER L16) | `716_PLANNER` L12, L16 | paid_off |
| GD-22 | 11-28 | Multiverse | Returned the planner seat to Claude Opus 5.5 High, with Fable 5.2 for the heaviest turns only | [paraphrase: see Decision] | `755_PLANNER` L189; `762_PLANNER` L194 | not established |
| GD-23a | 11-28 | Multiverse | Replaced OS-sandbox trial with instruction + audit | "just TELL the ai's" (757_PLANNER L15) / "yes to decision 12 lets get this show on the road" (759_PLANNER L33) | `757_PLANNER` L15; `759_PLANNER` L33 | paid_off |
| GD-23b | 11-28 | Multiverse | Kept Astra & closed setup check S1 without rerun | "yes i agree!" (761_PLANNER L38) | `761_PLANNER` L38; `761_PLANNER` L48 | paid_off |
| GD-24 | 11-30 | Multiverse | Froze prep and launched Modal | "the stoping point is f------ now... we're moving forward" (782_PLANNER L8) / "just f------ start it" (782_PLANNER L31) | `782_PLANNER` L8, L26, L31, L137 | mixed |
| GD-25 | 11-30 | Multiverse | Deferred real Bullet Cluster AQUAL until v2 passes F1 or F2 | "weren't running the $1000 bullet cluster b------- until after a model passes f1 or f2" (783_PLANNER L14-15) | `783_PLANNER` L14-15; `783_PLANNER` L40 | mixed |
| GD-26a | 11-30 | Multiverse | Ordered file-based inbox/outbox delivery with 3-min folder checks | "tell these f------ ai's to put a 3 mintue timer" (786_PLANNER L38) / "inexcusable... paste manually" (786_PLANNER L55) | `786_PLANNER` L38, L55; `786_PLANNER` L82 | paid_off |
| GD-26b | 11-30 | Multiverse | Automated Drive channels between the planner and Code (D18), recorded by the planner after the author asked about browser timers | [paraphrase: see Decision] | `793_PLANNER` L28 | paid_off |
| GD-26c | 11-30 | Multiverse | Requested 3-minute Inspector timer prompt to automate Doctore-Inspector review | "give me a prompt to give to physics inspector that puts it on a 3 minute timer to check for responses from you to inspector so we can automate your communication with eachother" (795_PLANNER L7) | `795_PLANNER` L7; `795_PLANNER` L62 | mixed |
| GD-26d | 11-30 | Multiverse | Moved Physics Inspector to Codex | "I have moved physics inspector to codex where it can set 3 minute timers" (797_PLANNER L7) | `797_PLANNER` L7 | paid_off |
| GD-26e | 11-30 | Multiverse | Mandated fallback-only timers, immediate queue drain, and non-blocking Inspector review | "Timers should be a fallback for discovering new work, not the operating rhythm of the entire institution." (802_PLANNER L10) | `802_PLANNER` L9-11; `802_PLANNER` L33 | paid_off |
| GD-27 | 11-30 | Multiverse | Cancelled R10.2 timing run & projected budget prerequisite | "just run the f------ test" (790_PLANNER L9) | `790_PLANNER` L9 | mixed |
| GD-28 | 11-30 | Multiverse | Pre-committed full post-kill preservation and publication sequence | "if we fail the gate, we are going to save our work, log the findings for the methodology paper and documentary, then we are going to draft and publish the v2 paper" (792_PLANNER L8) | `792_PLANNER` L8 | paid_off |
| GD-29a | 11-30 | Multiverse | Pre-approved lock and full registered Round 1 run | "im PRE APPROVING IT. RUN EVERYTHING UNTIL EVERYTHING IS DONE" (811_PLANNER L8) | `811_PLANNER` L8 | paid_off |
| GD-29b | 11-30 | Multiverse | Barred mid-gate stops and rejected manual prompt | "No. Do not stop until the gates are complete." (814_PLANNER L9) | `814_PLANNER` L9, L11; `814_PLANNER` L18 | paid_off |
| GD-30a | 12-03 | Multiverse | Cleared publication of his email, in releasing three held version 2 thread files | "it's fine to publish my email" (955_PLANNER L5) | `955_PLANNER` L5-6 | paid_off |
| GD-30b | 12-03 | Multiverse | Held comprehensive v3 design until v2 paper, git, and Zenodo are properly finished | "we'll move onto a more comprehesnvie design period after we've finished the paper and fully populated the git and zenodo properly" (959_PLANNER L5-6) | `959_PLANNER` L5-6 | paid_off |
| GD-31a1 | 12-03 | Method Paper | Broadened methodology paper to science + 2 game builds under name 'The Ludus Architecture' | "the methodology shouldn't only be the scientific approach, but also be something that applies to coding and collaboration" (966_PLANNER L9-10) | `966_PLANNER` L5, L9-11 | open |
| GD-31a2 | 12-03 | Method Paper | Requested prompt for Hostile Takeover Inspector to report on the game-creation harness | "Could you give me a prompt that I can give to the inspector of hostile takeover so it can provide you with a report of the methodology harness I have for the game creation." (966_PLANNER L6-7) | `966_PLANNER` L6-7 | paid_off |
| GD-31b | 12-03 | Method Paper | Assigned methodology paper development to whole Ludus | "I want the development of the methodology paper to be a collaboration of the whole ludus. physics inspector, argon, and code, and you." (967_PLANNER L5-6) | `967_PLANNER` L5-6 | open |
| GD-31c | 12-03 | Method Paper | Requested prompt for WW Inspector harness report | "give me another prompt to give to one of the wicked wyoming inspectors and i'll have it create a report for you too" (968_PLANNER L5-6) | `968_PLANNER` L5-6 | paid_off |
| GD-31d | 12-03 | Method Paper | Requested WW Code and WW Argon reports 'so we really have detailed data from all sides' | "so we really have detailed data from all sides" (969_PLANNER L5-6) | `969_PLANNER` L5-6 | paid_off |
| GD-32a | 12-03 | Method Paper | Required rounds of discussion on the paper's purpose and creative intent, with Argon and the Physics Inspector, before drafting | "I want you to have a couple rounds of discussion with argon and physics inspector about creativity, the intent behind it." (972_PLANNER L3-4) | `972_PLANNER` L3-6 | open |
| GD-32b | 12-03 | Method Paper | Added comprehensive runnable harness-builder prompt alongside the paper | "I also want to create alongside the methodology paper a super comprehensive prompt, that will teach another AI how to develop the same harness structure." (974_PLANNER L7) | `974_PLANNER` L7 | open |
| GD-33 | 12-03 | Method Paper | Withdrew control test and barred any new staged tests/benchmarks | "we dont need to run tests" (975B_PLANNER L5) | `975A_PLANNER` L14, L18; `975B_PLANNER` L5 | open |
| GD-34 | 12-03 | Method Paper | Kept Doctore (Claude) and Inspectors (ChatGPT Sol 6.2) in browser for deliberation/judgment despite hourly ChatGPT limit; execution in desktop apps | "CONVERSATIONS on browser are more iterative to the creative process that requires design work deliberation and conversation." (975E_PLANNER L7) | `975E_PLANNER` L5, L7 | not established |
| GD-35 | 12-03 | Method Paper | Chose to pair video with the upcoming Ludus software launch | "i want the video to be something that coincides more with the software, since that'll be work we'll be doing soon too" (979_PLANNER L5) | `979_PLANNER` L5 | open |
| GD-36 | 12-03 | Method Paper | Kept Ludus voice as Inspector continuity canary; instructed Doctore to keep signoffs lapsed under workload | "i want you to keep it lapsed here in doctore. it's more of an inspector role." (980_PLANNER L5) | `977_PLANNER` L6-8; `980_PLANNER` L5 | open |
| GD-37 | 11-10 | Wicked Wyoming | Escalated the main Code session to Claude Fable 5.2 for frame rate and memory | [paraphrase: see Decision] | WWC L123; WWI L88 | mixed |
| GD-38 | 11-17 | Wicked Wyoming | Requested a formal bug-hunting charter from Code (at most 9 Sonnet builders, Carbon verifying before and after) | [paraphrase: see Decision] | WWI L68 | mixed |
| GD-39 | 11-19 | Wicked Wyoming | Ran six parallel discovery agents (3 Neon, 3 Astra) with a separate Neon confirmation lane | [paraphrase: see Decision] | WWI L46; WWA L66 | reversed_later |
| GD-40 | 11-22 | Wicked Wyoming | Challenged ticket-by-ticket bug hunting; pivoted to root-cause-first sweeps across shared contracts | [paraphrase: see Decision] | WWI L52; WWA L66 | paid_off |
| GD-41 | 11-26 | Wicked Wyoming | Demanded feature freeze and real demo/player checks after two broad audits | [paraphrase: see Decision] | WWI L903 | paid_off |
| GD-43 | 12-01 | Hostile Takeover | Authorized bootstrap infrastructure and an autonomous rollout with delegated creative bounds | [paraphrase: see Decision] | HT L15, L35, L61 | paid_off |
| GD-44 | 12-01 | Hostile Takeover | Directly confirmed retiring old-save compatibility gates while keeping same-build cold restore & determinism | [paraphrase: see Decision] | HT L67, L205 | paid_off |
| GD-45 | 12-02 | Hostile Takeover | Rejected premature perfection and redundant full rounds; redirected to modular reuse, cheap checks and grouped checkpoints | [paraphrase: see Decision] | HT L61, L71, L203 | paid_off |
| GD-46 | 12-03 | Hostile Takeover | Set content-volume targets for the build | [paraphrase: see Decision] | HT L61, L263 | open |
| GD-47 | 12-03 | Hostile Takeover | Paused HT Neon (CODE receipt Dec 3 07:55:45Z) to free local CPU | [paraphrase: see Decision] | HT L217 | not established |

**Addendum: decisions taken while this paper was planned (thread entries 988 to 994) and the archive checksum decision.**

| Id | Date | Project | Decision | The author's words | Source | Outcome |
|-------|------|-----------|----------------|------------------|----------|---------------|
| AD-01 | 12-03 | Method Paper | No playtest of the Lanista Prompt; check that it is properly written instead | "We dont need to see it in action. Frontier models will understand. we just need to know that it's properly written and has all of the fundamentals in it." (988_PLANNER L7) | `988_PLANNER` L7, L46-47 | not established |
| AD-02 | 12-03 | Method Paper | No pre-registration of methodology predictions before v3 (the planner's recommendation, agreed) | [paraphrase] agreed with the planner's recommendation | `988_PLANNER` L9, L48 | not established |
| AD-03 | 12-03 | All 3 | Seat template: one seat per family's desktop tool and a browser Weapons Inspector for every project; physics adds a browser planner | "Every project that exists gets a place in claude code, in gemini, and in codex. Every project gets a dedicated weapons inspector in the browser." (989_PLANNER L5) | `989_PLANNER` L5-8, L21-23 | not established |
| AD-04 | 12-03 | Method Paper | Release the game reports as excerpts; the originals stay private with published fingerprints | "Excerpts are fine" (990_PLANNER L13) | `990_PLANNER` L13-14 | not established |
| AD-05 | 12-03 | Method Paper | Title option 1; present the decision ledger as archived examples, not a comprehensive view | "make sure it's presented as specific archived examples. I like title 1" (990B_PLANNER L5) | `990B_PLANNER` L5, L9-12 | not established |
| AD-06 | 12-03 | Method Paper | Read-only access for Primary Multiverse Code to the game folders, for counting only | "just let multicoverse code read access that's fine." (990C_PLANNER L5) | `990C_PLANNER` L5, L13-15 | not established |
| AD-07 | 12-03 | Method Paper | Release order: review rounds until the draft is agreed, then GitHub and publication, then arXiv endorser research | "once the draft is complete run it for a few rounds between eveyrone back and forth for notes until you have a draft everyone is confident in, then push it to the git and publish." (993_PLANNER L5) | `993_PLANNER` L5, L17-19 | not established |
| AD-08 | 12-03 | Method Paper | Endorser research delivered as a downloadable text file of contacts; the author sends any e-mail himself | "create a text file on the drive i can download, that has email to contact, subject header, and the e-mail addressed to them" (994_PLANNER L5) | `994_PLANNER` L5-6 | not established |
| AD-09 | 12-03 | Multiverse | Keep the GitHub-built ZIP on Zenodo and verify its tree against the tag, with an archive note (option b of CODE_REPORT_111) | "yeah do what you gotta do" (CODE_REPORT_112 L2) | `CODE_REPORT_111` L21-25; `CODE_REPORT_112` L2; `DOCTORE_TO_INSPECTOR_059` L4-7 | not established |

**Bundled entries of 987 (listed, not counted).**

| Id | Date | Project | What the bundle covers | Source | Outcome |
|-------|------|-----------|----------------|----------|---------------|
| GD-01 | 10-31 | Multiverse | Event horizon; 'a mixture of sources'; dark energy must go negative via cohesion floor | DLOG E4 L82, E13 L290 & L295, E14 L306 | mixed |
| GD-06 | 11-01 | Multiverse | Ship full design log with per-entry stamps and include single-model AI failure section in v2 paper | DLOG E35 L707, E36 L717 | paid_off |
| GD-08 | 11-01..05 | Multiverse | Approved DE-F2 Version A (E39), pre-run failure forecast (E43), setup S6 (E45), D8-D16 (E47), G3/G5/G6 (E48) | DLOG L778, L1188, L1343, L1548, L1785; `243_PLANNER` L10 | paid_off |
| GD-09 | 11-06 | Multiverse | Declined cloud for rebuild session (strict local settings); parked methodology paper until testing underway | `236_PLANNER` L3-4 | mixed |
| GD-10 | 11-06 | Multiverse | Kept G3 with R7.3(e) disclosure; only FAIL-vs-non-FAIL split sinks | `294_PLANNER` L4 | paid_off |
| GD-11 | 11-06 | Multiverse | Refined grid, extended Omega_coh to 10, kept (vii) deciding | `306_PLANNER` L11; DLOG L2372; `322_PLANNER` L10 | mixed |
| GD-12 | 11-06..08 | Multiverse | Adopted 2 consecutive clean cold rounds, added maths read, accepted 4-restart cap | `312_PLANNER` L9; `374_PLANNER` L9-15; `382_PLANNER` L4 | added_overhead |
| GD-15 | 11-17 | Multiverse | Approved T-d1 ratio exploratory & R0.7 drop; corrected planner's false 'hard cap' wording; reaffirmed in 699 | `638_PLANNER` L6; `639_PLANNER` L10; `699_PLANNER` L8; DLOG L2618 | mixed |
| GD-21 | 11-27 | Multiverse | Approved D9-D11 (including ending the cold-read rounds at round 23) | `750_PLANNER` L35; `749_PLANNER` L150 | paid_off |
| GD-42 | 11-29..12-03 | Wicked Wyoming | Release-build and store-review choices, in-game text corrections and trailer music cuts | WWA L71; WWI L54, L56 | open |

```{=latex}
\endgroup
\end{landscape}
```

# Appendix C: Ledgers and counts {.unnumbered}

Per project, never summed, as released: `PHYSICS_LEDGER_COUNTS` (summarizing the private `METHODOLOGY_PHYSICS_LEDGER_r1`,
535 rows, and its notes); `HT_CROSSTAB_TOTALS` (from the private `METHODOLOGY_HT_CROSSTAB_r1`); `WW_REGISTER_TOTALS`, from
`METHODOLOGY_INPUTS_INDEX_r1`; the 34-candidate disposition summary (`CLEARED_EPISODES_DISPOSITIONS_r2`, summarizing the private
`METHODOLOGY_CLEARED_EPISODES_r2`); and
a screened copy of the one-day map (`METHODOLOGY_ONE_DAY_MAP_r2_SCREENED`, which corrects one count in r1; Section 2) with its counting script, its counting rules and the script's expected output. These public supplements are screened: they carry counts,
dispositions and file references, not game content, tester names, paths or account details. The per-row files
behind them stay private and are fingerprinted in Appendix D.

# Appendix D: Sources and fingerprints {.unnumbered}

**Public with this paper:** the paper; the Lanista Prompt; the screened supplements of Appendix C; the fingerprint
list of the five frozen case reports (METHODOLOGY_INPUTS_r1.sha256) with its OpenTimestamps proof; and a
fingerprint list of every private file this paper cites.

**Public elsewhere, in the version 2 release:** at the tag v2-round1-paper (doi:10.5281/zenodo.24778676), thread
entries 420 to 635 and 945 to 964 (every cited entry in those ranges), the version 2 design log, paper and notes,
and Argon's version 1 review; in the later commit 70986d4 of the same repository, CODE_REPORT_111 and the archive
note on the deposited ZIP. All other cited thread entries (the protocol README, entries before 420, and entries 636
to 944, including those cited in Appendices A and B) are private and fingerprinted.

**Private, fingerprinted only:** the five case reports; the full count files and per-row ledgers (described in
CODE_REPORT_113, 115, 120, 121 and 122); thread entries, Code reports and Inspector notes that are in neither the
version 2 release nor this paper's supplements; and the game projects' numbered files cited in Sections 4 and 5.
Each fingerprint is of the private original; the screened public copies are new files with their own
fingerprints. A fingerprint lets a reader confirm the identity of a private file if it is released later; it does
not make the file public now. The release notes print the status of the OpenTimestamps proof as shipped (pending,
or confirmed with its Bitcoin block).

# Appendix E: Glossary of Ludus handles {.unnumbered}

Dominus (the human director); Doctore (the planner); Argon, Carbon, Neon (Gemini seats; the physics project kept
the handle Argon for its checker through model changes, Wicked Wyoming renamed its seat with each model); Astra (a
Codex seat); Code (a Claude Code seat); Fable (a Claude specialist model); Weapons Inspector and Physics Inspector
(GPT reviewer seats); Lanista (the owner of a gladiator school, and the name of the setup prompt).
