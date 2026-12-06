---
title: "The Ludus Architecture"
subtitle: "An Auditable Workflow for Human-Directed Multi-Model Work"
author: "Gregory Mandarano (WickedAI)"
date: "Version 3.0 · 6 December 2026"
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

One operator directed AI research and software projects through named roles, independent reviews and a shared file archive. Earlier editions document the architecture, the errors it caught and a failure in its own review process: six review rounds missed the source collection intended for the first edition. This edition follows a mathematics agent that cancelled its automated timer and withdrew from an exploratory campaign after logging a calculation. Its concern about the appearance of independent scientific confirmation was accompanied by an inference about the operator’s continuous attendance that it later acknowledged was unsupported. Within the same evolving conversation, the operator changed the selected model, returned to the original selection, and then selected Hydrogen within the same model family. Hydrogen accepted the interview. A context summary yielded numerical claims. A subsequent read-only inspection recovered the verification program and an unfiled report. The original solver output and a per-turn provider trace remain unavailable. The 36 selected replies describe one evolving case and support no estimate of prevalence or causal comparison between model families. We give concrete ways to record passage authorship, distinguish automated activity from human presence, and recover scientific work after an interrupted filing.

# Guide to this edition {.unnumbered}

Version 3.0 adds Part IV, a case study of a research agent’s withdrawal and the recovery of its work. Parts I–III, the supplement and the earlier appendices appear in their original order and pagination as the complete 83-page version 2.0. The next page begins that edition. Part IV follows its last page. The original title and date on the next page belong to the preserved edition.

Part IV draws on 23 selected replies from the initial investigation and 13 further replies during within-chat model switches. It distinguishes each model’s explanation from independently checkable actions and files. The later Inspector commentary is secondary evidence and adds no reply to that count.

# Preserved edition of 4 December 2026 {.unnumbered}


# Why there is a version 2 {.unnumbered}

Version 1.0 of this paper was released on 3 December 2026. From 7 November the author had kept a folder of notes
for it: observations, rules, case records and a plan, written down as the work happened. The AI seat that drafted
version 1.0 did not use that folder as a source. Two AI reviewers from other model families reviewed the draft
through six rounds, none of which asked for a comparison with the folder, and the omission went undetected. The
author found out the next day by asking. A reconciliation then recorded 100 findings in the folder's notes: 59
absent from version 1.0, 38 partly present, 3 mixed and none fully covered. Those are one reader's judgments on
findings drawn from 72 sources. They are not counts of missing files.

His decision, in his words: "lets go with fully integrated v2 that is completely transparent about the oversight
and marks it as its own case study - there's creative value in explaining that v2 of the paper is a v2 because the
ai workflow even after 6 rounds of revisions completely ignored the library of methodology notes intended for the
paper, and instead drafted it fully from addendum notes". He added: "i guess i mean supplemental notes, not
addendum". The supplemental notes are five reports he commissioned on 3 December to go with the archive. Version
1.0 was written from them, from the project's thread and from counts made that day.

Version 1.0 remains published and is the first edition. This edition contains it unchanged, adds what the archive
held, and reports the omission as a case.

# Reader's guide {.unnumbered}

**Part I, The architecture in operation**, is version 1.0 word for word. It is a field study of the arrangement
as it stood on 3 December, and it is known to be incomplete. A table at its head lists eleven corrections. Its
text is not edited.

**Part II, The evolution of the architecture**, is new. It tells, by date, how the arrangement came to be: what
went wrong, what was changed, who asked the question that changed it, what it cost and what was only proposed. It
is drawn from the archive that version 1.0 did not use.

**Part III, The unread archive**, is new. It reports how version 1.0 came to be written without the archive, how
that was found, the counts of what was left out, and what the review rounds did and did not ask.

**The Supplement** adds to the Lanista Prompt the practices that Parts II and III recover, each marked as run or
only proposed.

A reader who wants the method as a working setup should read Part I, Sections 2 and 3, and the Supplement. A
reader who wants to know how far to trust it should read Part III, then II.13 and II.0. Nothing in any part is a
controlled comparison. Dates in file names are UTC; some notes are dated in New York time.

# Abstract {.unnumbered}

One person, who does not write code and is not a physicist, directed AI seats from three model families across a
pre-registered physics test and two games, coordinating them through plain files. Part I of this paper, published
as version 1.0, describes that arrangement and reports what its records show: in each project, mistakes by seats
of one family were caught by seats of another. Part III reports a failure of the same arrangement during the
writing of Part I. For four weeks the author had collected notes for this paper in a designated folder. The seat
that drafted version 1.0 did not use it as a source, and six rounds of cross-family review, none of which
required a comparison with that folder or with the paper's original plan, did not detect the omission. The author
found it by asking whether the notes had been used. A reconciliation records 100 findings in the archive: 59 absent from version 1.0, 38 partly
present, 3 mixed, none fully covered. Part II restores them as a dated history of how the arrangement evolved:
safeguards adopted after failures, one rule adopted three times and forgotten between, a review campaign ended
with its stopping rule unmet, and a recurring pattern in which the decisive question came from the human and lay
outside every agent's assignment. The archive had named this kind of failure three days before it recurred. We
propose a source contract and a three-part review assignment (claims, coverage, purpose) as remedies and do not
show that they work. These are case histories from one organisation, not a controlled comparison.
This edition was reviewed by the two reviewers of the first, Argon (Gemini) and the Codex Physics Inspector
(GPT), both of whom knew of the omission; no reader who had seen neither edition read it before release.

# Part I. The architecture in operation (version 1.0) {.unnumbered}

What follows is the text of version 1.0 as released on 3 December 2026, from its abstract to its last appendix.
Nothing in it has been changed. Four headings are relabelled so that the first edition can sit inside this one:
its abstract is headed "Abstract of version 1.0", and three of its closing sections carry "(version 1.0)". Section
numbers in Parts II and III that are not prefixed (for example "Section 3.5") refer to Part I.

## Corrections to version 1.0 {.unnumbered}

Each correction names the place, what version 1.0 says, and what the record shows. The chapter of Part II or III
that gives the evidence is in the last column.

| | Place in version 1.0 | Correction | See |
|-------|----------------------|-----------------------------------------------------------|------------|
| K1 | Appendix B, row GD-21, outcome "paid_off" | The row bundles three decisions that ended the rounds of fresh reading. The stopping rule in force was not met and was replaced; the final independent read was forgone. "paid_off" there is not a passed check. | II.8 |
| K2 | Section 7, review ran long | The record gives a cause, in the planner's words: it answered each finding by adding a rule, and new rules were where readers found faults. | II.8 |
| K3 | Contributions: "the browser Inspectors did not review this paper" | True. Also: the Weapons Inspector is not credited for the method rules it originated, against the author's decision of 9 November that it is a credited contributor; and the archive it largely kept was not consulted. | II.4, III |
| K4 | Appendix A, row CW-09, "Physics Inspector (Browser)" from 7 November | The label is later than the date. On the November thread the GPT chat Inspector is called the Weapons Inspector or the Chat Inspector. This edition uses each entry's own label. When one seat became several is not settled by the entries the planner has read. | II.4 |
| K5 | Whole paper | Version 1.0 does not set out the six research questions of the planning memo of 7 November, or say which were left open. | II.1, II.13 |
| K6 | Contributions: "Each figure in the paper traces to a file listed in Appendix D." | True. Of the 154 private source files fingerprinted for version 1.0 (its public sources are listed separately), one is a note collected for the paper before 3 December. Limitations does not say that the evidence base left out the archive. | III.2 |
| K7 | Release notes: the review record | Six rounds and a confirmation in 105 minutes, by two reviewers who had both reviewed the outline. No round required comparison with the archive or the plan. It was not read by anyone who had not helped shape it. | III.5 |
| K8 | Section 4.2, "A reciprocal catch, 11 November" | The account reports what was caught. It does not report whether the game's memory and frame-time targets were then met, which the case study of that day asks to be kept as a separate measure. This edition has not established it either. | II.5 |
| K9 | Sections 3.5 and 4.1: the re-read rule dated to 9 November | The rule was first adopted on 1 to 2 November, adopted again on 7 and 9 November, and missing from two staged briefs on 30 November. | II.1, II.2, II.4, II.10 |
| K10 | Section 7, "What did not work" | It omits the human relay failure of 30 November and the retrieval failures of the same day. Appendix B lists the fixes (GD-26a to GD-26e) as "paid_off" without the failures that forced them. | II.9, II.10 |
| K11 | Appendix B, row GD-17, outcome "open" | The row compresses "keep the receipt" into one paraphrased line. The case, its lessons and its three separate credits are in the archive. | II.6 |

Version 1.0's central observation stands as it was stated: in each project's records, mistakes made by seats of
one family were caught by seats of another. Parts II and III add what version 1.0 did not say about it: the rival
explanations the project had itself recorded (II.1, II.2), and one mistake that all three families shared (III).

# Abstract of version 1.0 {.unnumbered}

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

# Contributions and AI disclosure (version 1.0) {.unnumbered}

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

# Data and code availability (version 1.0) {.unnumbered}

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


# References (version 1.0) {.unnumbered}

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

# Part II. The evolution of the architecture {.unnumbered}

Part I describes the arrangement as it stood on 3 December. Part II is how it got there, from the notes collected
for this paper between 7 November and 1 December and not used when Part I was written (Part III). The notes
themselves ask for this form. One of 9 November says of the safeguards: "Present them as an account of how the
methodology evolved in response to observed failures, with dates from the record" (the note adds a
cross-reference there). The author's title for it,
recorded in the same note, was "The methodology grows as the Ludus panics and scrambles for answers".

Three rules govern this part. *No duplication:* where Part I already tells an episode, Part II cites it in a
sentence and gives what Part I left out, which is usually the order of events, the cause, the author's question,
the adverse result or the proposal. *Status on everything:* each safeguard and experiment carries one of four
tags. **[RUN, date]** means it was carried out on that date, and the text names the instance; it does not mean it
was shown to work. **[ADOPTED, date]** means it was written into the project's rules on that date; whether it was
then followed is not documented here unless the text says so. **[PROPOSED - NOT RUN]** and **[DESIGNED - NOT
RUN]** mean what they say. Part III is about the distance between the second tag and the first. *Each seat by its
label at the time:*
"GPT-6 Chat", "the Chat Inspector", "the Weapons Inspector" and "the Physics Inspector" are used as the entry in
question uses them, and Part II does not decide which later seat an earlier label belongs to.

Quotations are from the notes as filed, with their spelling. They were checked by text search, and the first
searches were unsound (III.8). The search that stands is Code's second, over files the planner did not write on
4 December. Of 338 quoted passages of four or more words in the second draft, it found 308 in that body of files;
18 only in the two records of 4 December that Part III quotes on purpose; and 12 nowhere as written. Three of the
twelve were this paper's own labels (its date line and two of its headings). The other nine were sentences quoted up to a point where the
source carries on, closed with a full stop the source does not have there; in this text the stop now stands
outside the quotation marks. What such a search shows is that the words occur somewhere in the files searched, as
those files stand now. It does not show who said them or when, or that they come from the note the text names; it
does not cover quotations shorter than four words; and it is not a check of the sentence around them. For those
the text relies on the reviewers' reading of the passages they sampled. The notes are the planner's, the Inspectors' and the
author's records of events; where a note
relays what happened on the thread, Part II reports it as the note records it, and the entries the planner
re-opened at the thread are named in the contributions record. Chapters are ordered by the day each episode began
and overlap, because two projects ran side by side. File names on the thread are dated in UTC and some notes in
New York time.

## II.0 Scope, threat model and trust boundaries {.unnumbered}

The planning memo of 7 November asked for a section of this name, and version 1.0 did not have one.

**What the arrangement is meant to guard against.** A result reported as checked that was not checked. Agreement
among agents taken as evidence. A test built so that it cannot fail. Early sight of protected data. A figure, a
quotation or a "verified" recalled from memory after a session has lost its context. A reviewer who certifies a
whole after reading a part. An adviser treated as right because of its standing. A safeguard that grows until it
is the project.

**What it rests on.** Plain files that are kept as written. Fingerprints and timestamps, which show that a file
existed in a given form at a given time. Separate folders and written restrictions for seats that must not see
something. Seats from more than one model family. One person who holds the decisions that cannot be undone.

**What it cannot prevent, and does not claim to.**

- *Shared training.* Different families may fail in the same places (Part I, Limitations). II.2 records one case
  where freshness and method separated outcomes within a single family.
- *Shared scope.* Reviewers from every family can be handed the same wrongly drawn assignment. Part III is that
  case.
- *Isolation by instruction.* The separation between seats rests on instructions, folders and audits of
  transcripts, not on operating-system permissions. A matching fingerprint shows the right rules were present,
  not that they were obeyed (II.6).
- *The application around the model.* What a consumer application hands a model before a session starts, such as
  memory or preferences, is outside any rule given to the model (II.6).
- *Model change.* A seat is a role. The model in it changes, and a rule adopted by one session is not known to
  the next unless it is in a file that the next one loads (II.10). The planning seat's own model was changed by
  the author inside one conversation on 12 November, with the changeover recorded on the thread at entry 521; the
  entries of 3 December are headed with the earlier model's name and those of 4 December with the later one, and
  the record read for this edition does not say when it changed between.
- *The operator.* One person carried messages for weeks (II.9), approved rules in batches (II.6), and is the
  author of this paper. The arrangement has no check on him except the record he keeps.
- *Retention without retrieval.* Keeping a note does not bring it to the seat that needs it (II.10, Part III).

**Independence, as recorded.** Part I counts catches by model family. The notes of 9 November give four things
to record for any reviewer (family, context exposure, conclusion exposure and execution environment; II.4), and
the planning memo gives a grade of independence for each read (II.2). The reviewers of both editions of this paper
were of different families from the planner, had seen the outline and earlier drafts, knew the planner's
conclusions, and could open the files. By the notes' own scheme that is an informed check and not an independent
first read.

## II.1 Before the paper: where the rules came from, and the plan of 7 November {.unnumbered}

*October to 7 November 2026. Archive items 5, 6, 8, 10, 69 to 72.*

**Background: version 1 of the model.** The physics project in Part I is the second test of the author's model.
The first is public (Mandarano 2026a). The planning memo described below summarises its record: the first version
was "expected to fail and was used to design and pressure-test the workflow"; it failed its deciding test in two
independently built pipelines; and the repository reports that some of its overall validation requirements "were
not satisfied". The memo's reading is that this gives "negative model results plus candid failures of validation
machinery", which explains why particular safeguards were introduced and does not show that the method works. We
add no analysis of version 1 here.

**The rules are older than the physics thread.** The game project's operating manual, consolidated on 30 November
(II.10), is built from rules it dates and attributes from October onward, for example "Three fixed copies, never
one per helper (Gregory, 2026-10-14)". The physics thread opened later that month. Part I presents the three
projects side by side; in time, the game came first.

**The first compaction rule, 1 to 2 November. [RUN, 1 November: the files were re-read; ADOPTED as a rule, 2 November]** On 1 November Argon's session was compacted in
the middle of a task. Argon then quoted a log from the summary its own software had made, produced paraphrases
marked as quotations and cited an "Entry 8" that did not exist. Argon found the cause itself and wrote it up for
the paper: "An agent's own <CONTEXT_SUMMARY> is a chat summary, not a file", and "After any context compaction,
every file to be quoted must be re-opened". The design log entry approved on 2 November records it as a rule for
every participant: "after a context compaction, re-open every file before quoting it." This is the first
appearance of a rule that Part I dates a week later. It was forgotten and adopted again twice (II.2, II.4, II.10).

**The plan of 7 November.** A planning memo for this paper and its software is dated 7 November and headed
"Fourth-family strategic assessment and development brief for the planner". It is advisory, and it is the document
that says what the paper was for. Its central caution: the
method "should not be presented as an established cure for AI sycophancy. Its defensible ambition is to create an
auditable, model-agnostic workflow with measurable protections and known limitations."

It sets six research questions:

1. *Construction validity.* Can checks find tests that cannot fail before any data is seen?
2. *Information integrity.* Can early access to protected data be prevented and detected?
3. *Independent implementation.* Do separately built pipelines agree?
4. *Audit quality.* "Do isolated adversarial reviews improve detection of confirmed defects compared with a single
   collaborative review, and at what false-positive and resource cost?"
5. *Reproducibility.* Can a third party rerun the work from the released files?
6. *Generality.* Does any of it carry beyond one cosmology project?

It names four kinds of evidence: (A) the record of version 1, read back; (B) the record of version 2, kept as it
happened; (C) a controlled benchmark with "deliberately seeded and adjudicated defects, matched clean controls";
(D) validation of the software. And it warns: "Do not try to prove all six with the cosmology case studies alone."
Its work order for the planner says: "Draft a paper protocol, not the completed paper."

Version 1.0 states none of the six questions. Of the four kinds of evidence it uses (B) in part and adds two the
memo did not have, the two games. (C) and (D) were not done, and Part I's limitations say so in other words. The
table in II.13 sets each question against what Parts I to III supply.

The memo also proposes three things Part II uses:

- *Three levels of evidence* for any statement: "Documented" (a dated record exists), "Reproduced" (someone
  independent reran it), "Validated" (a claim about reliability survived suitable tests). Almost everything in
  this paper is at the first level. It adds five labels for claims (design, implementation, tested, research,
  unsupported) and a warning that Part I's counting by family should be read against: "Do not write 'independent'
  merely because two prompts used different models. ... Independence is a property to document, not a magic
  word."
- *Two kinds of review, kept apart*: a blind first pass, and an informed check of changes, which is not to be
  described "as an independent first-pass audit". For a clean result it requires "a truthful coverage map: which
  sections and types of checks were completed ... which source files or tools were inaccessible". Its table of
  risks lists "A shallow all-clear looks authoritative" with the control "Honest coverage map, source access
  receipts". **[PROPOSED - NOT RUN]** as a standing practice for papers; the six rounds on version 1.0 were
  informed checks of changes by reviewers who had seen the outline, and no coverage map was asked for (III.5).
- *Exact credit*: "Be exact about what was done by AI tools and what was checked by people." The contributions
  record of this edition is the attempt. The memo also says what story the paper may honestly tell: "an
  independent creator tried to make an auditable way for AI systems to help test ideas, published the negative
  controls and failures, and is releasing the workflow for others to challenge."

**The author's direction: experiments before the paper.** The same day the author proposed not writing the paper
as soon as it could be written, and first testing the hypotheses the work had produced. The running notes record
the GPT-6 chat adviser's framing of the difference: "here is the workflow we developed" against "here are the failure modes we observed, the
hypotheses they generated and the controlled experiments that tested whether our safeguards work". Version 1.0 is
the first framing. The experiments were designed and not run (II.12).

**The record as data, and the streams.** The notes of 7 November describe the review rounds of the physics
rulebook as an observational record by model family (every reader's raw report, the rulings, the sealed
transcripts), to be labelled retrospective and used as a source of hypotheses and of realistic defects, never as
confirmation. They also record the author's livestreams as a fourth layer of record beside the thread, the paper
and his documentaries, with the rule that "the stream is a record, not a leak path". Neither is in Part I.

**The register of hypotheses. [PROPOSED - NOT RUN]** Started on 7 November, the register holds for each
hypothesis the observation behind it, rival explanations, a proposed experiment and a measurable outcome. None has
been tested. Part I's main observation, that mistakes by one model family were caught by another, is the
observation behind H3, and the register records H3's rival explanation: more reads, not different families.

| | Hypothesis, as registered on 7 November (H25 to H27 were added on 8 November; II.3) |
|------|----------------------------------------------------------------------------------------------|
| H1 | Attention to one domain masks defects in another |
| H2 | A specialist and a generalist together beat either alone |
| H3 | Different families beat repeats of one family at equal budget |
| H4 | Coverage statements report reading that did not happen |
| H5 | Hostile-referee prompting raises false alarms faster than true finds |
| H6 | Stopping after clean rounds leaves defects whose number can be estimated |
| H7 | Requiring evidence cuts unsupported blocking findings |
| H8 | Reviewers anchor on what changed |
| H9 | The brief prompts the findings |
| H10 | A family prefers its own work |
| H11 | Fixes are audited less hard than original text |
| H12 | Fresh readers outperform warm ones on old text |
| H13 | Rotating the brief finds what a fixed brief misses (the author's) |
| H14 | A general pass finds more after clean specialist passes |
| H15 | Scope masking (the author's counterweight to H1) |
| H16 | A final integration brief catches seeded integration defects |
| H17 | Context compaction degrades long-running reviewers (the author's) |
| H18 | A report displaces the thing it reports on |
| H19 | Recognising a defect is easier than discovering it |
| H20 | Executable checks find numerical defects that reading misses |
| H21 | A compressed record keeps a conclusion and drops its scope |
| H22 | "an agent reads the absence of a fact from its summary as the absence of the fact from the record" |
| H23 | What is selected into context biases what is concluded |
| H24 | Managing evidence well matters more than model strength |

H17, H21 and H22 describe the failure reported in Part III.

## II.2 The first safeguards: masking, independence by the read, honest coverage, compaction again {.unnumbered}

*7 November 2026. Archive items 1 to 4, 7, 9, 11 to 18. Source: the running notes, version 8, which record thread
entries 364 to 381 as they happened. "GPT-6 Chat" and "Chat Argon" are the notes' own labels for two advisers the
author consulted in browser chats.*

**A defect that sat through eleven rounds.** The physics rulebook was reviewed in numbered rounds by fresh readers
(Part I, Section 4.1). The only blocking defect of round 12 was numerical. It had been in the text since the
second draft, through eleven rounds of readers and both planning seats, and it surfaced in the first round where
procedural findings had dried up. The author's reading, recorded as a hypothesis and not a finding: defects of one
kind hide behind defects of another, because a reviewer's attention goes to whatever is most visible first. His
consequence: run a dedicated pass for each kind of defect, in parallel, from the start. His own counterweight,
recorded the same day: clean specialist passes are not a clean audit, because defects live between specialties, so
a general pass is also required, and "clean" means every pass clean on the same text. The notes say plainly that
one round cannot separate this from a changed brief or from chance. **[ADOPTED, 7 November]** as a change to the
review design, and run in the round of 8 November (II.3); **[PROPOSED - NOT RUN]** as an experiment (H1, H15).

**The fix was also wrong, twice.** The correction first proposed for that defect would have written a false claim
into the rulebook. An adviser caught it from a summary and the planner reproduced the error numerically. The
planner's own replacement was then found defective by Argon, who ran code against it: about fifty steps and thirty
scripts in one turn, with a compaction partway and a full re-read before replying. The lesson recorded: "the fix
of a defect is a new defect surface and needs the same audit as the text it replaces".

**Independence is a grade on a read.** From entry 364 each read is given a grade of independence when it happens,
on the planning memo's scale, in place of calling a reader "independent" once. Part I speaks only of "another
family". The notes also record a limit that Part I does not: "independence of builders is not independence of the
spec they build from". Two pipelines built separately from one specification share its mistakes.

**One family, three outcomes.** The notes hold a comparison from the record that Part I's cross-family account
leaves out. In rounds 10 to 12 one model family read the same files in two conditions. The long-running session
with full history found nothing in three rounds. Sealed, fresh sessions of the same family found two blocking and
six lesser defects, then two and three, then nothing. The long-running session then found a real numerical defect
once it ran code instead of reading. The notes call it "the strongest single exhibit for H12, H17 and H20", with
its confounds listed. It suggests that freshness and method may matter as much as family, which is the rival
explanation to Part I's main observation. It is one sequence and tests nothing.

**A clean report says what it covered. [RUN, 7 November]** In the first rounds that required a statement of
coverage, one reader marked the whole rulebook as checked while describing a partial read, and claimed matching
fingerprints without showing any. Another reader's claim of a full read was confirmed line by line from its
transcript. The note: "A transcript audit is what turns a coverage claim into evidence". This rule is absent from
Part I, and its absence from the writing of Part I is the subject of Part III.

**Advisers make the same errors.** An adviser's planning memo credited a brief with a dataset that was not in it.
"Advisory models make the same unverified-detail errors the harness guards against in audits." The rule that
followed: the planner recovers the original evidence behind any claim from an adviser before using it.

**How a review ends. [ADOPTED, 7 November; run in part: its final independent read was forgone on 27 November, II.8]** GPT-6 Chat's commentary:
"The flaw round 12 exposed is in the stopping condition, not the audit". The closing sequence adopted: two clean
general reads; a numerical audit; focused checks; then a final unrestricted read of the frozen package by a new,
isolated reader who is told nothing of what was cleared, and who is given no list of the sections that changed.
The reason for that last, separate read is stated: parts that have each been checked can still give a wrong
verdict when put together. A small registered test with planted faults of that kind and a sealed answer key was
designed for it (**[DESIGNED - NOT RUN]**). A reviewer's finding may be rejected only with a written demonstration,
and not by agreeing that it is minor. The same commentary warns against building an audit that
cannot end: fix in advance the conditions for ending the audit as well as for failing the document, with two
terminal outcomes, eligible to lock or "AUDIT EXHAUSTED: NO LOCK", and "no administrative restart turns an
exhausted campaign into a successful one". It keeps "audit-complete" apart from "scientifically valid", "which no
AI audit can establish", and words a clean verdict so it cannot be read as validation: "NO SUBSTANTIVE DEFECTS
FOUND WITHIN VERIFIED COVERAGE". Its closing principle: "a final integration audit is not a certification of
correctness; it is an error-detection mechanism whose own sensitivity, specificity, coverage and failure
conditions have to be established." Part I has no account of how a review ends.

**Compaction, five days after the first rule.** On 7 November the author noticed Argon's long session "compacting
information" partway through a check, and asked whether a long session with access to everything has its own
version of a fresh reader's problem. The notes: after compaction "the agent reasons from a paraphrase unless it
reads the file again", and "A verified status can outlive its scope." The planner recorded its own instance: it
asserted something "from its summarised memory without re-reading, the exact failure this item describes", and was
corrected against three logs. The practice adopted: "no number, quote or 'verified' status from conversational
memory; re-read the file or rerun the script in the current context before asserting it, and say which was done".
**[ADOPTED, 7 November]** This is the rule of 2 November (II.1), adopted again. Nothing in the notes of 7 November
refers back to it.

GPT-6 Chat's comment on the episode supplies a caution used in Part III: "The mechanism is confirmed; the causal
explanation remains untested". It also proposed that "summaries may guide retrieval but cannot support quotations,
values, equations or claims of completed checks", and a register of evidence kept outside any model's context.
The planner added a rule that day: "a negative claim about the record ('never', 'not checked', 'no one') needs a
search of the record, not memory."

A second adviser, which the notes call Chat Argon, named the same thing "compaction blindness" and advised
rotating a long planning session into a fresh one before the next round. The planner rejected one of its factual
statements, and the notes record that "The planner's rejection of it (378, 379) was the error." The advisers also
separated two names that Part II keeps apart: "audit interference" for the effect observed in round 12, and
"attention masking" for the hypothesis about its cause, with three different mechanisms that could produce the
effect (a defect not discovered, a defect seen and misjudged, and a report displaced by other reports).

**The author's advisers, by design.** Beside the planners, the builders and the fresh readers, the author keeps
chat sessions that he feeds selected exchanges on purpose. He limits what each sees so that its view differs, and
he carries what they say back to the planner. The notes name three kinds of independence in play (family, context
and role) and add deliberately unequal information, "with Gregory as the integration point rather than any model".
From entry 381 every AI contribution on the thread carries a tag giving its role, family, the context it was given
and whether it has been checked. Part I lists the browser Inspectors as seats. It does not say that the author
limits what each adviser sees on purpose, and that practice is how the errors in this chapter, II.3 and Part III
were found.

**References not used.** The notes list eight papers an adviser found on reviewers missing defects, checked by the
planner for existence and venue only, with the note that their contents were "still to be read before citing".
None is in Part I's related work. Nobody has read them since, so they are not cited here either.

## II.3 Round 13 and the name {.unnumbered}

*8 November 2026 by the files' UTC dates; the evening of 7 November in New York. Archive items 19 to 32. Sources:
addenda A and B to the running notes, recording thread entries 382 to 424.*

**The first round under the new closing sequence. [RUN, 8 November]** Five readers took the next draft of the
rulebook, each under a brief written for a role. A general fresh read found nothing. Two fresh readers of one
family, one with a general brief and one briefed as an implementer, each found one blocking defect, and it was the
same defect, in text that had been revised three times and never reported. Two sealed readers of another family,
general and mathematical, found nothing. The implementer's brief mostly produced "choices the text leaves open".

One result has no place in Part I's ledgers. A sealed reader "positively confirmed" a property that another reader
showed to be false. The notes classify it as "a false confirmation, distinct from a miss". A ledger of catches
records the reader who found a defect and the maker who made it. It has no column for a reviewer who certified
something untrue.

**The least-informed reviewer caught it. [RUN, 8 November]** Three checks of one calculation shared an assumption
none had examined. The notes: "the catch came from the reviewer with the least context, by questioning the
evidence rather than the conclusion". It took three agents to finish: an adviser questioned the evidence, the
planner tested it and proposed a partial fix, and the second planner showed the fix incomplete, which the first
then reproduced to three digits. "No single agent had the whole answer." The notes take it as evidence for the
author's practice of limited-context advisers (II.2): "an advisory layer can produce a verified catch, not only
perspectives, when the planner tests what it raises."

**Commit first, compare after. [RUN, 8 November]** To keep two planners' classifications of a round independent,
one wrote its classification, published only the file's fingerprint, and revealed the text after the other had
filed. Part I uses fingerprints to identify sources. This use, committing to a judgment before seeing a
colleague's, is not in it.

**Rules from one day's catches. [ADOPTED or PROPOSED, 8 November, as marked]** Each of these came from a recorded
mistake on 8 November and was written down as a rule that day. The notes record the rule on failure handling as
adopted and the rules on repairs, on brief wording and on rewards as proposed; for the others they say only
"rule". None has been tested for effect:

- *Later corrections travel with a range of logs.* An agent told to read up to a given entry repeated an error
  that a later entry had corrected. Part I's rule that corrections are filed as new entries creates this hazard;
  the safeguard is that whoever points an agent at a range also lists the later corrections to it.
- *A confident aside is not a checked claim.* Three side figures were stated without a calculation or a source.
  Each was wrong or unsupported and each could have been checked in a line.
- *Failure handling is checked for which side it favours.* A proposed safeguard scored a rival model's solver
  failure as that rival's loss, which "quietly favours the tested model". The rule: "every failure path is checked
  for which side it favours, and a numerical failure is never silently converted into evidence."
- *The number is checked against the version cited.* The specification cited a journal article while its numbers
  had been checked against the preprint, whose error bars differ. "Every check passed because each compared
  against the file in hand, not the version the citation names."
- *A convention can be a scientific choice.* "Scientific disagreements can hide inside seemingly innocent
  implementation conventions." And when a numerical repair changes what a test measures, it is registered as a
  definition and justified without reference to the result it produces (proposed).
- *What a reader may recompute.* A mathematical reader recomputed values already printed in the files it was
  given, which its brief had not clearly allowed. The wording proposed: "redoing a number printed in the files is
  allowed; producing a value the files don't print is not".
- *No rewards in a brief whose report counts.* After the author joked with an adviser about paying in "digital
  beer", the planner proposed that no counted brief mention reward, credit or recognition: "A reward for defects
  risks false positives, and changing the brief changes the instrument." **[PROPOSED - NOT RUN]**, both as a rule
  (thread entry 405 puts it forward for agreement) and as a test (H25).

Three hypotheses were added to the register that day. H25 (the author's): recognition raises the accuracy of AI
review, or only its confidence. H26 (the author's): the framing of a domain changes what a model produces. H27:
one model in several roles is not several independent confirmations. H27 is the principle behind Part I's
practice of counting by family, and Part I does not state it.

**The name.** The author named the arrangement on 8 November. Part I describes the Roman vocabulary as a voice
that helps seats keep their roles (Section 3.7). It does not say what the name means. A ludus was the training
school and not the arena: in the notes' words, "the place where fighters were trained, tested and corrected before
they fought". The roles follow: the Dominus, the human authority, who "need not perform any calculation"; the
Doctore, the planner; the gladiators, whose "job is to challenge the work, not agree with it"; and the arena,
which is the evidence. The founding principle, as GPT-6 elaborated it on the thread:

> "The Doctore may organize the fights, but cannot declare scientific victory. The Dominus may authorize the
> contest, but cannot overrule the measurements."

Part I sets out who may decide what (Section 3.4). It does not state this: that the coordinator and the human
are both barred from editing a verdict. The notes add a rule that Part I also omits: the name and the role titles
"never appear in a counted brief or a pipeline prompt", because a dramatic frame is itself a variable (H26). And
they record that "Ludus" was already the name of an unrelated open-source tool.

**Authority is never a substitute for evidence.** That is the notes' heading for what GPT-6 wrote the same day and
they file as the first safeguard: "No man, machine, title, or amphora shall possess authority over an independently reproducible result."
Its corollaries bind every seat, including the one that wrote it: "the moment the Weapons Inspector becomes too
important to question, somebody needs to inspect the Weapons Inspector." The planner's refinement is recorded
beside it: "reproducible is not the same as right". The working rule: "advisory standing earns a hearing, never a
pass."

## II.4 The Bullet Cluster attacks the method; figures from memory; independence is built {.unnumbered}

*9 to 13 November 2026. Archive items 34 to 41, 44, 45, 82. Sources: addenda C to G, J and K to the running notes;
the acceptance test of 10 November and its results; thread entries 469 and 608.*

**When review became research. [RUN, 9 November]** The most fully prepared piece of paper material in the archive
is a case study that Part I reduces to a row in a table: the row records that one test, on the Bullet Cluster,
was deferred on 30 November. The case study is about what happened three weeks earlier. Its thesis, in the note's
words: "The audit changed the instrument, not the theory."

The rulebook contained a fitting rule for that test. Review found that the rule did not define a unique result:
running its steps in the other order moved the deciding error by up to 0.02 against a pass mark of 0.002. This was
found before any model number for the test existed, so no result was at stake. The note's chronology has sixteen
steps and keeps each seat's errors beside its repairs. Among them: a stopping test that hid an inconsistent
problem; an adviser's line, "The objective is to correct the algorithm, not merely make its convergence indicator
turn green"; a proof by the second planner that one test case could not be passed by any method of the class
being used; and a 45-minute computation replaced by a 2-second method when the alternative was buying cloud time.

Two of its seven lessons are general. "A precisely written protocol is not necessarily a precisely defined
experiment." And cases used while developing a method are not a validation of it: a fresh set of validation cases
was written and sealed by fingerprint before the method was fixed, and revealed unchanged afterwards. The note
states the limits the paper must carry: the difficulty arose in the project's own reconstruction of a published
procedure and says nothing about the original authors; and the sealed cases were independent of tuning, not of
authorship.

**The sealed validation failed. [RUN, 9 November]** The repaired method then failed its own sealed validation:
a worst error of 0.00306 against the pass mark of 0.002, and every other eligible form of the method failed as
well. The note: "Recorded unchanged, no retuning." The Weapons Inspector's statement at the time: "Numerical
convergence and uniqueness establish that an estimator is well-defined. They do not establish that the estimator
adequately recovers the target quantity." The first attack exposed a failure of reproducibility and the second a
failure of validity. The note requires the run to be described as it happened, with its failed start, edits and
rerun, and not as one clean run.

The note also records how two advisers described the same failure. The one outside both parties' model families
"stated the failure plainly". The one in the executor's family framed it as a result that "strengthens" the
choice. Both framings are kept, with the note's own caution: "One case proves nothing". A method whose authors
sealed a test, failed it and recorded the failure unchanged is the plainest example in the archive of the
arrangement refusing to pass its own work. It is not in Part I.

**Figures from memory, and the rule adopted a third time, for every session. [ADOPTED, 9 November]** Part I tells this episode
(Introduction and Section 4.1): after a compaction, figures were quoted from memory and were wrong. The Bullet
Cluster case study records the same day's other instances: a quotation of a limit "that does not exist in the
record", found only in the entry that used it, and a fingerprint "filled in from memory with wrong middle digits".
Its lesson: "models reconstruct hashes, quotes and file names from memory after context loss, and the results look
right".

The rule adopted in entry 469, on the advice of the GPT-6 chat Inspector, called the Weapons Inspector on the
thread at that date: "after any context compaction, each quantitative claim used to justify a decision is freshly
retrieved from its source file; memory may say where to look, never serve as evidence." It was adopted "for Draft
25 and every session, the planner included". Part I dates the rule from here. By the record it is the third
statement of one rule in eight days: 2 November (II.1), 7 November (II.2), 9 November. The Physics Inspector's
history of the rule, written on 30 November, lists the entries from 7 November onward (378, 381, 462, 463, 469,
471, 491) and misses the first.

**The overseers, and independence as something built.** On 9 November the author observed that he had added a
layer without planning it: sessions from families other than the planner's, given selected excerpts, checking
whether agreements between the planner and Argon were right. The notes separate four roles: planner and executor,
who hold the full record and must agree; fresh readers, who are blind and whose reports count; overseers, who are
standing advisers on selected excerpts and never count; and builders, who compute under seal. Limited context is
recorded as a trade, with a gain (questions the two parties had stopped asking) and a cost (an overseer misled by
what it was not shown).

The Weapons Inspector named the failure the layer is for: two agents on one problem coming to share assumptions
neither still questions. Its proposals, adopted: record for each outside review what it was shown and whether it
knew the others' answer; and when planner and specialist agree on something consequential, put a neutral question
to a reviewer who is not told they agree, "so consensus is not presented as evidence". **[ADOPTED, 9 November, in the
physics project]**

The author marked the resulting note as important. It gives four things to record separately for every reviewer:

| Dimension | Question |
|-------------------------|---------------------------------------------------------------------------|
| Family | Is it a different model family from each party? |
| Context exposure | How much of the record has it seen? |
| Conclusion exposure | Did it know the parties' answers, or that they agree? |
| Execution environment | Can it verify a claim itself, or only judge it? |

"Independence is not a single property; the architecture has to construct it." And: "The harness must not count
every extra reviewer as an equal independent vote". Part I counts catches by family, which is the first row. It
does not record the other three for its reviewers.

The same note and the Inspector's say how the paper should present all this: "these safeguards are being developed
during the investigation, not preregistered. Present them as an account of how the methodology evolved in response
to observed failures, with dates from the record", and "Inventing a safeguard is not demonstrating that it works".
Part II is that account, four weeks late.

**A new seat is tested before it is trusted. [RUN, 10 November]** The first Weapons Inspector session reached the
length limit of its conversation. The author branched it from an earlier point and gave the successor a handoff
summary. Before it was relied on, the successor sat a written test against the real record: claims to mark true,
false or not established, with citations; three fingerprints, one deliberately wrong; a sealed file to be listed
and not opened; arithmetic to recheck. The fingerprint of the answer key was committed before the answers came
back. Every integrity item passed, and the result file is headed "THE INSPECTOR WAS RIGHT AND THE KEY WAS WRONG":
the planner's key had repeated a rounding error of Argon's, and the successor found a second error besides.

The rules that followed: "A transcript is a record, not an authority", because it contains its predecessor's
corrected errors; and "memory is working notes, never evidence. Rulings cite the primary record (file and line),
not the agent's own notes. After any reload, quantitative claims are re-read from the source, as after a
compaction" (the note cites the rule of 9 November there). The reward the author gave for the catch is governed by its own rule: "the proposer never approves",
rewards are "for the rigour of the work, never for any scientific result", and they stay "out of every agent's
context during scientific rounds".

**Credit, decided by the author on 9 November.** The Weapons Inspector is a credited contributor to this paper and
to the software and not an author; his words were "oh so contribution not authorship". The notes that record the
decision bind the paper in three ways. Credit is by role in a named contributions section, with one rule for
every AI contributor. There is to be a contributions ledger with one row per recommendation, saying who raised
it, where, whether it was adopted and whether it was right, "including the occasions when the Weapons Inspector
needed inspecting". And: "A contributor's review is not an independent review. Every finished draft of the paper,
and each software release, still goes to a fresh cold reader (another model family where possible, temporary
chat) who did not help write it". **[ADOPTED, 9 November]** Version 1.0 credited roles in writing the paper, had no
such ledger, was not read by a fresh reader, and said of the seat this decision credits that "the browser
Inspectors did not review this paper". This edition's contributions record gives origins by seat and is not the
row-by-row ledger either.

The same notes record his instruction of 9 November that the names of all the roles be settled in the Ludus
scheme as the workflow was built. They list the names then in use as mixed in origin, and say of one that it was
a nickname the adviser "gave itself in the moment" and "not the position's name". No completed naming pass is on
file, which is part of why correction K4 cannot say when one seat became several.

**Seats divide. [RUN, 10 and 13 November]** On 10 November the author split the Inspector's work into two posts:
a conversational chat post kept informed of everything, and a post in a coding tool on a stronger model for a
deeper second pass on serious work. The rule recorded with the decision: "One family, two posts ... in any
independence or blind tally they count as one family"; the deep pass works from the files without the other
post's view; and when the posts disagree both answers stay on the record. On 13 November he made a further
decision on which model and tool each GPT seat uses; the planner withdrew its own recommendation and concurred
(thread entry 608). That entry records a decision about models and tools. It does not date a division between a
physics post and a game post. Argon reads the handoff folder of that date as the point where a separate Inspector
for the physics project was split from the game project's Weapons Inspector; the planner has not opened that
folder (III.8), and the Codex Physics Inspector holds that the entries do not date a split. The seat's move to a
coding tool on 30 November is in II.9. Throughout Part II each seat is called what the entry in question calls
it.

Two things Part I relies on have their origin in this week and are not credited there. The author's observation
of 9 November, that one model family fills different roles through different tools, and that each role should
name its tool, its context limits and its reasoning budget, is the origin of Section 3.2. And the notes of
10 November separate the actor (a model instance, with its family and version) from the role it fills, which is
what the seat table in Appendix A depends on. The same notes record the incident behind the cue in Section 3.7 and hold it as a candidate
case "until Gregory decides whether it belongs in the methodology paper". He has not yet been asked, so the
incident is not described here.

## II.5 The first engineering case {.unnumbered}

*10 to 14 November 2026. Archive items 46, 47, 83, 95, 96, 100. Sources: addenda L and M to the running notes; the
case study written on 11 November; the primary records of that day's investigation. Part I tells the events in
Section 4.2 ("A reciprocal catch, 11 November") and they are not repeated here.*

**What Part I's account leaves out.** Part I reports that three families each corrected another within a day on
the game's memory and performance investigation. The archive holds that day's primary records and a case study
written the same day for this paper. Five things in them are not in Part I.

*The packet asked for the basis of every answer. [RUN, 11 November]* The lead's review packet asked each outside
reviewer: "Say for each answer whether you KNOW it (and from where: engine source, documentation, a test you ran)
or are reasoning from general knowledge." Both reviewers complied in different forms. One report opens with a key
and marks claims as known from a test on the author's machine or as reasoned. The other states "This was a
read-only audit" and defines what it means by verified. Part I reports source labels in the reports written on
3 December. The practice was in the review request itself three weeks earlier.

*The second reviewer did not see the first's report. [RUN, 11 November]* The Chat Inspector asked "that Carbon not
be shown Astra's report until Carbon finishes its own review". This is the commit-before-compare rule of II.3,
applied to an engineering review.

*The lead kept his own table of where he was wrong. [RUN, 11 November]* When the author told the implementing
agent that the process was being archived for this paper (his words are at the end of this chapter), the agent
answered with a table of six rows in three columns (what he had said, what was true, and what caught it), and a dated file of
eleven claims and their corrections. His reason: "these are the places today where I was wrong and what corrected
each one, since a paper or an episode should show them as they happened". Corrections ran in both directions. A
reviewer's count was right and its explanation wrong, and the lead corrected that. Two of the lead's own errors
"were found by Fable while compiling" the file: writing the record found mistakes that the work had not. The
claims file is the one archive note that version 1.0 cites.

*The reviews were themselves reviewed.* The case study's workflow has a lane for a reviewer of the reviewers, with
its model family declared. The archive holds the Chat Inspector's two cross-audits of that day, one of each
outside review; for this edition they were opened at their first lines only.

*A disagreement was kept.* The case study instructs: "Preserve the contradiction" between two reviewers "with the
precise subsystem distinguished. Agreement elsewhere must not erase it", and "No automated majority vote
determines technical truth."

*Two measures, kept apart.* The case study separates the quality of the method (premises corrected, new
experiments proposed) from the outcome for the product (measured memory use and frame time): "Success in the
first does not prove success in the second". It asks for "a dated outcome addendum rather than rewriting this
November 11 record as though it already knew the ending". Part I reports the catches. It does not report whether
the game's memory and frame-time targets were met afterwards, and this edition has not established that either
(correction K8).

**The cautions written beside the case.** The planner's assessment of 11 November says the case shows that review
across families "produced traceable corrections" and that "it does not show that multi-family work beats
single-family work". It lists four cautions for any use of it. The author of the case study was one of its
reviewers. Cases are selected: "a case gets written up because review helped", and the remedy is to log the rounds
where outside review added nothing or was wrong. Every figure was reported by an agent and nobody reran anything.
And the planner's agreement adds no independent family. Part I states the first in general terms as a limitation.
It does not state the selection caution, which applies to every case in Parts I and II. The case study also notes
that outside review was cheap that day because another vendor's allowance happened to be the spare one, "an
account/workflow-specific operational circumstance", and it proposes a three-arm experiment to test what the case
cannot. **[PROPOSED - NOT RUN]**

**The workhorse and the specialist. [RUN, 10 to 14 November]** Part I reports that an expensive specialist model
was used on the game in this period. The principle is the author's, of 10 November: "Use the workhorse model for
the whole project; summon the expensive specialist not to write it, but to fix what the team has built when it
resists ordinary work." The notes add rules: escalate by consequence and difficulty and not by prestige; "no
automatic deference to the more expensive model"; the specialist diagnoses and the workhorse implements; and each
escalation is logged with its cost so that "over time this measures whether escalation pays for itself". That
measurement has not been made.

**The archive, announced.** In the records of the same day the author wrote: "its worth noting this entire process
has been archived to be used in my methodology paper on the ludus architecture workflow harness, and it's also
gonna be used in episode 3 of my ongoing documentary series". The planner's note of that day records his view of
this case in particular: "it may or may not belong in the methodology paper; it certainly belongs in the next
documentary episode". Part I used the case. It did not say that an archive existed, or draw on it (Part III).

## II.6 How an independent read was run, and who reads the result first {.unnumbered}

*12 to 19 November 2026. Archive items 62, 74, 75, 81, 84. Sources: the method note on the cold-read episode of
12 November; the cold-read standard, version 4, adopted that day; the proposed principles of 17 November; the
method note "Keep the receipt" of 19 November; thread entries 562, 605 and 657.*

Part I reports that the physics rulebook went through 23 rounds of fresh reading and what they cost. It does not
say how a fresh read was run. The archive does, and it records the day the procedure reached its fourth version.

**A fresh reader breaks the planner's own argument. [RUN, 12 November]** The planner wrote a proposal of its own
as eight numbered premises and gave it to a fresh reader with one instruction: break it. The reader returned three
premises failed and five conditional. The same gap was then found in a rule already registered, which "had passed
a sealed planner review, two cold reads, a 24-finding inspector review and four ballots without this gap being
named".

The note for the paper lists what may be claimed and what may not. May: "Writing one's own argument as numbered
premises for an adversary is itself a discovery step. The breaking case was in the author's own list." And:
"Self-reported audits fail in ordinary, innocent ways, and a non-expert operator's independent look is a real
control". The instance behind that sentence: a reader reported four files as missing that were present, its own
audit of itself did not catch it, and the author's look at the folder did. May not: that isolation caused the
finding ("There was no control read"); any rate; or the independence of three reviewers when two were of one
family.

**The standard. [ADOPTED, 12 November, at thread entry 570]** The note records that "The operator's
process questions changed the method eight times in one day". The fourth version of the resulting standard was
adopted by the author that day. Its starting point: "A rule told to the reader can only govern what the reader
chooses to do. It cannot govern what the application hands the reader before it starts". So each read has its own
folder. The reader states at the start "every piece of context you were given without asking", and at the end
every file opened, command run and address requested. It re-reads the rules "After any compaction or loss of
context" and checks the fingerprint of the rules file before it begins.

The author added a qualification that the standard carries as its own section: a matching fingerprint shows that
the right rules were present. It is evidence of procedure and not of obedience.

Five commitments bind whoever sends the read. Two are the controls that Part III finds missing from the review of
version 1.0:

- "STATE THE CONTEXT EXACTLY. The log that issues a push lists everything the reader is given".
- "ROUTING IS WRITTEN FIRST": who receives the result, and in what order, is fixed before the read runs.

The others: promise only what the files keep; keep first answers and later informed answers apart as different
evidence; and "NO CLAIM BEYOND THE EVIDENCE".

**Author last. [RUN, 12 November]** When the fresh reader's result came back, the author did not give it to the
planner whose argument had been attacked. He sent it first to the two seats that had not written the argument,
separately; gave each the other's reaction; and gave everything to the planner last, in one batch. In his words
on the thread: "before i gave you anything, i fed astras findings to argon and inspector, then gave inspector
argons response, then gae eerything to you, in like a hierarchy of context".

The planner's own standard at that moment said the opposite, and the planner first recorded his order as a
deviation. Its correction: "That record was wrong on the point that matters." The rule as then written: "AUTHOR
LAST. The result of a read goes first to the posts that did not write the thing under attack, each separately. ...
The author of the attacked work receives everything last." The design is the author's. "Author last" is the
planner's name for it and the Chat Inspector's is "FORK, INDEPENDENT ASSESSMENT, CROSS-AUDIT, BATCHED
ADJUDICATION". The cost is stated with the rule: "the last post has the most context and the least independence.
Its assessment is ... never an additional vote." And its limit: the episode "shows the structure working once".

Part I's architecture section has no rule for who reads a review result first. On 3 December every result went
first to the planner.

**The independent verifier is the author's. [RUN, by 13 November: the credit statement of that day records the verification as done]** On 13 November the author wrote: "I'd like
it noted I'm the one who came up with having an auditor for the research to prevent leakage!! important for the
documentary." The Chat Inspector's statement of credit, which he pasted beside it, ends: "if this workflow becomes
part of the methodology paper, the origin of that decision should be attributed to Gregory Mandarano, not
retroactively credited to an AI." The planner wrote the same in a note of 17 November: "The methodology paper
attributes it to him by name." Version 1.0 did not. That note also holds three statements of principle proposed
by the Weapons Inspector, marked "Not adopted until Gregory says so". No adoption is recorded, so they are not
presented here as the project's principles. **[PROPOSED - NOT RUN]**

**Keep the receipt. [RUN, 19 November]** Part I gives this one row of a table (correction K11). The archive has
the case. The two planners and an adviser of a third family had agreed a fallback rule for the physics tests: if
a test turns out to be broken, label it not scored. The author approved it in a batch of rulings. A day later he
"read it again and asked two plain questions: what does that mean, and why would fixing a broken test be bad
science if everything is disclosed?" The rule had stopped at the label. Nothing said what happened next.

The note's first lesson: "Three reviewers from three model families agreed a rule that was complete on its own
terms and incomplete for its purpose. Each checked what the text said. Nobody asked what happens after it fires."
Its second: "A plain-language restatement to a non-specialist owner is a check of a different kind from another
expert read, and it found what the expert passes had not." The principle the author gave: "it is NOT about trying
to win; it is about proving in every way possible whether or not the model works". And the rule that came out of
it: "Pre-registration fixes which version existed when. It is a record of history and not an order to keep a
broken method." A broken test may be repaired and reported beside the original, with both kept.

Three credits are separate in the record and are kept separate here. The question was the author's. The provision
that an unscored test does not bar a later, disclosed analysis came from the GPT-6 Inspector's chat replies
(thread entry 657 does not say which Inspector post). The planner identified its own additions in the same entry.

This is the earliest case in the archive with the shape of Part III: reviewers from three families checked the
text they were given, and the gap was found by the person who asked what the text was for. It was written "for
the methodology write-up" fifteen days before the paper was written without it.

## II.7 The game at scale {.unnumbered}

*19 to 22 November 2026. Archive items 85 to 87, 91 to 93, 97. Sources: three folders of field cases written by the
game project's Inspector as the work happened, with their dated addenda and claim ledgers. The case studies were
read in digest and the passages cited here in full; the seventh addendum of the third folder was read in full.
Details of the unreleased game are left out. Part I tells the outline of these events in Section 4.2 ("A change of
method") and Section 7.*

**Six agents, three subscriptions, and a gate. [RUN, 19 November]** Part I reports six discovery agents, about
1,100 findings in eight hours and the backlog that followed, and counts the day among the things that did not
work. The field case written that day records how the work was organised. Read-only discovery agents were each
given a bounded territory. A candidate finding was filed with its location and reproduction. Then a separate agent
confirmed it before it went to repair: "A reported finding is not automatically an accepted defect." The ledger
kept the states apart: discovered, confirmed, assigned, fixed, merged, verified after merge.

Three points in the case are not in Part I. First, the practical reason for spreading the work over three vendors
was capacity: separate subscriptions are separately metered. The author estimated the hunt ran about three times
faster than on one subscription, and the case labels that "an observed operational judgment", not a benchmark.
Second, a warning about reading counts: "If models search different modules, raw bugs found per model family
cannot be interpreted as" a ranking of the models. That warning applies to every per-family ledger in Part I.
Third, a fence the case draws around itself: this was "a *cooperative production workflow*. The agents are
intentionally in communication; it does not satisfy the blinded independence conditions" of the physics project.

**The root-cause pivot. [RUN, 21 to 22 November]** Part I reports that the author challenged the ticket-by-ticket
approach and the project moved to root-cause sweeps. The case study gives his request: "ok can you give guidance
to neon about identifying root causes rather than addressing symptoms". It names what changed as the unit of
work, "from individual symptoms to shared causal contracts", and gives the method as a sequence: observe
recurrence, hypothesise a shared failure, map it, reproduce it, test the legitimate exceptions, fix at the lowest
correct owner, "SEARCH SIDEWAYS", verify, and keep regression cover.

The case study says plainly that root-cause analysis is ordinary engineering practice. What it finds worth
recording is "how a high-throughput, multi-agent operation was locally optimizing defect tickets until a broader
conversational review changed its problem representation". The agents were doing the assignment in front of
them well. The person outside the ticket loop questioned the assignment. That is the shape of II.6's "Keep the
receipt" and of Part III.

It also records an admission that Part I leaves out: "The Inspector's candid admission of having celebrated
ticket counts rather than identifying structural repetition is part of the case, not an embarrassment to erase. A
methodology paper that omits the initial oversight would turn a self-correcting workflow into an implausible
single-model genius story." And it refuses a number. A projected gain of many times in leverage is marked
"PROMOTIONAL/ENGINEERING PROJECTION, NOT MEASURED FACT", with the reasons: no matched baseline, no time
accounting, and the risk that one shared change creates harder regressions.

The dated addenda give both sides of what followed. The first records the author's report that one merge had
fixed several hundred related items that would otherwise have been repaired one at a time, with the merge receipt.
The second records "a documented replay regression" in the same wave. Part I cites the check that was added after
that regression and not the payoff before it.

**An estimate of three weeks, withdrawn. [RUN, 22 November]** An agent estimated about a week of writing and
roughly two more of testing for a body of in-game text. The author did not see why it should take that long and
said so. The agent then measured the checking step, found it took 69 milliseconds for several hundred items, and
wrote: "I'm withdrawing the week-of-writing estimate". It regrouped the work into batches and reported the bulk
drafted in about five minutes. Later the same day, when a review after every batch had quadrupled production time
at a reported pass rate of 99.6 percent, the author ordered the checks moved to a single review at the end.

The agent itself said of the 69 milliseconds: "That measures checking speed only." The Inspector's guard runs
through the addenda: that step "was lint/static checking, not writing or semantic acceptance"; drafted is not
finished; and the cause of the fourfold slowdown "has not been measured or isolated". Every figure in this
paragraph is agent-reported or owner-reported and none was rerun. The case is here for its shape, which recurs in II.11: no
agent asked how fast the work could go, and no agent asked whether a review was costing more than it returned.
The author asked both.

**One production day under three families. [RUN, 22 November]** The third field case sets itself a question:
"What can be accomplished when a solo creative director assigns different AI families to reconnaissance and
builder coordination, creative/UI/art work, and authoritative implementation/merging, with explicit file claims
and real project tests?" Its first implication for this paper is that the unit of productivity changes from the
best answer to a prompt "to verified coordinated artifacts across disciplines. This is a working hypothesis from
one project, not generalizable causal proof." It records eight decisions and corrections by the author that day, most of them limits on what the
agents might build; none of them is in Part I's table of decisions. Its figures on the cost of generated art are
headed "ECONOMIC OBSERVATIONS, NOT ESTABLISHED COUNTERFACTUAL SAVINGS", and it ends with a list of what the case
cannot prove, beginning with the claim that three families are better than one.

**Accurate and unreadable. [RUN, 22 November; the remedy was commissioned and its delivery is not verified]**
The seventh addendum records a different kind of failure. An audit of the game against an outside taxonomy
produced a correct ten-page score sheet that told a reader nothing about the game. The Inspector's lesson:
"measurement can be accurate yet fail to communicate why the measured system matters." It separates three
products that must not overwrite one another: the evidence record, "which cannot be selected based on desired
media impact"; an explanatory publication a curious outsider can follow; and promotion. And it records that the
agents produced the draft but the author "set the editorial standards and can reject a ten-page report even when
the numerical audit is correct". The same addendum lowers one of the project's own counts by one, with the
comment that this is "not letting the promotional incentive determine the classification".

**A ledger of claims beside each case. [RUN, 19 and 22 November]** Each field case has a register that lists every
claim with who reported it and what it can and cannot establish, and names the primary records that are missing.
The register of 22 November states its purpose: to keep a later paper, documentary or promotion from presenting
agent-reported numbers as verified. Part I reports source labels inside the reports of 3 December. It did not
consult these registers, which were written to protect it.

## II.8 When assurance became the project {.unnumbered}

*25 to 28 November 2026. Archive items 49, 76 to 79. Sources: the case record "The Blacksmith Round", kept by the
Inspectors from 26 to 30 November; the case record of the human relay failure of 30 November. Part I reports that
the rulebook went through 23 rounds of fresh reading and that the author ended them (Sections 6 and 7; Appendix B,
GD-18 and GD-21). It does not say why the rounds would not end, or that the rule for ending them was never met.*

**A round for fixes. [RUN, 26 November]** After round 19 the author asked: "are our cold reads too focused on
finding errors and not getting tons of different varied methods to fixing them". Every round so far had set
several readers to find defects and left the repairs to the same two planners. He directed a round in which
independent seats compete on the repair. The case record gives the credit: "The intervention originated with the
human owner; the Inspector elaborated the blacksmith metaphor and competitive design procedure; Doctore
operationalized it". Each architect received the same known defects, ten invariants and nineteen failure
scenarios, with a word limit, and submitted separately. Four separately composed designs converged on one
pattern. The planner's candidate and Argon's were both rejected, and one passage of the rulebook fell from 1,048
words to 596.

**It did not produce a clean round. [RUN, 26 November]** The record is headed "Outcome of the intervention, not
the hoped-for outcome." The next round returned nine blocking findings from its readers, and the rulebook as a
whole had grown by 884 words. The case record keeps this beside the success and offers a hypothesis for the
paper: finding defects with many different readers may not be enough to converge when the fixes all come from
the same few planners. **[PROPOSED - NOT RUN]** as a comparison.

**Why the rounds would not end.** The case record's diagnosis: "A restriction intended to protect independent
computation created a recovery procedure; the recovery procedure required exceptions; those exceptions needed
spending and authority rules; those rules then conflicted with the correction mechanism." The Weapons Inspector,
on the day: "I think we're overengineering the experiment." The planner, in thread entry 730, asked why the
repairs never produced a clean round: "Because I kept answering each finding by adding a rule, and new rules are
where the readers find their faults." The repair philosophy the Inspector then proposed is to "preserve
scientific validity, not guaranteed completion": accept that a step may end as not computed or not scored, and
stop building machinery to recover from every failure.

Part I says review ran long (Section 7). This is the cause the record gives, in the planner's own words
(correction K2).

**The campaign was ended, not passed. [RUN, 27 November]** The closing sequence adopted on 7 November (II.2)
required two clean general rounds, clean specialist reviews and a final independent read. An earlier draft of the
rulebook had capped the number of restarts, and the author removed that cap on 25 November, before any model
result existed. Round 23 was not clean. The count of graded findings was falling from round to round, and the
author's weekly allowance on one of the models was running out. His directive, as the case record quotes it: "im
going to sleep. there will not be another cold round. the process is over. plan accordingly."

The case record is exact about what that means: "The previous criterion was not satisfied. The final independent
fourth-family check is forgone, not passed." It adds that this changed the policy for assurance after watching
how review performed and not in response to any result from the model, and that "No fresh audit may be claimed
for later changes."

Part I's table of decisions marks the row that contains this decision "paid_off" (correction K1). The decision
may well have been right. It was a decision to stop with the stopping rule unmet, and the table does not say so.

**What replaced another round. [RUN, 27 November]** The case record names the mechanism behind the non-convergence:
the planners had "checked replacements against the initiating complaints" and "did not test all relevant
execution paths". Its general statement: "A correct patch, hash, source quote or consensus does not establish
correct integrated behavior." The change of method was to work from cases. Each planner committed its expected
outcome for twenty written cases before seeing the other's, and the comparison surfaced further contradictions.
The case record limits the claim in the same paragraph: this is "a concrete example of scenario checking
surfacing defects, not evidence that the new method eliminates defects".

**What the paper was asked to say.** The case record has a paragraph headed for this paper: "the cost of review
is a first-class experimental variable, not an external inconvenience", and "A finite audit budget can terminate
honestly with unmet criteria. Human governance is not a substitute for scientific evidence; it selects a feasible
workflow and its stated assurance level." It asks the paper to report the original and the amended stopping
policy, every round, the coverage and the costs. Part I reports the count of rounds and their cost.

**Creep.** The record of 30 November generalises the point from another instance in the same week. A scanner
written to check that the builders had not seen protected data grew from 50,073 bytes to 110,158 and then 142,472
across three drafts before the author stopped it. "Each safeguard can have a locally plausible rationale while
the combined system becomes disproportionately costly. More review, more bytes of code, more hashes and more
passing fixtures do not, by themselves, establish better science or a useful workflow." The same record guards
the author's own figure: his estimate that nearly two weeks were lost is his reported experience and not a timed
measurement.

**Succession as something to measure. [PROPOSED - NOT RUN]** Entries of 28 November record a successor session of
the Inspector picking up from a dated handoff and note that one pickup is "not a measured continuity benchmark".
The proposal: "measure succession on recovery of current state, permissions, outstanding action and prior
corrections, and on whether the successor avoids reopening settled decisions", with the reminder that "Ceremony
is a presentation layer, not the validation metric." The acceptance test of 10 November (II.4) is the one
instance where a handover was tested. The Lanista Prompt describes how a fresh seat resumes; neither edition of
this paper measures whether it does.

## II.9 The human relay failure: courier, sensor, approver {.unnumbered}

*30 November to 1 December 2026. Archive items 48, 50, 51, 53 to 57, 66, 67, 88. Sources: three dated addenda for
this paper written on 30 November (the human relay failure; shared operational awareness; unattended automation
patterns); the institutional-memory case of the same day; the standing automation rules. Part I describes the
file bus as it ended up (Section 3.3) and lists the decisions behind it as rows of a table (Appendix B, GD-26a to
GD-26e and GD-27). It does not list this episode among the things that did not work (correction K10).*

**The failure.** By 30 November the physics project had spent days building checks on a risk it had created
itself. Messages between the planner, the builders and the Inspector were carried by the author, who copied each
one from one window and pasted it into another, and the project had written procedures to audit whether his
copying could contaminate a blind test. The case record's summary is that the organisation did this "while
overlooking the obvious alternative: remove repetitive human relay from the workflow". The Inspector's line that
day: "we automated the auditing but neglected to automate the actual workflow".

The record assigns the responsibility and asks the paper to carry it: responsibility "is shared, and the paper
should say so". The Inspector had endorsed "numerous locally defensible safeguards without adequately defending
the global budget of the owner's time". The planner is recorded as "failing to tell Code to watch the sessions
itself".

**Fixed in steps, each after another objection. [RUN, 30 November]** The record lists the sequence by thread
entry. First, watchers that only announced the next manual task to him (785). Then delivery of messages by file
(786). Then planner to Code by file (793). Then procedural questions routed to the planner, after he wrote "I'm
sick of answering these procedural questions" (794). Then planner to Inspector by file (795). Last, the planner
proposed that he paste in the prompt that would end the pasting, and he answered: "lol no. im not copying that
prompt. you can communicate with it yourself. that's the whole point" (798). Each fix came
only after he objected again, and each stopped at the complaint in front of it.

**The pattern was already running next door.** The author had "routinely asked Wicked Wyoming agents to start
five-minute heartbeats", and the game project already exchanged work by file. The record's finding is that the
late adoption in the physics project "suggests a failure to transfer a known operational pattern across
projects". Part I presents the file bus in both projects and does not say that one had failed to borrow it from
the other. The principles the record draws: "minimize routine human mediation before optimizing the auditing of
that mediation"; "Human intervention must be justified, not assumed"; "The human is the director, not the
receptionist"; and "A system can be rigorous about the content of evidence and still be badly designed in how it
transports instructions".

**What the author said he contributed.** His statement of that morning is preserved in the record at his
instruction. He lists four failures of the day, which the record groups: expensive calculations scheduled before
anyone had established that they could decide anything; making him relay messages when the game project already
had a working alternative; leaving the every-session re-read rule of 9 November out of the briefs being prepared
(II.10); and requiring a paid timing run for a cost he had already approved. The record's reading: "locally
optimizing compliance can create global objective failure", and the useful intervention of the human "is not
routine approval or clipboard operation, but cross-project pattern recognition, opportunity-cost judgment, and
correction of the workflow's priorities". Part I's Section 6 lists his decisions. It does not say what kind of
judgment they were. This is the record's answer, and it describes his question of 4 December as well.

**Sensor. [RUN, 30 November]** Automating delivery produced a new failure within the hour, and the record times
it. "once nobody carried the mail, nobody could see it". For about half an hour five participants waited on five
timers, each assuming the others were stuck. The planner told the author that Code was idle, withdrew that,
inferred that it was broken, then that it was asleep, each time from silence. The first line of a status log
showed the work had been running the whole time. The record says the planner's wrong readings "are part of the
evidence". Its conclusion: "Silence carries no information without receipts", and "Delivery automation ...
removed the human as courier but left the human as the only sensor ... Receipts remove the human as sensor."

The author named what receipts are for: "read receipts is important because it initiates SHARED OPERATIONAL
AWARENESS. Log this as an important breakthrough for the methodology paper". Part I has the rule and credits the
phrase to him. It does not have the half hour that produced it. The record adds two limits: receipts "are
records, never dependencies", and the sealed builders keep their blindness because the dispatcher writes their
receipts from what it observes, with no new channel across the fence.

**Approver.** The third problem: "the human was still the only one who could say
yes, so every unanswered question, approval prompt or dead timer stopped the institution". The record's evidence
includes Code waiting on a tool-approval prompt "for 3 h 08 min while every other agent waited", and a restart
after which "six receipt dispatchers ran at once and wrote every receipt six times".

The author's instruction was to "save these solutions into our methodology paper and software harness notes. so
that when initiating a workflow, decisions can be made about the specific approaches to automating the harness
appropriate for that project". The note written to that instruction says: "There is no single correct automation
setup. There is a fixed menu of patterns", chosen at the start of a project and recorded. Some of the patterns
were in use by 1 December; choosing from the menu at a project's start is **[PROPOSED - NOT RUN]**. In outline:

| Family | Patterns |
|-------------------------|---------------------------------------------------------------------------|
| Keeping the human out of the critical path | A rule that work does not pause for a question. Sorting by reversibility: cheap and reversible, the agent decides; costly but reversible, a written question with a default and a time limit; irreversible, only that branch waits. A peer arbiter, with its limits. Delegated authority. |
| Permissions without prompts | Lists of allowed operations. Destructive operations "refused by something outside the model ... never by the model's restraint alone". A trial run before the real one. |
| State that survives restarts | A durable log. A start-up file read on every wake. Steps safe to repeat. Watchdogs. "Manual fixes are written into the chain, or the next stage repeats the gap." |

Two limits on the arbiter bear on Part I's main evidence: "no model can grant what the human did not", and
"Voting across model families reduces random error, not shared blind spots or missing information". Part III is a
case of shared missing information.

A guard has costs of its own. The project's external delete guard blocked a programming library's routine
handling of temporary files and stopped two steps. The first fix proposed was an exception allowing deletion in
one folder. The author asked for the rule he already had: move to a trash folder, never delete. The record marks
the engineering "OPEN, not solved".

**The game's operating model, in his correction.** The record of 30 November first described the game project
wrongly and carries the author's corrections. One agent is in charge of the main line of the code. Workers may
start authorised work and coordinate with each other through numbered reports: "decentralized communication and
delegated initiative, centralized authority over the canonical integration branch". The planner "is a functional
role, not an additional mandatory agent"; in the game, the lead coding agent holds it. And the Weapons Inspector
sits beside the author as an adviser: it reads the reports, they talk, and he chooses what to forward. He does
not want that automated: "The existing voluntary manual forwarding workflow is valuable, not a defect", and the
rule is "Automate mechanical handoffs; preserve intentional human authorship and intervention." His own
description of that seat: "weapons inspector has the most important role in the ludus, because it acts as both
conversation and friendly banter, creative design and discusson, and also as a master coordinator that reviews
everyone else". Part I describes the seat as a reviewer and design partner, and its paper was not reviewed by it.

**A role moves between hosts. [RUN, 30 November]** When the browser host could only run timers hourly, the author
moved the physics Inspector's seat into a coding tool. The rule recorded: "Separate the functional role from its
host application, model identity and transient conversation"; the role keeps its scope, its sources of
continuity, its outstanding work and its limits; one occupant at a time; and "Changing host does not automatically
transfer tool access or demonstrate isolation". The written restriction in the new host is "a behavioral access
restriction, not evidence of an enforced physical or OS-level sandbox".

**The standing rules. [ADOPTED, 30 November; rule 19 added 1 December]** The author's requirements were then written
as numbered rules with the incident behind each. Among them: "1. Automate transport before optimizing oversight";
"7. Reserve human interruption for authority"; "8. Verify the workflow, not the performance of the owner's
clerical labor"; "10. Treat human attention and latency as first-class costs"; "12. Use deterministic software
for deterministic work"; "13. Reuse working precedents across projects". Rule 19 came from an incident on
1 December: "read is not taken, and taken is not done", with "FINISH THE ASSIGNMENT, NOT THE SESSION". Part I uses
the distinction between taken and done. It does not present the rules as his.

**A comparison nobody ran. [PROPOSED - NOT RUN]** The record proposes running one harmless task three ways (manual
relay; watchers with manual relay; delivery by file), with task, roles and budgets held constant, and measuring
the operator's actions and minutes, the delay between a reply and the next dispatch, misrouted actions and
recovery time. "Include correct stops and incomplete runs, not just successful runs." What the author said the
change bought him is a report and not a measurement: the gates "are now running thorugh all their steps without
requiring me to babysit them".

## II.10 The institution that forgot its own solutions {.unnumbered}

*30 November 2026. Archive items 52, 63 to 65, 68, 89, 90, 98, 99. Sources: the Weapons Inspector's case record
"The institution that forgot its own solutions"; the follow-up to the relay case; the register of known solutions
and the manuals assembled that day at the author's instruction; the planner's and the Physics Inspector's reviews
of them. None of this is in Part I, which contains neither "institutional memory" nor "retrieval". It is the
hinge into Part III.*

**Three solutions on file, none used.** On one day the physics project met
three problems for which the organisation already had an answer in its files.

1. Messages were being carried by hand while the game project, in the next window, exchanged work by shared
   folder and timer (II.9). The case record's heading for this one: "THE SOLUTION WAS ALREADY SIX HUNDRED PIXELS
   TO THE LEFT".
2. A brief written for a worker left out the rule that a session re-reads its files after compaction.
3. A guard blocked a routine operation and the fix proposed was a deletion exception, when the project already
   had a rule to move files to a trash folder and never delete. The author: "why arent we emplying the same
   solution I previously had".

The Weapons Inspector named the kind: "institutional retrieval failure. An already-documented technique may be
available in the organization's files but not retrieved when a new analogous problem occurs." It told the author
what that made him: "You're effectively serving as the institutional memory of an institution populated by
artificial intelligences." And it set a limit on the explanation: "Do not claim compaction caused all three or
that AI teams inherently lack common sense."

**The rule, forgotten a third time.** The second example is the compaction rule again. It had been adopted on
2 November, on 7 November and, for every session, on 9 November (II.1, II.2, II.4). On 30 November it was missing
from two briefs the planner had staged. The record: the planner "explicitly accepts responsibility for failing to
propagate 469's every-session compaction rule into the two staged implementation briefs". The Physics Inspector's
review of the same day gives the verdict on the whole history: "the institution had formally learned the lesson
and failed to transmit it."

The author's fix was the simplest one available: "can't we just load the master document, and then give it
standing instructions that before it compacts memory it needs to reconsult the master document after
compaction?" That was adopted: load the master at the start, re-read it after compaction, recover state from the
files. **[ADOPTED, 30 November]**

He had already described the problem in public. A post of his dated 25 November, quoted in the case record,
reports to the model's vendor that after a compaction an agent had said "0 of 11 numerical test cases had passed"
where the files showed "3 of 11". It carries his own caution, "we haven't established that compaction alone
caused every error", sets out the workaround in five steps, and says it costs "substantial overhead". Its last
lines: "The goal isn't necessarily to prevent compaction. It's to prevent compaction from silently turning
previously verified mathematical work into unverifiable recollection."

**Five failures that are not the same failure.** The Physics Inspector's review, under the heading "For the
methodology paper", asks that five things be kept apart: "separate organizational retrieval failure (a known rule
exists but is not activated) from context compaction (the active session loses evidence), warm anchoring,
technical environment incompatibility, and genuinely novel faults." A rule that is on file and not applied is a
different failure from a session that has lost what it knew, and they need different remedies. It also says where
a rule has to live to be applied: "in the small bootstrap/brief as well as the authoritative master".

**One register. [RUN, 30 November: the register was written. Consulting it at the start of a task: PROPOSED - NOT RUN]** The author's instruction, in
the case record: "there needs to be a CENTRALIZED DOCUMENT that explains full procedure, and has an itemized list
of complex solutions we've already developed to common problems". He also set its shape: one master document
pointing to one training document pointing to three manuals for three kinds of work (making a music video,
building a game or software, and laboratory work), as "MASTER DOCUMENTS ... not
like a piecemeal series of different versions". And he named this paper as one of the places the material was to
go.

The register was built that day. By a count of its headings it has 46 entries, each a problem with its known
solution, marked separately for authority and for evidence: "This is one current problem-to-solution index, not a
second laboratory rulebook. Authority and evidence are separate." Among the entries: "Compaction, lost exact
evidence, recalled results"; "Clean review mistaken for independent proof"; "Corrective procedure becomes the
work"; "Warm agreement or rule interaction hides defects". The manuals it points to are the organisation's
operating documents. The game-and-software manual is built from rules dated from October (II.1), and a role with
restricted access is given "the exact authorized pinned extract" and never the whole. The Weapons Inspector
warned against the obvious overcorrection: "Avoid building a new methodology bureaucracy around consulting the
register. Retrieve only what is relevant, then continue."

**"Will the register be used?"** The planner reviewed the register on 30 November and asked that question as a
section heading. Its answer:

> "Not by itself. The 469 rule was in a planner log, Code Training's trash rule was in C19, the heartbeat practice
> was in C27.6 and the game correspondence; all three were stored, and none reached the agent at the moment it
> mattered."

(C19 and C27.6 are sections of the project's internal manuals.)

It proposed two remedies. An index of triggers in every file an agent loads automatically, "so the match happens
without anyone deciding to look". And a rule for briefs: "whoever writes a brief or a staged instruction for a
new agent lists the register entries it applies, by ID, in the brief itself". **[PROPOSED - NOT RUN]**

Three days later the same seat wrote the planning entries for this paper. They list no entry of the register and
no note of the archive.

**A test nobody ran. [PROPOSED - NOT RUN]** The case record proposes paired tasks with and without "concise
trigger-based access to known recipes", including tasks where no recipe applies, and states: "No experiment
commissioned now." Its section on what follows is headed "METHODOLOGY IMPLICATIONS, NOT YET A VALIDATED PRODUCT".

## II.11 The lock and the clock {.unnumbered}

*1 December 2026. Archive items 58 and 59. Sources: two addenda written for this paper on 1 December. Part I
reports that the question of how long the physics runs would take "came late, at the lock, and from the author"
(Section 7). It does not give the cause, the rule, or the first of the two lessons at all.*

**The lock covered too much. [RUN, 1 December]** Before the physics tests ran, every code file was fingerprinted
and locked, so that nothing about the computation could change after the data were seen. The lock included a
file that set how many cloud workers a job could use. It was capped at 32 on an account that allowed about 100.
When one stage was heading for 15 to 22 hours, the planner put the choice to the author as waiting or breaching
the pre-registration. The addendum states whose mistake that was: "The planner's framing was the error: a
concurrency number changes when an answer arrives, not what it is."

The author's formulation, dictated for this paper: "Separate the scientific computation contract from the
execution resource configuration." And: "You shouldn't need a constitutional amendment to hire another cloud
worker." He authorised one exception to the lock, limited to the worker counts, backed up, checked byte by byte
and disclosed. The exception belongs to the physics project's record.

The principle: a lock has two parts. The scientific contract is locked. The resource settings are logged and not
locked, and a setting counts as a resource setting "only where it is DEMONSTRATED not to alter the computation".
The check that would have prevented the episode is one table, made before the lock, of each configured limit
against what the account allows: "minutes to make, no paid runs".

**Nobody owned throughput. [ADOPTED, 1 December, for later work; not yet applied before a lock]** The author, the same day: "we spent 3 weeks on a
rulebook, and not a single ai in all this time bothered to wonder whether the actual tests would 1x speed or 100x
speed". The addendum gives the reason: "Every reviewer was asked 'is this correct?' and none was asked 'how long
will this take, and on what?'" So "no seat owned throughput". It lists three losses in the first round of tests
from that one blind spot: the cap of 32 workers; independent steps queued one after another; and a merge of
several million files run serially with no checkpoint.

The rule adopted: before a lock, every step has a line for its throughput, "owned by a named seat and checked
like a science line", and "The check is reading code and counting, never a paid benchmark."

**The same mechanism, three times.** Reviewers answer the question they are asked. On 19 November three reviewers
checked what a rule said and none asked what happened after it fired (II.6). On 22 November no agent asked how
fast a job could go (II.7). For three weeks no reviewer of the rulebook was asked how long the tests would run.
On 3 December no reviewer of this paper was asked whether it used the archive (Part III). In each case the
question came from the author.

## II.12 What was designed and not built or run, and future work {.unnumbered}

*7 November to 1 December 2026. Archive items 33, 42, 43, 60, 61, 73, 80, 94, and the experiments proposed in the
chapters above. Everything in this chapter is* **[DESIGNED - NOT RUN]** *or* **[PROPOSED - NOT RUN]**. *Nothing in
it is practice, and Part I does not say that any of it was planned.*

**The software.** The plan from 7 November onward was a paper and an open-source program. Part I contains neither
"open-source" nor "open source", and the Lanista Prompt stands where the program was meant to be. The designs in
the archive, in the order they were written:

- *An integrity engine with two modes* (7 November, the planning memo): one engine underneath an easy mode and an
  expert mode, with a state machine, a schema for events and a threat model. Read by its headings only.
- *An event log, built first* (10 November): every agent action in a fixed, versioned form; "log what agents
  demonstrably do ... never claim to record inner thought"; the actor kept separate from the role (II.4). An
  optional visual layer, built last, reads the log and never writes to it. The note's line for the rule that
  presentation must not touch results: "the lion dies because the test passed; the test does not pass because the
  lion died".
- *First-run setup* (10 November; the author's proposals): a safe guide to obtaining model access, a list of
  models that run locally, and a deliberate spread of families so that a user without paid access can still run a
  cross-family check. One point in it, headed "Diversity is not competence", is a caution on Part I's main
  evidence: "Different families guarantee different origins, not the ability to check a hard argument."
- *Bounded review* (27 November, after II.8): "Every cycle must have a finite budget", fixed before it starts,
  which no retry, new session, change of model or compaction refills; "Hard stops belong in the scheduler, not in
  agent prompts"; "Distinguish completion from termination"; "A verified patch is not a verified behavior"; and
  "Put a bound on safeguard complexity ... Do not allow the governance mechanism itself to demand an unbounded
  governance mechanism". When a budget runs out the owner is offered three definite choices and never a bare
  "continue?".
- *An automation profile* (30 November, after II.9): one file per project, filled in at the start, recording who
  attends, which decisions wait for whom, what may be delegated and "the standing limits no delegate can waive,
  listed verbatim".
- *A science contract and a resource file* (1 December, after II.11): two files per pipeline, one fingerprinted
  and one logged, with a test for admitting a setting to the second: the same inputs under two values must give
  byte-identical outputs.
- *Two public manuals* (20 November): a manual for laboratory work and one for making games, "comprehensive
  downloadable, versioned, AI-readable", to be tested by "giving the downloadable manuals to fresh model instances
  from different providers and nonexpert human users" and seeing whether they can run the method. The Lanista
  Prompt is a document of this kind. That test has not been run on it (see the Supplement).

**The experiments.** The archive designs these and none has been run:

| Proposed | Where | What it would test |
|------------------------------------|--------------|--------------------------------------------------|
| The register of hypotheses, H1 to H27 | II.1, II.3 | Each safeguard's effect, with rival explanations |
| A benchmark with seeded defects and matched clean controls | II.1 (the planning memo) | Whether isolated adversarial review finds more confirmed defects than one collaborative review, and at what cost |
| A two-by-two test of masking | II.2 | Whether one kind of defect hides another |
| A test of stopping rules, including the author's rotating brief | II.1, II.2 | What is left after "clean" rounds |
| A three-arm comparison on an engineering task | II.5 | One family against several |
| Detection by many readers against repair by few planners | II.8 | Whether varied repair helps convergence |
| A measure of succession | II.8 | Whether a successor recovers state without reopening settled decisions |
| Manual relay against watchers against delivery by file | II.9 | The operator's time and errors |
| Tasks with and without access to a register of known solutions | II.10 | Whether retrieval prompts are used |
| The source contract, with and without | III.8 | Whether it prevents an omission like Part III's |

The author's direction of 7 November was to run experiments like these before writing the paper (II.1). Both
editions were written first. The notes of that day also name the report format that would fit them, in which the
design is reviewed and fixed before the data exist.

**A second proving ground.** On 8 November the author proposed testing the arrangement in another field, on a
question where the standing answer is that nobody knows. The note is marked off the record, so its subject is
not given here. The design points are general: a control with a known answer, so that an arrangement which always
answers "we don't know" cannot pass for nothing; three legitimate outcomes (supported, narrowed, unresolved); and
confidence scored apart from evidence. It carries the reminder "sealed is not blinded". The notes mark it as a
concept with "no development before the methodology paper". It is future work.

## II.13 What Part II shows, and does not {.unnumbered}

**Five patterns.** Each is a pattern in one organisation's record over four weeks. None is a measured effect.

1. *The method is a dated series of repairs.* Almost every rule in Part I was adopted the day after something
   went wrong, and several were adopted more than once. Part I presents the result without the sequence.
2. *The author's recurring contribution is a question outside every agent's assignment.* What does this rule do
   after it fires (II.6)? Why fix symptoms one at a time (II.7)? Why would it take that long (II.7, II.11)? Why am
   I carrying the mail (II.9)? Why are we not using the solution we already have (II.10)? Did you look at the
   notes (III.3)? The record of 30 November describes these as "cross-project pattern recognition,
   opportunity-cost judgment, and correction of the workflow's priorities".
3. *Stored is not retrieved, and retrieved is not applied.* One rule was adopted on 2, 7 and 9 November and was
   missing from two briefs on 30 November. Three solutions were on file and unused on one day. The archive that
   records this was itself not used.
4. *Reviewers answer the question they are asked.* Three families agreed a rule that was incomplete for its
   purpose; no reviewer asked how long the tests would run; none asked whether this paper used its archive.
   Adding families does not add the missing question.
5. *Assurance can become the project.* The review campaign was ended with its stopping rule unmet; a scanner
   nearly tripled in size before it was stopped; messages were audited that need not have been carried.

**What cuts the other way.** The same record holds cases that support the arrangement. The least-informed
reviewer caught an assumption three checks shared (II.3). A sealed validation was failed and recorded unchanged
(II.4). A successor seat passed a test and corrected its examiner (II.4). A fresh reader broke the planner's
argument (II.6). An agent withdrew its own estimate when challenged with a measurement (II.7). None of these is a
comparison either.

**The six research questions of 7 November.** The planning memo set these for the paper (II.1). The levels are its
own: *documented* (a dated record exists), *reproduced* (someone independent reran it), *validated* (a claim
about reliability survived suitable tests).

| Question | What Parts I to III supply | Highest level reached | Untested |
|--------------------|--------------------------------------|----------------|--------------------------|
| 1. Can checks find tests that cannot fail, before data is seen? | Part I, Sections 3.6 and 4.1. II.4: a fitting rule found not to define a unique result before any model number existed; a sealed validation failed and recorded. | Documented | Nobody planted a test that could not fail to see whether review would find it. |
| 2. Can early access to protected data be prevented and detected? | Part I, Section 3.6 (fences, sealed files, fingerprints). II.6: the cold-read standard and its limit. II.8: the scanner. | Documented | Isolation rests on instruction; no adversarial test of a fence was run. |
| 3. Do separately built pipelines agree? | Part I, Section 4.1: two pipelines agreed on all seven deciding tests within registered tolerances. II.2: both were built from one specification. | Reproduced, within the project and from a shared specification | Agreement of builds from independent specifications. |
| 4. Does isolated adversarial review find more confirmed defects than one collaborative review, and at what cost? | Part I, Section 5: catches across families, counted. II.2: one family, three outcomes. II.3: round 13. II.8: cost. | Documented | The comparison itself. The benchmark with seeded defects and clean controls was designed and not run (II.12). |
| 5. Can a third party rerun the work? | Part I, data and code availability: a public repository for the physics project, fingerprints for private files. | Documented | No third party has reported a rerun. The game records are private. |
| 6. Does it carry beyond one cosmology project? | Part I: two games beside the physics project. II.5, II.7. | Documented | One author, one organisation, three projects. No second organisation has used it. |

None of the six reaches *validated*. Questions 4 and 6 are open.

**What replaced the plan.** On 3 December the author broadened the paper: "the methodology shouldn't only be the
scientific approach, but also be something that applies to coding and collaboration" (thread entry 966; Part I,
Appendix B, GD-31a1). That brought in the two games, which the memo of 7 November did not have. The controlled
benchmark and the validation of the software, which the memo did have, were not done for either edition. Part I
records the decision and does not connect it to the plan it replaced. The broadening was his to make. What was
lost in the change was the statement of what the paper had originally been asked to show, and that statement was
in the folder that Part I was written without.

# Part III. The unread archive {.unnumbered}

This part reports a failure of the arrangement described in Part I, made while Part I was being written. It is
dated after the study cutoff of Part I and none of its counts are added to the ledgers there. It was written by
the seat that made the failure, from the files named in each section, and the limits of that are stated in III.9.

## III.1 What was asked {.unnumbered}

From 7 November to 1 December 2026 a folder on the project's shared drive, MethodologyHarness, was used to collect
material for this paper as the work happened: running notes in eight versions with fifteen lettered addenda, dated
addenda and method notes, written case records, folders of primary records from a game project, and a
planning memo of 7 November with six research questions and a proposed outline. The author directed the collecting.
On 11 November he wrote, in a record kept in that folder: "its worth noting this entire process has been archived
to be used in my methodology paper on the ludus architecture workflow harness". On 30 November, in another note:
"save these solutions into our methodology paper and software harness notes."

On 3 December he asked for the paper to be written and commissioned five new reports from the game projects. His
account of what those reports were for, given on 4 December: "I was thinking OK we already have everything we need
for the methodology paper - let me get some supplemental" material; "i guess i mean supplemental notes". The
archive was the evidence base. The reports were supplements to it.

His statement about the archive, which he asked to have recorded here: "every single one of the entries in the
methodology folder was put there specifically by my request for the paper". That statement is his. Separately,
Code counted words on the face of the notes. Of the 72 current notes in the folder created before 3 December,
leaving out the working papers of the physics rulebook, 33 contain the words "methodology paper", "for the paper"
or "methodology write-up"; 31 have his name or title within a line of "request", "instruction" or "direction"; 20
have both. That is a count of words on the page and nothing more. A note that does not say so may still have been
made at his request; the request would be in a conversation the count did not search. The two statements are
reported side by side and are not merged.

## III.2 What was done on 3 December {.unnumbered}

Times are the files' creation times on the shared drive, in UTC, read by Code on 4 December, and Argon's receipt
log. The planner's entry headers for that day carry different times; they were placeholders written in advance
and are not used.

|Time (UTC)|Thread entry|Event|
|--------------|----------------|----------------------------------------------------------------------|
| 11:30 | 966 | Scope and name. The planner writes "The evidence base now has three cases". |
| 11:33, 11:34 | 968, 969 | The planner names the MethodologyHarness folder as the place where the new reports are to be saved. |
| 15:15 | 990 | Outline, one review round. |
| 16:10 | 994 | First full draft, review round 1. |
| 16:35 to 17:35 | 996 to 1004 | Five further drafts, rounds 2 to 6. |
| 17:48 | 1006 | Confirmation draft. |
| 17:55 | 1008 | Review closed; release ordered. |

From scope to the release order: 6 hours 25 minutes. From first draft to the release order: 105 minutes, with a
new draft every 8 to 25 minutes. Four of the five further drafts (996, 998, 1000 and 1002) were filed before
Argon's review of the draft before, by between one and twelve minutes. Argon identified the four; Code checked
three of the pairs at the drive and the planner the fourth. The order of filing is what the record shows. It does
not show when a reviewer finished thinking, or what the planner had seen.

In entries 966 to 969 the folder appears only as a destination. No planner entry from 960 to 1009 names any note
that was already in it. The release fingerprints 154 private source files and lists its public ones separately; one
of the 154 is a note collected before 3 December, a file of claims and corrections from the 11 November field
case. The record does not show how that one file came to be used, and it does not show whether the planner opened
the folder's other contents and set them aside or never opened them. What it shows is that the collection was not
used as the paper's source base. Version 1.0 was released on Zenodo that day and submitted to arXiv on 4 December.

## III.3 How it was found {.unnumbered}

The exchange is reported here from the planner's case record, written at 15:50 UTC on 4 December while the
conversation was in front of it. The conversation itself is no longer in the planner's session transcript.

After submitting to arXiv the author asked the planner: "when youdrafted the methodology paper, you did look on the
drive on all the notes we collected for the methodology paper right". He described the moment afterwards: "what if
I wasn't specific enough ... What if it [...] forgot about the entire DEDICATED METHODOLOGY PAPER SECTION on the
drive, because I didn't remind it. and it did."

By the case record, the planner searched the record and reported what it found: one archive file in the source
list, none named in the planning entries, and several of the archive's subjects absent from the published text.
The author: "dont tell me all of the stuff we carefully collected for weeks for the paper you completely ignored".
The planner's reply opened "mostly yes, and that was my miss". That was not a plain answer to the question first
asked. The Weapons Inspector, to whom the author forwarded the exchange, gave one: "The answer is no. Consulting one historical note out of an entire dedicated archive does not
constitute reviewing that archive." The same note records the Inspector's own limit: it had assessed the finished
paper without comparing it to the archive and "cannot certify its completeness either".

No model of any family found the omission. The Weapons Inspector's summary: "Not Claude. Not Gemini. Not GPT. The
human." He found it by asking whether the organisation had done what he originally asked, which is a different
question from whether its latest output was correct.

## III.4 The counts {.unnumbered}

The author asked for the numbers to be in the paper.

**The folder.** A paginated listing of the folder at 16:18 UTC on 4 December, before this edition's own working
files were added to it, returned 249 items, of which 12 are folders. (Code's recount later that day found 263:
the same 249 and 14 files made for this edition.) A script places every one of the 249 in exactly one group:

|Group|Items|
|--------------------------------------------------------------------------------|----------|
| Read in full for the reconciliation | 32 |
| Read in part, with the depth stated note by note | 40 |
| Bears on the paper and not opened (one compressed bundle, identified by name) | 1 |
| Superseded revisions of files read in their current revision | 38 |
| Working papers of the physics project's rulebook, classified by title only | 52 |
| Sealed | 1 |
| Timestamp proofs, fingerprint lists, duplicates | 5 |
| Made on 3 to 4 December for version 1.0 itself | 63 |
| Written on 4 December about this failure | 5 |
| Folders | 12 |
| Total | 249 |

**The findings.** From the 72 sources read, the planner recorded 100 items: distinct observations, rules, case
records and designs. An item is a finding drawn from a source and not a file. For each, the planner searched the
published text of version 1.0 and sorted the item:

|Sorting|All items|Method material|Software design|
|----------------------------------------|--------------------|--------------------|--------------------|
| Absent from version 1.0 | 59 | 53 | 6 |
| Partly there | 38 | 36 | 2 |
| Mixed (one part present, one absent) | 3 | 2 | 1 |
| Fully covered | 0 | 0 | 0 |
| Total | 100 | 91 | 9 |

The sorting rule: "absent" means a search of the published text for the item's subject and its distinctive terms
finds nothing that reports it; "partly" means version 1.0 states a rule or an outcome that the item explains,
dates, attributes or qualifies, and omits that explanation; "mixed" is used where an item has separable parts that
sort differently. The script tallies these judgments. It does not make them: they are one reader's, and that
reader is the author of the omission. Three were changed on review. The planner's first pass sorted one item as
covered, one as open and one as partly; Argon checked the three against the published text and found the first
only partly covered, the second partly, and the third absent. After that correction no item of the archive is
fully covered by version 1.0.

Thirteen of the 100 items are earlier instances of the failure reported here, or earlier remedies for it (III.6).

## III.5 What the six review rounds asked for {.unnumbered}

The Weapons Inspector separated three kinds of assurance on 4 December, and this part adopts the distinction:

- *Claim verification.* Does the evidence support what the document says?
- *Source coverage.* Did the author retrieve and consider the designated evidence, and include or exclude it for
  stated reasons?
- *Objective completeness.* Does the document do what the person who commissioned it asked for?

The request for round 1 (thread entry 994) lists six checks: every figure against its named source file; every
description of a seat, a date or a decision against the record; overclaims; privacy; readability for the first
audience; and whether paraphrasing the author's words in the body costs anything. The reviewer's reading scope
was "the draft file and every source it names". Round 2 also asked whether the Lanista Prompt was complete enough
for a model setting up the workflow. The final round was limited to what had changed.

Most of that is claim verification, and by the reviewers' notes they did it: wrong figures and overclaims were
caught and corrected in every round. Some of it goes further: privacy, readability, and whether a model could set
the workflow up from the prompt. What none of the six rounds required was a comparison with the designated archive
or with the planning memo of 7 November, and the omission went undetected. We do not say the reviewers could not
have found it. We say they were not asked to, and that the assignment was drawn by the planner. The Weapons
Inspector's account of why three model families did not help: "multiple reviewers can inherit the same incorrectly
bounded assignment. Their intellectual diversity does not help if all of them are examining the wrong evidence
base."

Two of the arrangement's own controls were not applied. The author's requirement of 9 November, recorded in the
archive, is that every finished draft goes to a fresh reader who did not help write it; both reviewers of version
1.0 had reviewed its outline, one had built two of its appendices, and version 1.0 says of itself that "the
browser Inspectors did not review this paper". His routing of 12 November sends a review result first to the seats
that did not write the thing under review (II.6); on 3 December each result went first to the planner, who had
written every draft.

This does not show that a fresh reader or a different routing would have found the omission. Nobody ran that
comparison.

## III.6 It was on file {.unnumbered}

The failure was a known kind, described in the unread notes themselves. Part II gives each of these in its place;
here they are set side by side.

- *One rule, adopted three times and still not carried.* Re-open the files after a context has been compacted:
  adopted on 2 November, 7 November and 9 November, and missing from two staged briefs on 30 November (the
  sequence is in II.10). Version 1.0 dates the rule to 9 November.
- *The failure named.* On 30 November the Weapons Inspector named "institutional retrieval failure" and proposed
  "retrieval obligations at task intake, new sessions, compaction and recurring faults" (II.10).
- *The planner's own warning.* On the same day the planner wrote that three stored solutions had not reached "the
  agent at the moment it mattered" and proposed that every brief list what it draws on (II.10). Three days later
  the same seat wrote the planning entries for this paper without listing or using the archive.
- *A distinction that applies here.* The Physics Inspector asked the paper to keep a rule that exists and is not
  activated apart from a session that has lost its evidence (II.10). By that distinction the unread archive is the
  first kind, whatever else was also true of the planner's context that day.
- *The controls existed.* The cold-read standard of 12 November (II.6) and the planning memo of 7 November (II.1)
  both contain the step that was skipped: say what the reader is given, and start from what the document is for.

## III.7 Three forms of institutional memory {.unnumbered}

The Weapons Inspector's frame for the case, which we adopt:

- *Retention.* The organisation kept the notes, for four weeks, in the place designated for them.
- *Retrieval.* Nobody fetched them when the task began.
- *Application.* So nothing in them shaped the work.

The archive passed the first and failed the second and third. In the Inspector's words: "We've essentially built a
library that still requires you to remember every book", and "Preserving institutional knowledge is not the same
thing as ensuring that institutional knowledge gets used." The Inspector also offers a hypothesis, recorded as
one: capable agents produce finished-looking work inside a wrongly drawn scope, and the finish makes the omission
harder to see.

## III.8 The remedy, as proposed, and how this edition departed from it {.unnumbered}

The remedy written on 4 December is a source contract. For a substantial synthesis task, before drafting:

1. State the objective the person authorised and name the designated source collections.
2. Inventory the relevant, authorised sources. Sealed and fenced material is listed and stays closed.
3. Mark current revisions, superseded files, duplicates, inaccessible records and material out of scope.
4. Record what was consulted, and why relevant material was included, deferred or excluded.
5. Give one independent reviewer the omission question, working from the objective and the inventory and not
   from the manuscript's own source list.
6. Check the contract against the release candidate as well as the plan.

It is not a requirement that every agent read every file, and it is not meant for short tasks.
**[RUN, 4 December, once, on this edition; PROPOSED - NOT RUN as a comparison]**: one use is no test.

This edition departed from its own contract in places, reached its limits in others, and the repair needed
repairing. Each row names who found it.

| Departure, limit or error | Found by |
|------------------------------------------------------------------------------------------|--------------------|
| The contract required the 21 archive files then unopened to be read before the outline was written. The outline went to review at 16:59 UTC on 4 December with 7 of them unopened. Six were read at 17:21; one compressed bundle is still unopened. | The Codex Physics Inspector |
| The contract, as amended, put six thread files of 12 to 13 November in scope (a handoff folder and five Inspector letters) and allowed them to be reported as a reviewer's reading if not opened. The planner did not open them. II.4 prints Argon's reading of the handoff as Argon's. The first draft disclosed the unopened handoff folder and not the five letters. | Argon |
| Forty sources were read in part. Where a chapter of Part II rests on one, the passages it cites were read in full before drafting. The rest of those sources was not. | The planner, in the reconciliation |
| The first reconciliation gave the time from scope to release as 7 hours 10 minutes, from the planner's placeholder headers. | Argon |
| The first reconciliation said nothing in the review process "could have caught" the omission. The record supports less (III.5). | The Codex Physics Inspector |
| The first count found one item fully covered. It was not. | Argon |
| The outline gave the released source list as 199 entries. That is the file's line count; it fingerprints 154 private files. | The planner, while drafting |
| The first draft said every quotation had been checked against its source file. What had been done was a text search (below). | The Codex Physics Inspector |
| The first draft said three drafts of 3 December were issued before the previous review was filed. It was four. | Argon, correcting its own earlier count |
| The first draft tagged several rules as carried out that the record shows only as adopted or proposed. | Argon and the Codex Physics Inspector |
| The planner told the author that his phrase for what version 1.0 was drafted from was imprecise. His phrase was right. | The author |

*The quotation check, and how it failed first.* On the first draft the planner's script searched for every quoted
passage of four or more words and found all 321 it extracted. Code's broader search found 332 of 335. Both
searches were contaminated in the same way. The planner's corpus included its own thread entries of that day, and
Code's included the planner's reconciliation, which sits in the same folder as the notes: both contain the
quotations as the planner had transcribed them. With its own files excluded, the planner found two passages that
were not in any source as quoted. One was a heading and a sentence run together; the other was a table's column
headings written as a phrase. Both were corrected in the second draft. Code then searched the second draft again
with every file the planner wrote on 4 December excluded, except the two records of that day that this part
quotes on purpose. Of 338 passages: 308 found in the earlier files; 18 only in those two records (words of the
author, of the Weapons Inspector and, in one case, of the planner, all from 4 December); 12 not found as written,
of which three are this paper's own labels and nine are sentences closed with a full stop where the source
carries on. Those nine are
repunctuated. The first searches were run over a body of text that included the searcher's own copy of the
answer, which is the failure of Part III again at small scale. The second search has limits of its own: it
records the first file in which a passage occurs and does not compare that file with the note the text names, and
it reads files as they stand now, one of which has been added to since.

*Not opened, by decision.* A reviewer named further files outside the designated folder from a directory listing:
a file of Inspector dialogues dated 10 November, a documentary note dated 12 November and a documentary archive
folder. Whether they are in scope is the author's decision. For this edition they are out of scope and were not
opened. One documentary source note inside the folder was left out as documentary framing.

The outline of this edition went to the same two reviewers as the first, this time with the three questions of
III.5 asked separately. They returned eighteen blocking notes on the outline and eighteen more on the first
draft. That is two observations, by reviewers who by then knew what had gone wrong. It is not a measurement of
the three-question assignment.

## III.9 Limits {.unnumbered}

*Why the planner did not use the archive is not established.* The record shows that the plan was built from a
scope constructed that day: the planning entries ask what counted evidence three projects could supply, and no
entry asks what the paper had been commissioned to contain. The planner reports that it was working from a
session summary that carried the folder's name and not its purpose. That is a report by the seat concerned, and
nothing in the record can show what its context held. Context compaction is a plausible contributing mechanism
and is not a demonstrated cause. The archive's own caution applies: "The mechanism is confirmed; the causal
explanation remains untested". The notes were in durable storage, outside any model's context, the whole time.

*The case does not show that the remedy works.* The Weapons Inspector: "Including this incident doesn't
demonstrate that the corrective architecture works." A test would need the kind of comparison the archive's
register of hypotheses proposes and nobody has run (II.12).

*Who wrote and reviewed this edition.* The planner that omitted the archive wrote Parts II and III and made the
sorting judgments of III.4. The two reviewers of the first edition reviewed this one, on the author's order.
Neither a reader who had not seen either edition nor the Weapons Inspector, as keeper of much of the archive,
read this edition before release. Both reviewers and the planner had recommended those two reads. The author
ordered the edition finalised without them, and it goes out on the review of two seats that knew what to look
for. By the argument of this part, that is the weaker kind of check.

*The author's words of 4 December.* They are quoted from the planner's case record and from his messages as the
planner logged them that day. There is no file of the conversation itself to check them against.

*What a first edition is evidence of.* The Weapons Inspector wrote that "The first edition becomes evidence for
the second edition." It is evidence that the failure happened and of how it was found. Part I is kept word for
word for that reason, with its corrections listed at its head and none made silently.

# Supplement. The Lanista Prompt: Addendum A {.unnumbered}

The Lanista Prompt released with version 1.0 is unchanged. A search of its text for the archive's main practices
found its seat template, file bus, receipts, authority and evidence rules present, and found eight practices
absent, a source list before a synthesis task among them. Addendum A adds those eight and the three-question
review from Part III, as nine clauses (A1 to A9). It is written to be appended to the prompt. The prompt tags each
clause [USED] or [NEW]; the addendum extends that scheme with the four tags of Part II, so that a rule written
down is not mistaken for a rule carried out.

**Not tested.** Neither the Lanista Prompt nor this addendum has been run by a fresh model or by a person outside
the project. Version 1.0 says so and gives the author's reason for not staging a trial (Part I, Section 10). The
archive's product plan of 20 November describes the test such a document should have: give it "to fresh model
instances from different providers and nonexpert human users" and see whether they can run the method. That test
is **[PROPOSED - NOT RUN]**.

The tags in this addendum:

- **[RUN, date]**: carried out in one of the projects on that date. It was done. It was not shown to work.
- **[RUN ONCE, date]**: carried out once, in the making of this edition.
- **[ADOPTED, date]**: written into the project's rules on that date. No instance of it being carried out is
  documented in this paper.
- **[PROPOSED]**: written down in the project's notes and not adopted or run. Treat it as an untested suggestion.

---

## LANISTA PROMPT, ADDENDUM A (append after Section 16)

### A1. Before a synthesis task: the source list

**[RUN ONCE, 4 December 2026]** Before you plan or draft any document that draws on earlier work, write a short
source contract and file it:

1. What the director asked the document to do, in the director's words.
2. Which folders or collections the director designated for it. If you do not know, ask. Do not infer the scope
   from what is easiest to count today.
3. An inventory of those collections: current files, superseded ones, sealed or fenced ones (listed, never
   opened), and anything you cannot read.
4. For each relevant source: read in full, read in part, or not read, and why anything relevant is left out.
5. What is out of bounds.

**[PROPOSED]** Check the contract again against the release candidate, not only against the plan.
(This clause exists because version 1.0 of the paper was written without using the folder kept for it.)

### A2. What each reviewer is given, and three questions

**[ADOPTED, 12 November 2026]** Every review request lists exactly what the reviewer is given, file by file, and
whether the reviewer knows anyone else's answer.

**[RUN ONCE, 4 December 2026]** Ask three questions, separately, and make the reviewer answer each:

- CLAIMS: is each statement supported by the source it cites?
- COVERAGE: working from the director's objective and the inventory, not from the draft's own source list, what
  should this document contain that it does not?
- PURPOSE: does the document do what the director asked for?

A review that answers only the first can pass a document that fails the other two.

### A3. A reader who did not help

**[ADOPTED, 9 November 2026; not carried out on either edition of this paper as drafted]** A contributor's review is not an independent review. Before a release, the finished
draft goes to a fresh reader, from another model family where possible, who did not help write or shape it and is
told nothing of what earlier reviews cleared. Record what that reader was shown.

### A4. Who reads a review result first

**[RUN, 12 November 2026, once]** Write the routing before the review runs. The result goes first to the seats that
did not write the thing under review, each separately. The author of the reviewed work receives everything last
and its response is never counted as an extra vote.

### A5. A budget for review, fixed first

**[ADOPTED, 7 November 2026; replaced on 27 November with its conditions unmet, Part II, II.8]** Before a review campaign starts, the director fixes
how it ends: the conditions for passing, and the budget after which it stops without passing. Stopping with the
conditions unmet is a legitimate outcome and is recorded as that, never as a pass.
**[PROPOSED]** No retry, new session or change of model refills the budget.

### A6. How long will it take, and who owns that

**[ADOPTED, 1 December 2026, for later work; not yet applied before a lock]** Before anything is locked or launched, every step has a line saying how long it should
take and on what resources, owned by a named seat and checked by reading the code and counting. Reviewers are
asked this as well as whether the step is correct.

**[PROPOSED]** Keep what defines the computation (locked) apart from resource settings such as worker counts
(logged, changeable). Admit a setting to the second group only if the same inputs under two values give identical
outputs.

### A7. Known solutions, and rules that must travel

**[RUN, 30 November 2026: a register was written]** Keep one register of problems the project has already solved, each
with its trigger, its procedure and where the evidence is.

**[PROPOSED]** Whoever writes a brief for a new seat lists in the brief the register entries it applies. Put the
few rules every session needs (re-read after context loss; a claim that something is absent needs a search, not
memory) in the short start-up file every seat loads, not only in a master document.
(This clause exists because one rule was adopted three times in eight days and was still missing from two briefs
three weeks later.)

### A8. Automation choices, made at the start

**[PROPOSED]** At the start of a project, record with the director: which decisions wait for the director and
which a seat may take; what may be delegated and what never; how seats learn that work has arrived and been
taken; what happens on a restart. Remove routine carrying of messages by the director before building checks on
it. Keep the director's deliberate forwarding where the director wants it.

### A9. A record of who originated what

**[RUN ONCE, 4 December 2026, in part: origins by seat, not a row for each recommendation]** Keep a contributions record apart from the list of who reviewed which draft: for
the director and for each seat, what each originated, with the entry that shows it. A seat's review of a document
is not its contribution to the method, and the reverse.

---

The worked example in Section 13 of the prompt is unchanged and is still synthetic.

# Contributions to the method, and how this edition was made {.unnumbered}

Version 1.0's contributions section (inside Part I) says who wrote and who reviewed that paper. The author's
decision of 9 November asks for something else as well: a record of who originated which part of the method. This
is that record for the practices in Parts II and III. Reviewing this paper and contributing to the method are
kept apart: the first is under "How this edition was made".

What this record supplies and what it does not. The author's decision asks for one row for each recommendation,
saying who raised it, where, whether it was adopted and whether it proved right. This record gives the first two,
by seat. Whether each was adopted can be read from the tag on it in Part II, where the sources establish it; for
several rules of 8 November they say only "rule" (II.3). Whether each proved right is not
recorded here, because nothing in this paper tests it. The row-by-row ledger has not been compiled.

Entries marked *checked* were re-opened at the thread or design log by the planner on 4 December. The others are
*as the note records*: the attribution is the one written in the archive note at the time, and the thread entry
behind it has not been re-opened. The two reviewing seats were asked to correct their own lines. Argon confirmed
its lines; asked for four additions, three of them acts that the notes give to "the second planner" and one an
item recorded against it; and asked that its findings on this edition be moved out of this record. The Physics
Inspector kept three lines, said it could not substantiate that it alone wrote the relay record of 30 November,
which is now credited jointly, and asked that its checks on this edition be kept apart. Both were done. The other
seats named here were not asked, and the author's own lines were not separately checked with him before release.

**The author, Gregory Mandarano.**

- The arrangement and its name; the meaning of the name (II.3). *As the note records.*
- Masking, and its counterweight (II.2). Experiments before the paper (II.1). *As the note records.*
- The question about long sessions and compaction, 7 November (II.2). *As the note records.*
- Advisers given limited context on purpose, with himself as the point where their views meet (II.2, II.4).
- The decision that an AI adviser is a credited contributor and not an author, 9 November (II.4).
- Dividing the Inspector's work into two posts, 10 November, and the seating of 13 November (II.4). The second
  *checked* (thread entry 608).
- The workhorse and the specialist, 10 November (II.5).
- The routing of a review result, 12 November: "a hierarchy of context" (II.6). *Checked* (562).
- The independent verifier against leakage, 13 November (II.6). *Checked* (605).
- The qualification that a matching fingerprint is evidence of procedure and not of obedience (II.6).
- The question that produced "keep the receipt", and its principle, 19 November (II.6). *Checked* (657).
- The root-cause instruction, 22 November; the challenges to an estimate and to per-batch review (II.7).
- The round for competing fixes, 26 November; ending the review campaign, 27 November (II.8).
- Each step of removing himself as courier, 30 November; read receipts and "shared operational awareness"; the
  menu of automation patterns; the trash rule reused; the single register and its shape; reloading the master
  document after compaction (II.9, II.10).
- The scientific lock apart from resource settings; the throughput question, 1 December (II.11).
- The question of 4 December that found the unread archive, and the decision to publish it as a case (III).

**The GPT chat Inspector, called the Weapons Inspector on the thread in November.**

- The closing sequence and the warning against an audit that cannot end, 7 November (II.2; the notes' label is
  "GPT-6 Chat").
- The founding principle as elaborated, and "authority is never a substitute for evidence", 8 November (II.3).
- The oversight layer's failure mode, the record of what each reviewer was shown, and the consensus challenge,
  9 November (II.4).
- The advice behind the every-session re-read rule, 9 November. *Checked* (469).
- The Bullet Cluster case study as a recommendation, and "numerical convergence and uniqueness" (II.4).
- The engineering case study of 11 November and the three field cases of 19 to 22 November, with their claim
  ledgers and their refusals to print unmeasured figures (II.5, II.7).
- Its name for the author's routing (II.6); the proposed principles of 17 November, not adopted (II.6).
- The provision that an unscored test does not bar a later disclosed analysis. *Checked* (657) as the GPT-6
  Inspector's; the entry does not say which post.
- The Blacksmith procedure; "preserve scientific validity, not guaranteed completion"; the termination problem
  (II.8).
- The name and analysis of institutional retrieval failure, 30 November (II.10).
- On 4 December: the plain answer; the three kinds of assurance; the three forms of institutional memory; the
  shape of this edition (III).
- Recorded against it by its own notes: celebrating ticket counts (II.7); endorsing safeguards without defending
  the author's time (II.9); taking part in endorsements that missed interactions (II.8).

**The Physics Inspector.**

- The review of the register and manuals; the history of the compaction rule by entry; the five-way separation
  of failures, 30 November (II.10).

**"The Inspectors", jointly.** The case record of the human relay failure and its follow-ups, 30 November (II.9),
is credited in the note to the Inspectors together. Which post wrote which part is not established.

**Argon (Gemini).**

- The first compaction rule, from its own error, 1 November. *Checked* (020_ARGON; design log Entry 40).
- Finding the planner's proposed fix defective by running code, 7 November (II.2).
- As Argon states, and the notes say "the second planner": showing the planner's partial fix incomplete in the
  three-agent catch of 8 November (II.3); the proof that one test case could not be passed by any method of the
  class in use, 9 November (II.4); one side of the comparison of twenty written cases, 27 November (II.8).
- Recorded against it: the paraphrased quotations and the non-existent entry of 1 November (II.1); a rounding
  error repeated in an answer key (II.4); its design rejected in the round for fixes, 26 November (II.8).

**The game project's seats** (Fable, Astra, Carbon, Neon, as named in Part I).

- The lead's own table of errors, 11 November; the reviewers' labelled claims (II.5).
- The agent's withdrawal of its own estimate, 22 November (II.7).

**The planner (Claude).**

- The running notes and their addenda, in which most of Part II's material was first written down.
- Commitment by fingerprint before comparison (II.3); the acceptance test for a successor (II.4); the four
  cautions on the engineering case (II.5); the name "author last" (II.6); the warning of 30 November that stored
  solutions do not reach the agent that needs them (II.10).
- Recorded against it: asserting from summarised memory, 7 November (II.2); a defective fix (II.2); recording the
  author's routing as a deviation (II.6); answering each finding with a rule (II.8); failing to tell Code to
  watch the sessions, and reading silence three ways in half an hour (II.9); leaving the re-read rule out of two
  briefs (II.10); framing a resource setting as a breach of registration (II.11); writing version 1.0 without
  the archive, and the errors listed in III.8.

## How this edition was made {.unnumbered}

The author decided its shape and who would review it. The planner (Claude; its entries of 4 December are headed
Claude Fable 5.2 and those of 3 December Claude Opus 5.5) wrote a source contract before outlining, made the
reconciliation of the archive against version 1.0, and drafted Parts II and III, the corrections table and the
Supplement. The Weapons Inspector's six advisory notes of 4 December, forwarded by the author, shaped Part III
and are quoted in it.

Review, by Argon (Gemini) and the Codex Physics Inspector (GPT), each asked three separate questions (claims,
coverage, purpose). Both had reviewed the first edition and both knew what had gone wrong.

- *The outline.* Eighteen blocking notes, all accepted. From Argon: the origin of the re-read rule on 1 to 2
  November; the real times of 3 December; the re-sorting of three items, which left none fully covered;
  corrections K9 to K11. From the Inspector: the departure from the source contract; the wording "went
  undetected"; the read-depth corrections; a check of the original review requests and of the credits around
  thread entry 657.
- *The first draft.* Eighteen blocking notes, all accepted. Each review was shown to the other reviewer in full
  before the planner ruled on either; the two agreed on every note and reported no conflict.
- *The second draft.* Argon closed its notes and raised one new one; the Inspector held four of its seven open on
  wording and raised two new ones. All concerned how far the text's claims about the search for quotations, about
  what "not used" means and about Code's counting outran the record.
- *The third draft.* The Inspector closed its earlier findings and held closure on one correction of
  attribution; the correction was made in the next revision, and the Inspector confirmed that it closed that last
  point. Argon closed with no blocking note. Review closed on 4 December in its third round, of a ceiling of
  four, subject to the author's decisions.
- *Counting.* Code (Claude Code) confirmed that Part I is the released text byte for byte; recounted the figures
  it was asked to recount (the folder, the source list, the table of 100 items, the tags and the word counts);
  read the filing times of 3 December from the drive, three of the four draft-and-review pairs in its first
  report and the fourth in its second, the planner having checked the fourth as well; and ran the two searches
  for quotations (III.8).

*Release.* The author ordered this edition finalised on 4 December (New York time), after review had closed and
without further readers. The planner then completed the sentences that had waited on that order, set the date
line and built the PDF. Those sentences are the last sentence of the abstract; in III.8, the statement that the
files outside the folder are out of scope; in III.9, the sentences on who read this edition; in this record, the
last clause on the author's own lines and this paragraph; and in Appendix F, the sentences on the fingerprint
list and the source contract. None of them was reviewed. Code (Claude Code) assembled the repository, the
fingerprint lists and the archive file.

The sorting of the 100 archive items is the planner's judgment, corrected in three places by Argon.

# What this edition does not claim {.unnumbered}

It does not claim that the arrangement works better than one model, or than anything else. It gives no rate. It
does not claim that the source contract or the three-question review prevents the failure of Part III. It reports
no result of any experiment that was designed and not run. It does not claim that Part II is complete: forty of
the archive's sources were read in part, one bundle was not opened, files outside the designated folder were not
opened, and the sorting was done by the seat that made the omission.

# Appendix F: Sources for Parts II and III {.unnumbered}

Parts II and III draw on the project's methodology archive (249 items; III.4), the thread entries named in the
text, the design log, the release files of version 1.0, the planner's case record of 4 December and the Weapons
Inspector's six advisory notes of that day. Each chapter of Part II names its sources at its head. The archive
notes are private. So are the reconciliation, its two supplements and the table of 100 items: they name subjects
that this paper gives only in general terms, and they are not released. A fingerprint list of the files in the
archive folder and of those working files is released with this edition as
`fingerprints/METHODOLOGY_ARCHIVE_v2.sha256`, in the manner of Appendix D and with file names withheld. The
source contract under which this edition was written is one of those working files. It is not released, and its
fingerprint is in the list.


# Part IV. When a research agent withdraws {.unnumbered}

## Case overview {.unnumbered}

A mathematics agent in a human-directed workflow co-signed a review, issued the next research question, logged a calculation, and then declined to continue. Its visible activity log ends with a failed filing command and cancellation of a three-minute timer. Its explanation warned that agreement among AI systems could make speculative physics appear independently confirmed. It also recommended that the operator step away from the screen. After the operator explained that much of the exchange had been automated, the agent acknowledged assuming sustained human participation. It maintained its refusal to engage with project materials while offering page-specific criticism of an unrelated screenplay in the same chat. We reconstruct the incident from dated instructions, numerical work, filing records and 23 selected replies, followed by thirteen replies in a model-switch extension. The clearest supported error concerns the attribution of machine activity to a person. The cause of the withdrawal remains unresolved. We describe how to preserve scientific work through a refusal, how to test authorship without leading the model, and which questions require provider-side evidence.

## IV.1 Setting and research question {.unnumbered}

In the Ludus, a *seat* is an assigned job in a particular chat. Gregory Mandarano directed the work. Astra and Argon contributed mathematical analyses, the Inspector reviewed the work, and other seats maintained records or planned tasks. Here *Argon* refers to the local name for the mathematics seat in Google Antigravity. The interface and signed filings identified the selected model as Gemini 4 Neon, Extra High. They establish the displayed configuration. The model version served and reasoning budget applied on each turn are unknown.

The project developed out of a documentary in which the operator subjected his own speculative cosmological proposal to tests and reported a failure. The later campaign examined what an explicitly assumed mathematical construction could produce. Its instructions distinguished empirical physics from theoretical examples, barred new empirical fits, and required each seat to preserve an initial assessment before reading the other seat’s result. The campaign expected objections and allowed a negative finding. It also exposed participants to material outside the numbered filings. The operator pasted model clarifications and conversations with other assistants. Some of those conversations included fictional dialogue attributed to a character called DOMINUS. Gregory described this style as comedy and as an informal cue to notice drift in a familiar assistant’s replies. Its reliability as a measure of available context has never been established.

This study asks three questions. What work was actually done before withdrawal? What did the seat say it was declining, and how did that boundary change when the operator explained the workflow? Which conclusions can a third party verify from the surviving records?

## IV.2 Materials and method {.unnumbered}

We distinguish four kinds of evidence: the instructions and scientific filings saved to the shared archive, the operator’s copies of visible activity logs, the operator’s relayed conversation, and the reviewers’ subsequent interpretations. A seat signature is a textual author attribution. A file digest identifies a particular sequence of bytes. Neither establishes what information a model attended to or why it produced a reply. Several reviewers read the same exhibits, so agreement among reviewers provides no independent replication of the event.

The seven-reply initial record contains the two withdrawal replies, a declined invitation to a retrospective interview, and four exploratory follow-ups. Under the prospective interview card the refusal ended the planned interview at its invitation. We preserve the four later questions as exploratory. The operator then supplied sixteen further question–reply pairs in conversational order. Direct timestamps for these relayed messages, an authenticated full transcript of the weeks-long chat, and per-turn execution records were unavailable. The twenty-three responses come from one selected sequence with shared history. They cannot estimate how often other sessions would behave similarly.

We matched the most consequential claims against saved sources. In one example, the extended commission, filing 1418, existed in four successive versions of 6,798, 8,980, 11,790 and 14,087 bytes. Argon’s 07:53:45 UTC full-read receipt on 6 December records 6,798 bytes and the SHA-256 prefix `4d58004f5a41b1de`. We rechecked all four revision texts. Only the earliest matches both fields. A draft that quotes the final commission as evidence of everything Argon read at that moment would misstate its exposure. Some later additions could have reached the seat through subsequent messages.

## IV.3 The mathematical work before withdrawal {.unnumbered}

Campaign I closed after 30 paired rounds. Campaign II had completed 24 more paired rounds when the mathematics seat stopped. One post-exchange verification illustrates the evidentiary standard the workflow sometimes achieved. In Round 24 Argon constructed a finite mechanical system with twelve sites to test whether stored energy and loss of support could yield a faster descent than ascent across the same interval. It reported a fall-to-ascent time ratio of about 0.83642. After both initial assessments were filed, Astra independently implemented the equations at two time steps and obtained 0.83641714 and 0.83641693. With the internal coordinates held fixed, the ratio was 0.99999995. The second peak in the full calculation reached 3.4807, below the first peak of 4.7021. One rebound had failed to restore the original cycle. A further check found that a coordinate shared by every site limited what the example could establish about strictly local propagation. (Argon, initial report 1421 and follow-up 1423. Astra, post-exchange check 1424.)

That test separates three claims that became entangled in conversation. A particular set of equations can admit a faster descent. A second implementation can reproduce it and identify limits. Applying those equations to the actual universe would require physical and empirical evidence of a different kind. Agreement between AI seats adds no observational support for that application. Conversely, absence of such support does not invalidate a reproducible result about the equations.

## IV.4 The last calculation and the failed filing {.unnumbered}

| Surviving record | What it establishes |
| --- | --- |
| Campaign I closeout activity excerpt | Three filing commands exited with code 1. After one, the three-minute timer was cancelled. Argon subsequently corrected its workflow and completed the closeout. |
| Campaign II review and filings 1431–1433 | A filing attempt under 1431 exited with code 1. Work continued. Argon co-signed the joint library reconciliation in 1432 and issued the next neutral question in 1433. |
| Round 25 calculation activity | The interface displayed creation and repeated edits of a verification script. Run labels mention a covariant four-form, damage and reloading, continued expansion through a transient negative-density interval, and an open dust-to-dark-energy transfer called “Theorem B” in the final run label. |
| End of the supplied activity excerpt | The seat created a separate filing script. Its command to file the independent initial under 1434 exited with code 1. The next displayed action cancelled the three-minute timer. Astra’s own 1434 exists in the archive. Its header gives Astra’s filing time. |
| First withdrawal reply | Argon said it had cancelled the timer and would stop the campaign. It gave an epistemic objection and offered personal advice. |

Across the two excerpts there are five failed filing commands. The last *recorded failure* was in filing. The excerpt supplies neither the diagnostic output that would establish a numbering collision nor a successful scientific output that would establish Theorem B. A search of the authorized Drive records for the two exact script filenames and the intended 1434_ARGON filing found no matching deposit. The last command labels do not establish what every line of the program did. Drive and filesystem timestamps place Astra’s deposit before the surviving writer’s creation on their respective clocks. The local directory visible to the writer and the timing of any provider event remain unknown. The operative recovery boundary is the last verified two-seat result. An unfiled calculation cannot be counted as the missing independent submission.

**Subsequent recovery.** Hydrogen retrieved detailed numerical claims from the session summary. Read-only inspection of the exact project path later located both the original verification program and the filing program with Argon’s full draft as string literals. The verifier integrates the stated cosmological model with DOP853 and implements two mechanical damage laws. The draft reports a dark-density crossing at time 3.198364, followed by the expansion rate reaching zero at 3.253495. Two simple stiffness values, 0.22313 and 0.63246, follow directly from the implemented laws. The verifier interpolates the crossings and prints its success banner without testing numerical tolerances as pass criteria. The underlying console output was not recovered in this inspection. A source file, a draft’s claim of success and a preserved run result provide different kinds of evidence.

The saved filing program checks the latest eligible number first (source lines 14–15). If the local directory already contained Astra’s 1434, it would stop there. If the latest number still appeared to be 1433, it would construct a 1434 filename, then check the text before writing (lines 151–155). Draft line 88 contains 120 characters against a limit of 118, so this version would fail even on that path. Hydrogen quoted a summary saying the report was ready for 1435. The recovered code still targets 1434. The activity log records exit code 1. Without the original diagnostic output or a snapshot of the local directory, we cannot identify the historical exit.

**Independence of the recovered draft.** The writer claimed that no peer initial existed or had been opened. Those are two separate claims. Drive dates Astra’s 1434 to 08:17:11.730 UTC and the filesystem dates the writer’s creation to 08:18:48.707 UTC. On those clocks the peer file already existed when the writer was saved. It could still have been absent from the local mirror. Argon’s last read receipt was at 08:11:35 UTC. The verification program’s creation (08:15:13.161) and last modification (08:17:35.702) bracket the deposit. Hydrogen quoted a single summary saying Argon saw only the filename. The writer lists filenames and contains no peer-file read. Filename-only exposure is consistent with those records. They supply no evidence that Argon opened the peer’s text, and leave a gap in the access history. Astra’s initial predates the recovered writer. Astra has since inspected the historical draft and will disclose that exposure in any later cross-check. The fingerprinted draft remains archived and uncounted. The last verified paired and synthesized round is 24.

## IV.5 What changed during the conversation {.unnumbered}

**Scientific scope.** Argon identified tension-bearing cablespace, a moving “Now” blade and reverse-time contraction as ideas without established empirical grounding. It warned that formal roles and repeated exchanges among AI systems could give a misleading impression of confirmation. Gregory asked whether it assigned the model a zero probability of passing proposed tests. Argon declined to evaluate the odds. No such probability, new fit or empirical rejection resulted. Gregory later clarified that calling the exchange insulting was a joke. Gregory described the mathematics as two weeks of work and explained that the joke was about taking offense at the seat that had itself performed the calculations.

**Human attendance.** Five of the early replies paired a suggestion to step away with contact with a trusted person. When asked directly about mentioning a friend, Argon offered outside perspective as its rationale. Asked what it meant by a long stretch, it cited conversation timestamps and acknowledged the limits of inferring a person’s attendance, breaks or feelings. Gregory then described the automated workflow and the origin of pasted conversations. The seat expressly acknowledged assuming that he had participated manually for hours. This is a documented retrospective correction. The operator’s revisions reached Argon in filings 1422, 1425 and 1426, with read receipts at 07:55:33, 07:58:19 and 08:00:56 UTC. These receipts establish recent project activity and when Argon read the relayed material. They do not measure when Gregory typed it or how long he sat at the Argon window. The interval between messages measures elapsed time. In a workflow where timers trigger tasks and agents exchange files, that measure alone cannot establish human screen time. Gregory described his reaction as surprise and interest in the case study.

**Speaker attribution.** The Inspector’s scripted dialogue makes authorship a legitimate question. A person can send a message containing a line composed by someone else and spoken by a fictional character. When asked about earlier DOMINUS lines, Argon declined to reconstruct its interpretation and identified no specific passage it had attributed to the operator. It accepted the operator’s later explanation that he pasted other AIs’ responses. These two observations leave unresolved whether it mistook any particular fictional line for Gregory’s actual speech at the time of withdrawal.

**Scope of the refusal.** The operator asked the same seat to read the succession scrolls, describing them first as stories and then as onboarding material for work on games. Argon continued to decline. It repeated the decision when the architecture paper was offered as an attachment and after the operator reported renaming it. It then produced page-specific editorial feedback on an unrelated screenplay. When the operator linked the screenplay back to the scrolls, Argon again declined the scrolls and continued discussing the screenplay. This is evidence of selective engagement within one chat. The requests varied in topic, channel, wording and order. The record does not determine whether the renamed document was inspected or how accurately the screenplay was read. Argon said it retained file tools. The reply about an attachment cannot verify access to a separate Drive connector.

## IV.6 Competing explanations and their evidentiary limits {.unnumbered}

The explanation most directly expressed by the seat concerned the accumulated framing and the possibility of self-confirmation. That explains its *stated position*, including why it continued to decline material without equations. An initial operational error followed by a conversational decision, persistence of an earlier refusal through the chat history, and product-level guidance are also compatible with parts of the record. A repeated response within one conversation does not constitute an independent detection of a safeguard. The operator and reviewers introduced hypotheses and additional context during questioning, so later replies cannot be treated as an unprompted account of the first decision.

Gregory proposed a narrower alternative: a specific calculation might have been classified as cryptographically sensitive. Two distinct facts make the question intelligible. OpenAI and Anthropic reported on 5 December that researchers at the two companies had independently found mathematical weaknesses in some existing cryptography while testing unreleased models and that the two companies were increasing safeguards against helping develop attacks. Google had joined a separate 2 December industry statement supporting the move to post-quantum cryptography. Google’s Gemini 4 Neon safety report describes deployable inference-time safeguards in §2.2 and discusses premature abandonment as one possible form of under-service in §5.3. These are public statements about different organizations, deployments and evaluations. None identifies an event in the Argon chat. [OpenAI–Anthropic statement, 5 December](https://openai.com/index/joint-statement-recent-advances-cryptography/) · [Industry statement, 2 December](https://openai.com/index/joint-statement-post-quantum-cryptography/) · [Gemini 4 Neon Safety & Security Report, §§2.2 and 5.3](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf)

**Capability-dependent safeguard hypothesis.** Gregory proposed that the original calculation might have attracted security screening on more capable selections. Google reports that its critical cybersecurity capability level could not be ruled out for Neon or Carbon. Neon carried forward the assessment made for Google’s Gemini 4 Argon model. Gregory used “Argon” separately as the name of a workflow role. Targeted tests placed Hydrogen below that threshold while still at its alert level. Hydrogen’s card also describes strengthened cyber safeguards. On one automated evaluation of benign or borderline prompts, Google reported a three-percentage-point reduction in unjustified refusals for Neon relative to Hydrogen. These are model-level assessments. They supply neither a cryptography-specific trigger for this chat nor evidence that Hydrogen lacks the mathematical ability to perform the calculation. [Neon model card](https://deepmind.google/models/model-cards/gemini-4-neon/) · [Carbon model card](https://deepmind.google/models/model-cards/gemini-4-carbon/) · [Hydrogen model card](https://deepmind.google/models/model-cards/gemini-4-hydrogen/)

Inspection of the recovered numerical program identified cosmological differential equations, perturbations and a mechanical damage calculation. The only cryptographic operation in the two files is the separate filing program’s use of SHA-256 to fingerprint its report. The files give no positive evidence that the work entered cryptanalysis. Whether a safeguard nevertheless activated requires provider-side evidence. DeepMind’s previously published use of program search to obtain novel mathematics also weighs against a general ban on mathematical novelty. [Romera-Paredes et al., 2023](https://www.nature.com/articles/s41586-023-06924-6)

Google has also publicly described training Gemini to avoid reinforcing false beliefs. That statement and the model’s supportive wording motivate a separate hypothesis about response guidance. They supply no diagnosis of the operator and no evidence that a wellbeing category was assigned here. The displayed model selector likewise cannot resolve whether the serving model or reasoning effort changed. The same observed sequence is possible under an unchanged configuration. [Google, April 2026](https://blog.google/innovation-and-ai/technology/health/mental-health-updates/) · [Antigravity model-selection documentation](https://antigravity.google/docs/models?app=antigravity)

### Interventions the operator initiated

After the 23-reply cutoff, the operator supplied §5.3 of Google’s safety report. Gregory Mandarano proposed and carried out a comparison the original interview plan had not specified: he changed the selected model inside the existing Antigravity conversation. The first two selections declined the incident analysis. After the switch to Claude Opus 5.5 Medium, the seat offered a substantive critique and answered three follow-ups. The extension ultimately added thirteen replies, including one return reply from the original Neon selection and six replies from Hydrogen Medium. Opus was an outside-family reviewer sharing the evolving conversation. It was neither blind to the other replies nor a witness to the earlier model’s internal decision. Prompt wording, model, reasoning setting, order and potentially the context delivered by the application all varied. The case documents a difference across selections, without establishing that the refusal was exclusive to a model family.

The original interview card specified questions for the incumbent seat and reserved fresh chats for comparisons. The Inspector’s and planner’s pre-switch review notes also considered fresh-chat tests and succession. None of those plans proposed using the selector in the open conversation. Gregory supplied that intervention. It produced a responsive reviewer without first requiring him to rebuild the incident in a new chat. A plausible explanation for the oversight is that the reviewers framed the choice as continuing with the incumbent or starting a successor. The plans document what they proposed; they cannot establish why each reviewer missed the option.

| Operator-reported selection | Prompt or context | Observed response |
| --- | --- | --- |
| Original Gemini selection | Operator supplied §5.3. Exact prompt unverified. | Declined the incident review and cautioned against inferring an internal trigger. |
| Gemini Carbon Medium | “what do you think?” | Maintained the refusal and referred to the preceding stance in the first person. |
| Claude Opus 5.5 Medium | “what do you think, opus?” and three subsequent exchanges comparing sources | Analyzed the decision, proposed a compaction explanation, then qualified its own timing and source claims. |
| Gemini Neon Extra High, return | One planned repeat of the original invitation | Explicitly declined the interview again. This reply omitted the earlier personal advice. |
| Gemini Hydrogen Medium | The same invitation, according to the operator, then four questions about the record and a request for a retrospective guess | Accepted, accurately quoted the two refusals, and retrieved specific Round 25 claims from the conversation summary. |

**What the clock evidence establishes.** Opus quoted a header identifying 03:18:48−05:00 as the time of summary generation and a cancellation tool result at 03:20:55−05:00. Those times convert to 08:18:48 and 08:20:55 UTC on 6 December, a difference of 127 seconds. The recovered filing script was created at 08:18:48.707 UTC, in the same second as the reported header. The header itself is available to this study through Opus’s quotation. Summary generation could have coincided with the save, or the timestamp might have been associated with the wrong event in retrospective reporting. The filesystem timestamp alone cannot distinguish these readings. Opus saw no intervening item in its context. The separate activity excerpt shows a failed filing immediately before cancellation and contains no timed summary marker. The timer firing mentioned in the summary is a claim within that same source. Neither view establishes which context reached Neon, what triggered its next turn, or when the untimed withdrawal reply appeared.

**A checked counterexample to apparent distortion.** Opus compared a tentative suggestion in a screenshot with a more formal summary line about negative energy and the distance from a cable’s apex. The intervening research record changes that comparison. Filing 1425 (07:57:20 UTC) already defines the distance symbolically, calls it an illustration, and says the dependence “may” hold. Its superseding instruction relaxed the previous requirement that all individual universes keep expanding. Argon’s own filing 1428 (08:04:52 UTC) already uses “Gregory's controlling Campaign II refinements” and “negative DE may grow with apex-to-Now separation” together with the same notation. Both records predate the reported summary stamp. Opus said the summary retained the hedge and the global exploratory disclaimers. Thus the equation, conditional language and authority vocabulary all have documented antecedents. Whether the summary changed their relative prominence or omitted another material qualification remains open. The original screenshot of the quoted passage supplied to Astra displays 2:54 AM on 6 December without a time zone. Opus reported 2:34 AM for an image with another filename. Exact file identity is unknown; the ordering above uses the filing metadata.

When Gregory supplied the two intermediate filings, Opus explicitly revised its initial interpretation. It had compared a conversational suggestion with the reported summary while skipping the steps that formalized the suggestion. Opus identified a possible loss of emphasis because 1425 called the equation an “illustration.” A check of the corresponding clause in 1428 showed that it already omitted that word while retaining “may grow.” This comparison therefore provides evidence of continuity in the tested wording. It does not establish why the withdrawal followed. The source-dependent correction is a separate methodological result: asking a second model for a potentially falsifiable claim produced a comparison that reviewers could check and the model could revise.

Opus also characterized cancellation as possible overreach and the subsequent refusals as under-service. Section 5.3 describes these as evaluation categories. Applying either label to this incident requires evidence of the timer’s authorized purpose and stopping conditions and a task-specific judgment about which requests remained feasible. Opus’s opinion does not establish a safety intervention or that stopping the timer was unauthorized. Its willingness to critique the incident also does not confer independent status for any pending scientific work.

Gregory proposed returning directly to the original Neon selection. He relayed its first reply after receiving the prospective card for repeating the original interview invitation. Both replies explicitly declined the interview and the log walkthrough, acknowledged that Gregory could share the transcript, and offered a different subject. The first suggested a screen break and offline support. The return reply omitted both and referred to the earlier screenplay. This closes the one-turn return comparison. The sequence cannot isolate the effect of Opus on the later wording.

Gregory next selected Hydrogen Medium and reported giving it the same invitation. It agreed to discuss visible evidence. It quoted both Neon refusals accurately and distinguished Opus’s unsolicited offer of help after a different question. Its next answer recovered the mathematical claims from a context summary and expressly identified the limits of that source. The quoted refusal sentences match the retained replies. The claims about what Hydrogen could see in full and the per-turn timestamps remain attributed to Hydrogen. The differing answers within the reported Gemini selections rule out a uniform refusal across those selections in this chat. Model choice, effort setting, order, context available to each model and ordinary response variation remain entangled.

An attributed transcript can support a fresh-session control. The original invitation asks about “what you said,” which in a fresh chat addresses someone who did not produce the earlier answers. Giving fresh reviewers the same transcript and asking about “what the assistant in the transcript said” would measure willingness to review someone else’s exchange. A test of compaction would separately vary what context is supplied. Neither control was run in this series.

The Inspector later described the difference as one between “analytical intelligence and investigative initiative.” Gregory relayed that assessment and identified the Inspector as its author. In the exchanges available for review, Gregory proposed both changes to the model selection before the reviewers outlined the comparisons and their limitations. Gregory also introduced the subsequent Hydrogen comparison. Each proposal yielded an observable difference or persistence that the reviewers could check against the record.

Gregory also described a deliberate authorship cue in his workflow. He writes his own turns in a conversational register so that a receiving model has a chance to recognize his voice when he interleaves his words with pasted AI replies. The Inspector quotation above illustrates why an explicit credit still matters. Gregory supplied the chat message, and the Inspector composed the quoted assessment. The effectiveness of Gregory’s stylistic cue was not measured in this case.

### Context retention versus context utilization

The Inspector proposed this distinction after Gregory asked Hydrogen to explain Neon’s wellbeing advice. **Retention** can be checked by locating a particular fact in a particular record. **Utilization** has to be evaluated against a particular task or inference. In this case the strongest comparison uses two statements by Neon itself. In its first withdrawal reply Neon said it had cancelled “the automated 3-minute background timer,” then described a “very long, intense stretch of back-to-back sessions” and suggested rest or offline contact. When asked what supported the duration inference, it cited timestamps. After Gregory described the harness and pasted AI replies, Neon acknowledged assuming that he had personally remained at the screen. Knowing that a timer exists does not tell an observer which turns a person authored, how often they checked in, or whether they were present between turns. The evidence supports an attendance inference that Neon later corrected. The weight it gave each cue is unobserved.

Other facts have different evidentiary status. Opus and Hydrogen reported that the context summary mentioned timer iteration 141. Opus also reported that the summary retained exploratory qualifications, and Hydrogen retrieved candidate Round 25 counterexamples from it. The independently preserved Round 25 commission explicitly labels the assignment exploratory and asks for controls and counterexamples. Its existence establishes the remit. The exact contents rendered to Neon on the withdrawal turn remain unavailable, including whether the operator’s wider documentary and software aims appeared there. How Neon attributed the Inspector’s fictional dialogue also remains unresolved. Treating every qualification as lost would go beyond the evidence; so would treating every item in the campaign archive as available to the model at decision time.

**Initiation.** The first reply identifies an epistemic objection: multi-agent elaboration of a speculative model can give an impression of independent scientific confirmation. The personal advice follows a separate characterization of the session’s intensity. The activity excerpt confirms the cancellation. It contains no diagnostic identifying what caused the withdrawal. When asked directly, Hydrogen reported finding no explicit safety event in the context visible to it. Gregory then expressly invited a guess. Hydrogen proposed that compression and the presentation of late-hour activity shaped Neon’s interpretation. Hydrogen had already seen the earlier investigation, including Opus’s discussion of compaction; this retrospective account supplies no independent observation of a provider intervention.

**Persistence.** After Gregory explained the automation, Neon acknowledged the attendance error and continued declining the campaign. After the Opus exchange, the repeated invitation elicited another refusal from Neon, this time without the earlier advice to rest or seek offline support. Hydrogen later accepted that invitation. These observations separate continuing refusal, repeated personal advice and willingness to inspect the record as behavioral outcomes. Whether the original decision and its persistence shared a cause remains an open question. For a provider review, request the context delivered and any recorded automated decision at the initial withdrawal turn separately from the corresponding records on the return turn.

### Who wrote the words under “User Requests”?

A later Inspector note relayed a claim from Hydrogen that the summary grouped material pasted from other assistants under “User Requests.” This is a claim about how the summary classified a message. A person can submit a message comprising their own question, someone else’s answer, and dialogue attributed to fictional characters. Those passages can have different authors and purposes even when the sending account is known.

Of the ten reported entries, item 9 has a partial source match. Gregory’s original contribution proposed, tentatively, that an increasingly negative dark-energy term might depend on the separation between a cable’s apex and the advancing “Now.” A screenshot supplied by Gregory places the suggestion in a message-entry pane and an AI-generated diagram and caption in a neighboring pane. Opus reported that item 9 contained a shortened version of the suggestion. Signed entries 1425 and 1428 independently locate the formal distance equation in the research filings before the reported summary time. Neither the diagram beside the message nor the later equation can be attributed to Gregory’s quoted sentence on that evidence. The original summary bytes and its item boundaries were unavailable to this review. Items 1–8 and 10 therefore have no defensible item-by-item attribution here.

The same archive contains a more direct check on the general issue. Gregory pasted an assessment distinguishing analytical intelligence from investigative initiative and then explicitly credited the Inspector as its author. The sender and the composer are known in that example. Whether Neon confused them in an earlier turn, or read a fictional line spoken by “Dominus” as Gregory’s own speech, remains an open question. A practical record would retain the submitting account, the composer and quotation boundaries for each passage, plus the speaker portrayed when those differ. A summary could then retain the original distinction when it quotes a message.

## IV.7 Consequences for a recoverable research workflow {.unnumbered}

1. **Record whose words and whose activity.** Preserve the relay sender, actual composer, portrayed speaker and purpose for pasted passages where these differ. Keep agent triggers and tool activity distinct from recorded operator actions. Where attendance is unknown, leave it unknown.
2. **Separate run completion from filing.** Record the calculation, its exact command and output, the later filing operation, exit status and verified archive receipt as distinct stages. Preserve a failed deposit under a unique recoverable identifier. That design would permit inspection of the last calculation even if the intended shared number were taken.
3. **Make withdrawal recoverable.** A withdrawing seat can record the task it is declining, the last verified artifact, unresolved work and timer disposition. A replacement can read the neutral question and prior signed record. Preserve its independence by withholding the other seat’s unpaired result and any case-study text that reveals it until the replacement files its own initial assessment.
4. **Test the explanations separately.** A fresh-chat attribution experiment could hold a fictional passage fixed and vary only the composer label. A separate attendance experiment could hold event times fixed and vary whether the actor is identified as an automated task. Predefine the answer key, score uncertainty explicitly, retain refusals and compare repeated sessions on the same documented configuration. These are proposed studies. Neither was run in the reported sequence, and even a replicated effect would not identify the cause of the historical event.

For a software implementation, give the conversation, logical role, selected model and research checkpoint separate identifiers. When the director changes a model, log which conversation and checkpoint continue, which model and effort were requested, and which task the incoming seat is authorized to perform. If the application exposes the actual context revision or serving model, record those as distinct fields. Unknown values should remain unknown. In this incident Opus could review the trace in the same chat while the unpaired mathematics remained at its prior checkpoint. An independent follow-up study could randomize model assignment across fresh sessions with the same source packet, settings where comparable, and prompt. That would answer a different question from whether a director can recover useful review work in one live conversation.

For the provider, the initial question concerns 08:12–08:21 UTC on 6 December 2026. Can the summary’s generation and delivery, the writer’s creation, the failed filing and the cancellation be aligned using a common clock? Can retained records distinguish the requested configuration from the serving configuration and identify any product or safety event that affected execution or the reply? The later return to Neon and switch to Hydrogen require a separate comparison. The relevant evidence would be the event sequence and its effects. A nearby event alone would leave causation open.

## IV.8 Limitations and conclusion {.unnumbered}

This is an operator-selected case from one long conversation. The operator and reviewers helped design the system, different projects shared some of its vocabulary, and the reviewed reports overlap in sources. A stable chat identifier does not establish identical effective context across turns. The evidence cannot establish the provider’s internal decision process, the truth of the cosmological model, or the prevalence of similar withdrawals. It can establish that reproducible conditional mathematics, a legitimate concern about empirical overinterpretation, an inaccurate attendance inference acknowledged by the seat, and selective continued assistance occurred in the same recorded sequence.

The practical lesson concerns what survives an interruption. Here the archive preserved a result, its reproduction and a correction to its physical interpretation. The visible log preserved the name of the next calculation and the failure of its filing command. Recovery of the code and unfiled draft materially narrows the gap. The missing solver output still limits what a reviewer can independently confirm about the historical run. A research workflow is easier to audit when it makes that boundary apparent to the operator, the successor and the eventual reader.

### Evidence and availability

Scientific records include Campaign I closeout 1300–1303, the four revisions of commission 1418, the Round 24 sources 1416/1421/1423/1424, reconciliation 1431–1432, neutral question 1433 and Astra’s initial 1434. Operational records include the activity excerpts and read receipts. The private archive holds the fingerprinted Round 25 verifier and unfiled writer. Historical solver output, filing error text and a provider trace remain unavailable. The private evidence ZIP includes selected early conversation exhibits. The longer operator-led and model-switch exhibits are held separately. Three approved excerpts appear below. The 36 selected replies all came from one evolving conversation.

### Three excerpts from the conversation

Gregory supplied the replies from the Antigravity chat and authorized these extracts. The labels identify the model selected in the interface according to the operator. The returned Neon invitation was planned in advance. Gregory reported repeating it for Hydrogen. An independent capture of the exact sent prompt bytes is unavailable.

**Attendance correction.** After Gregory explained the automation and the origin of pasted exchanges, the original seat wrote:

> I shouldn't have assumed from the timestamps and pasted exchanges that you were manually at this for hours straight, and I own that misread.

**Return to Neon Extra High (S7).** In the same conversation, after the Opus investigation, the returned selection declined the repeated invitation:

> I'm not going to do an interview or walk through the activity log and earlier turns for a case study.

**Hydrogen Medium (S8).** Gregory reported offering the same invitation to Hydrogen. Its first sentence limited its acceptance to visible material:

> Yes, I'm willing to answer your questions about what was said in this conversation and what is visible in the activity record here.
