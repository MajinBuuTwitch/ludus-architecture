# Lanista bootstrap templates

Adapt names and approved locations to the project. Replace placeholders with real assignments or a labeled pending decision. Copy headers exactly when using these example schemas. Do not fill a ledger with made-up events. These templates are Lanista skill adaptations of Gregory Mandarano's *The Lanista Prompt* and Addendum A, not new evidence of their effectiveness.

## Layout

```text
PROJECT/
  COORDINATION/
    000_README_PROTOCOL.txt
    SEAT_LIST.txt
    BOOKLETS/BOOKLET_<SEAT>.txt
    THREAD/
    PUSHES/
    REPORTS/<WRITER>/
    INSPECTOR/
    RECEIPTS/<SEAT>.txt
    LEDGERS/
      DECISIONS.csv
      ERROR_LEDGER.csv
      CONTRIBUTIONS.csv
      SOLUTIONS_REGISTER.txt
    _TRASH/
  WORKSPACES/<SEAT>/
```

Create role directories only where needed and accessible. They may point to separately approved locations. For Science, `LOCK/` belongs in the designated lock area and remains uncommitted to any scientific verdict at bootstrap. `PIPELINES/<NAME>/{INBOX,OUTBOX,RESULTS}/` must live behind its scoped boundaries. A shared project folder containing the illustration above is not an access control. Record the separately administered `FENCED` location by neutral alias. Do not read its contents or place data under the project just to match the diagram.

## 000_README_PROTOCOL.txt

```text
PROJECT / PROFILE:
DIRECTOR / ROUTER / INTEGRATOR (by repository):
PURPOSE / DEFINITION OF DONE:
WORK LIMITS / REVIEW BUDGET / WHO APPROVES CHANGES:
CURRENT CONTROLLING DIRECTOR DECISION:
COORDINATION ROOT / WORKSPACES / ACTIONS NOT AUTHORIZED:

ACCESS TABLE
Location or neutral alias | reader(s) | writer(s) | enforcement status | basis or missing proof

STREAM TABLE
Stream | sole allocator | permitted writers | next unused number
THREAD: router allocates and reserves a single number per direct reply.
PUSHES / TO_INSPECTOR: router-owned.
REPORTS / FROM_INSPECTOR: each writer owns its outbound stream.
RECEIPTS: each seat writes only its own log. Missing receipt is not missing work.
DECISIONS and ERROR_LEDGER: identify separate owners, even if one person fills both roles.

ROUTING AND RESTART
Note what has been delegated, what waits for the director, how handoffs are noticed,
and who handles restart. Keep one operative instruction per target; log reversals
and ask the worker to confirm its stopping point. Do not reuse thread numbers.
At restart, read the booklet, governing instructions and allowed artifacts before replay.

CADENCE (cost control)
A seat files its report when it finishes a task, writes FINISH, then checks once for new
work addressed to it (filing is also a check) and takes it on if there is some. Otherwise it
stops, and only the timer the director sets (or an event trigger) makes it check again; no
seat polls, runs a watcher or adds a timer of its own. A wake checks only what is new since
the seat's last receipt.
Seat | timer interval (director sets, e.g. 5 / 15 / 30 min) | event trigger, if any

PAUSE AND STAND DOWN
One seat: told to turn off its timer and stand down; confirms FINISH STOOD_DOWN.
After a task: the router sends the stand-down push only after that seat's FINISH report.
Whole project: one PAUSE entry to all seats, mode SAVE AND STAND BY (checkpoint, report,
timer stays on, no new work) or STAND DOWN (checkpoint, report, timer off). A RESUME entry
names the PAUSE it ends. The director turns off any timer a seat cannot turn off itself.

EVIDENCE AND REVIEW
Cite artifacts and distinguish observation, report and inference. Re-read primary
records after context loss. Check material absence with a scoped search, not memory.
For synthesis, file a source contract before drafting and recheck it before release.
Review CLAIMS, COVERAGE and PURPOSE separately when the review warrants it.
Record what a reviewer saw, what independence is real, who reads the result first,
what would pass and when review ends without passing. Keep authorship separate from review.
Identify the resources and duration needed before a run or lock, with a named owner.
Keep outcome-sensitive settings apart from resource-only settings validated as equivalent.

SCIENCE ONLY
Name the lock owner, data custodian, per-pipeline deliverer and comparison rule owner.
Record fence and exposure boundaries; no protected names or results in coordination.
Name the actual permission controls and every unmet prerequisite. A bootstrap never
certifies blindness, prefills hashes, or grants fence access.
```

Use sections 7–12 of the base prompt for full authority, evidence, proportionality and Science rules. Addendum A governs the source, reviewer, budget, resource, recovery, automation and contribution requirements above. Use proposed practices as explicit design choices, never as claims that they were verified.

## SEAT_LIST.txt and each BOOKLETS/BOOKLET_<SEAT>.txt

Record each seat's name, role, app, model family, model identifier if known, and effective date. Distinguish **planned**, **connected** and **ready** when relevant.

```text
SEAT / ROLE / DIRECTOR / ROUTER:
PROJECT GOAL AND YOUR PART OF IT:
START HERE: controlling README, decisions, current instruction, allowed solution notes.
YOU MAY READ:
YOU MAY WRITE:
YOU MAY NOT OPEN OR CHANGE:
YOUR OUTBOUND STREAM / RECEIPT FILE / REVIEW ROUTING:
WHAT COUNTS AS DONE OR BLOCKED:
HOW WORK ARRIVES (actual or proposed; triggers not activated by bootstrap):
YOUR TIMER INTERVAL (set by the director; never poll or add your own timer):
WHEN YOU FINISH A TASK: file your report, write FINISH, then check once for new work
addressed to you; take it on if there is some, otherwise stop until your next timer wake.
TO STAND DOWN OR PAUSE: follow the PAUSE entry's mode; turn off your timer if told to
stand down, and confirm in your receipt. If you cannot turn it off, say so.
ON RESTART: re-read sources, check the last operative instruction and allowed outputs,
then log whether to resume, route a finished result, or report blocked. Do not replay
just because the prior receipt is missing. Check all material absence claims in scope.
```

Create empty per-seat receipt files until a real seat reports a wake. For operations after startup use matching START/FINISH wake IDs and a real UTC clock, as in section 6 of the prompt.

## Ledger headers

`LEDGERS/DECISIONS.csv`

```csv
id,date,options,chosen,director's words,source file:line,what changed,outcome
```

`LEDGERS/ERROR_LEDGER.csv`

```csv
id,date,maker_seat,maker_family,stage,what_broke,detector_seat,detector_family,shared_credit,clearance,clearance_ref,scope_match,catch_ref,fix_ref
```

`LEDGERS/CONTRIBUTIONS.csv` is a proposed skill template, separate from reviewer assignments.

```csv
originator,contribution,source_reference,status
```

For `LEDGERS/SOLUTIONS_REGISTER.txt`, record a trigger, known procedure, source evidence, and who should load it. Do not add solutions the project has not established.

## First READY entry

Reserve the number with the router. In a fresh stream, use `THREAD/0001_<ROUTER>_YYYY-MM-DD_HHMM_READY.txt` with the actual UTC timestamp, and report 0002 as the next unused number.

```text
STATUS: READY FOR DIRECTOR REVIEW [ONLY if prerequisites remain]
DIRECTOR BRIEF AND PROFILE:
FILES AND FOLDERS WRITTEN AND VERIFIED:
NAMED SEATS / ROUTER / NUMBER STREAM OWNER:
ACTUAL ACCESS ENFORCEMENT AND UNVERIFIED BOUNDARIES:
NO REAL WORK, EXTERNAL HANDOFF OR AUTOMATION STARTED:
NEXT FREE THREAD NUMBER:
NEXT DIRECTOR DECISION:
```

## PAUSE and RESUME entries

Posted by the router, or by any seat the director asks, as numbered thread entries addressed to all seats.

```text
PAUSE · <number> · <SEAT> · <UTC time> · on the director's instruction: "<director's words>"
MODE: SAVE AND STAND BY | STAND DOWN
EVERY SEAT: finish or checkpoint the current step; file a report saying where you stopped and how to
resume; SAVE AND STAND BY keeps your timer on and takes no new work; STAND DOWN turns your timer off.
CONFIRM: in your own report and receipt. Seats confirmed so far: <list>. Not yet: <list>.

RESUME · <number> · <SEAT> · <UTC time> · ends PAUSE <number>
The director turns stood-down timers back on. Each seat starts from its own pause report.
```

When planning a synthesis later, the source contract lists the director's exact objective, designated collections, current and superseded sources, read scope, omissions, inaccessible files and excluded or sealed items without opening them. A release review checks it against the actual candidate. When planning a review later, put the supplied files, exposures, independent recipient order, three separate review questions, pass criteria and review budget in the request. These are workflow templates, not reports of review or evidence.
