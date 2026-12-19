---
name: lanista
description: Bootstrap a human-directed, multi-model Ludus from a new project brief. Use when the user asks to start a Ludus, run the Lanista setup, choose its Everyday or Science profile, or generate its first coordination files, seat booklets and READY handoff. Do not use for routine project work or to migrate an active project without a separate request.
---

# Lanista — Start a Ludus

Turn a project brief into one usable, inspectable coordination pack. End at READY before any operational seat starts work. Keep the published methodology separate from the project's decisions.

## 1. Get the scope

Use facts already provided. Ask for missing material inputs together:

- Project goal, definition of done, director, and time or spending bounds.
- Profile. Recommend **Everyday** for software, games, writing and ordinary work. Use **Science** for a test with rules fixed before deciding data or results are seen. Do not silently downgrade a Science request.
- Approved coordination location, separate workspaces and their actual access controls. For Science, identify the fence location and pipeline boundaries without reading, copying or indexing fenced contents.
- Available tools, model families and named roles. Name a router, one integrator per repo when relevant, and reviewers who did not author the work they review. In small projects the director can route. Note actual trigger capabilities and the director's decisions about delegation, wake routing and restart. Ask the director which timer interval each seat should get (for example 5 minutes for the router, 15 for active builders, 30 for reviewers). Do not infer that a seat has access or that a timer is already active.

A request for planning alone produces a plan. If writes are authorized and scope is clear, create the pack in the approved destination. Do not overwrite an existing protocol, gate, numbered stream or live workspace. When the requested destination is already an active Ludus, check its controlling record and get migration scope before changing its structure. A dry run or a missing write capability can return a ready-to-copy draft, but not a claim that files were created.

## 2. Load the protocol and build the smallest useful pack

- Read the matching sections of [The Lanista Prompt](references/lanista-prompt.md). Sections 2–10 and 14–15 cover bootstrapping. Read section 12 only for Science, section 13 for an example or recovery, and section 11 only if the director requests an Inspector voice.
- Read [Addendum A](references/lanista-addendum-a.md) before writing the protocol and booklets. Apply its clauses to the tasks they govern. Carry their source status forward without implying that a proposed or previously used practice is proven. Preserve the source documents unchanged.
- Use [the starter templates](assets/bootstrap-templates.md). Generate a compact `000_README_PROTOCOL.txt`, a seat list, one booklet and receipt file per actual seat, decision and error ledgers, a known-solutions register and a contribution record. Create only needed role folders. Put project-critical startup rules in the booklets, not only in the README.
- Assign one writer or number allocator per stream. Turn the director's scope into an initial decision entry. Declare the handoff owner, read/write ranges, operative instruction, expected evidence, what blocks work, and how a replacement seat can recover. Record what was actually created versus what still needs the director or another tool.
- Write the report-and-timer cadence from section 6 of the prompt into the README and every booklet, to keep costs from running away: when a seat finishes a task it files its report and then checks once for new work addressed to it (filing is also a check), taking it on if there is some; otherwise it stops, and only the timer the director sets (or an event trigger) makes it check again; each wake checks only what is new since its last receipt, and no seat ever polls, runs a watcher or adds a timer of its own. Record each seat's interval. Include the pause and stand-down procedure: stand down one seat by turning off its timer; have the router stand a seat down after it finishes a task; pause the whole project with one `PAUSE` entry (**SAVE AND STAND BY**, or **STAND DOWN** with timers off) and end it with a `RESUME` entry. The bootstrap never turns a timer on; the director does.
- Record whether each separation is **tool-enforced**, **by instruction only**, **not verified**, or **not applicable**. An accessible folder or a bookkeeping receipt is not permission, proof of completed work or proof of blindness. Do not use shared receipts or coordination for restricted Science filenames, data, reports or results. Do not fabricate approvals, verified access, reads, checks, hashes or permissions.
- For Science, write the visibility and pipeline delivery rules before declaring setup ready. Record who enforces the fence and what access is still missing. A placeholder or documented but unenforced boundary cannot clear a blind-run gate. A bootstrap is never a lock and never an authorization to open data, start a run or release results.

## 3. Verify and hand back

1. Read back the created files or use listing and targeted content checks. Verify the chosen profile, one router, writer scopes, one booklet and receipt per seat, the next unused thread number, and that no approved root or file was overwritten. Check that no real task or timer was launched.
2. If the pack is written and the setup is inspectable, file one READY entry in the router's first reserved thread slot, listing exact written artifacts, unresolved permissions or approvals, what has **not** started, and the director decision needed next. Add **READY FOR REVIEW ONLY** when downstream prerequisites remain. If essential setup could not be completed, report **BLOCKED** and the exact gap, without inventing a READY receipt.
3. Return a plain-language summary and the location. Wait for the director's go-ahead before assigning or running real work, enabling triggers, relaying messages, spending or releasing. Keep the skill limited to bootstrap unless the user expressly asks for an additional operation.

## 4. Handoff recovery example

Use section 13 of the [prompt](references/lanista-prompt.md) to design or reason through a handoff. A replacement starts with its booklet, reads the current decision and latest governing instruction, checks the receipt and the allowed output artifacts, and then records the disposition. A missing FINISH alone does not make work eligible to repeat. A previously approved live project still follows its own protocol and valid authority chain.
