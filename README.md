# The Ludus Architecture

**An Auditable Workflow for Human-Directed Multi-Model Work** · Version 3.0 · 6 December 2026

Gregory Mandarano (WickedAI). Contact: open an issue on this repository.

## What version 3.0 adds

Version 3.0 adds Part IV, "When a research agent withdraws": a case study of a mathematics agent that co-signed a review,
issued the next research question, logged a calculation, cancelled its own three-minute timer and declined to continue, and of
how its unfiled work was recovered. Parts I to III and the earlier appendices are the 83 pages of version 2.0, unchanged and in
their original order; Part IV follows them. Version 2.0 remains available under the tag `v2.0`, and version 1.0 under `v1.0`.

## Why there is a version 2

Version 1.0 was released on 3 December 2026. From 7 November the author had kept a folder of notes for this paper. The AI seat
that drafted version 1.0 did not use that folder as a source, and six rounds of review by AI seats of other model families did
not detect the omission. The author found it the next day by asking. Version 2.0 keeps version 1.0 unchanged as Part I, adds the
history the folder held as Part II, and reports the omission as a case study in Part III. Version 1.0 remains available under the
tag `v1.0`.

## Abstract (version 3.0)

One operator directed AI research and software projects through named roles, independent reviews and a shared file archive. Earlier editions document the architecture, the errors it caught and a failure in its own review process: six review rounds missed the source collection intended for the first edition. This edition follows a mathematics agent that cancelled its automated timer and withdrew from an exploratory campaign after logging a calculation. Its concern about the appearance of independent scientific confirmation was accompanied by an inference about the operator's continuous attendance that it later acknowledged was unsupported. Within the same evolving conversation, the operator changed the selected model, returned to the original selection, and then selected Hydrogen within the same model family. Hydrogen accepted the interview. A context summary yielded numerical claims. A subsequent read-only inspection recovered the verification program and an unfiled report. The original solver output and a per-turn provider trace remain unavailable. The 36 selected replies describe one evolving case and support no estimate of prevalence or causal comparison between model families. We give concrete ways to record passage authorship, distinguish automated activity from human presence, and recover scientific work after an interrupted filing.

The abstract of version 2.0 opens the preserved edition inside the paper.

## What is here

- `paper/LUDUS_ARCHITECTURE.pdf` (98 pages: the edition cover and abstract, the 83 pages of version 2.0 unchanged, then Part IV)
  and its full text `paper/LUDUS_ARCHITECTURE.md`; Figure 1 and the script that draws it in `paper/figures/`.
- `paper/v3.0_source/`: the build sources of version 3.0 (Part IV in Markdown and HTML, the print components, the assembly
  script that checks the 83 version 2.0 pages byte for byte, and its own `SHA256SUMS.txt`). See `paper/v3.0_source/BUILD.md`.
- `LANISTA_PROMPT.md`: the Lanista Prompt, a written specification from which another AI can set up the same structure. Version
  1.1 (19 December 2026) adds the report-and-timer cadence and the pause and stand-down procedure to its Section 6; version 1.0
  is kept at tags v1.0 to v3.0.
- `skills/lanista/`: the Lanista Prompt packaged as an agent skill that sets up a Ludus and stops at READY (it bundles the prompt
  and Addendum A).
- `LANISTA_PROMPT_ADDENDUM_A.md`: nine further clauses (A1 to A9) from the paper's Supplement, written to be appended to the prompt.
  Not tested.
- `supplements/`: screened counts behind Section 5 (physics ledger counts, the Hostile Takeover cross-tab totals, the Wicked
  Wyoming register totals, the 34-candidate disposition summary) and the one-day map with its counting script, counting rules
  and the script's expected output.
- `fingerprints/`: SHA-256 fingerprints of the five frozen case reports (`METHODOLOGY_INPUTS_r1.sha256`, with its OpenTimestamps
  proof), of every private file Part I cites (`PRIVATE_SOURCES_r3.sha256`), of the files in the methodology archive and the
  private working files of version 2 (`METHODOLOGY_ARCHIVE_v2.sha256`, file names withheld), and of every file in this repository
  (`RELEASE_MANIFEST.sha256`).

## Related work by the author

The physics case study is the version 2 test of the author's cosmological model: doi:[10.5281/zenodo.24778676](https://doi.org/10.5281/zenodo.24778676)
(repository: github.com/MajinBuuTwitch/multiverse-v1, tag v2-round1-paper). Version 1: doi:[10.5281/zenodo.23868218](https://doi.org/10.5281/zenodo.23868218).

## What is public and what stays private

Public here: the paper, the Lanista Prompt and its Addendum A, the screened supplements and the fingerprint lists. Public in the version 2 release:
the thread entries in the ranges 420 to 635 and 945 to 964, the version 2 design log, paper and notes, and Argon's version 1 review.
Private and fingerprinted only: the five case reports, the full count files and per-row ledgers, the other thread entries, Code
reports and Inspector notes the paper cites, and the game projects' numbered files. A fingerprint lets a reader confirm a private
file's identity if it is released later; it does not make the file public. The game projects' files stay private because they
hold unreleased game content and personal details. Also private and fingerprinted only, for version 2: the methodology archive
that Parts II and III draw on, the reconciliation of that archive against version 1.0 with its two supplements and its table of
100 items, and the source contract under which version 2 was written. For version 3: the case-study evidence (the agent's activity
excerpts and read receipts, the conversation exhibits, and the recovered verification and filing scripts with the unfiled
draft) stays private and is held by the author; Part IV quotes three excerpts the author approved and says what each source can
and cannot establish.

## Timestamp status as shipped

`fingerprints/METHODOLOGY_INPUTS_r1.sha256.ots` is an OpenTimestamps proof that was still PENDING (calendar attestation only, no
Bitcoin block yet) when version 1.0 was released; its status was not re-checked for versions 2.0 or 3.0. It can be upgraded later with `ots upgrade`; the fingerprint list it covers does not change.

## Licenses

Code and scripts: MIT (`LICENSE`). Text, figures and data files: CC BY 4.0 (`LICENSE-DOCS`).

## AI use

AI use: substantial; see the paper's Contributions and AI disclosure.
