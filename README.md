# The Ludus Architecture

**An Auditable Workflow for Human-Directed Multi-Model Work** · Version 2.0 · 4 December 2026

Gregory Mandarano (WickedAI). Contact: open an issue on this repository.

## Why there is a version 2

Version 1.0 was released on 3 December 2026. From 7 November the author had kept a folder of notes for this paper. The AI seat
that drafted version 1.0 did not use that folder as a source, and six rounds of review by AI seats of other model families did
not detect the omission. The author found it the next day by asking. Version 2.0 keeps version 1.0 unchanged as Part I, adds the
history the folder held as Part II, and reports the omission as a case study in Part III. Version 1.0 remains available under the
tag `v1.0`.

## Abstract

One person, who does not write code and is not a physicist, directed AI seats from three model families across a pre-registered physics test and two games, coordinating them through plain files. Part I of this paper, published as version 1.0, describes that arrangement and reports what its records show: in each project, mistakes by seats of one family were caught by seats of another. Part III reports a failure of the same arrangement during the writing of Part I. For four weeks the author had collected notes for this paper in a designated folder. The seat that drafted version 1.0 did not use it as a source, and six rounds of cross-family review, none of which required a comparison with that folder or with the paper's original plan, did not detect the omission. The author found it by asking whether the notes had been used. A reconciliation records 100 findings in the archive: 59 absent from version 1.0, 38 partly present, 3 mixed, none fully covered. Part II restores them as a dated history of how the arrangement evolved: safeguards adopted after failures, one rule adopted three times and forgotten between, a review campaign ended with its stopping rule unmet, and a recurring pattern in which the decisive question came from the human and lay outside every agent's assignment. The archive had named this kind of failure three days before it recurred. We propose a source contract and a three-part review assignment (claims, coverage, purpose) as remedies and do not show that they work. These are case histories from one organisation, not a controlled comparison. This edition was reviewed by the two reviewers of the first, Argon (Gemini) and the Codex Physics Inspector (GPT), both of whom knew of the omission; no reader who had seen neither edition read it before release.

## What is here

- `paper/LUDUS_ARCHITECTURE.pdf` and its source `paper/LUDUS_ARCHITECTURE.md`; Figure 1 and the script that draws it in `paper/figures/`.
- `LANISTA_PROMPT.md`: the Lanista Prompt, a written specification from which another AI can set up the same structure. Unchanged
  from version 1.0.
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
100 items, and the source contract under which version 2 was written.

## Timestamp status as shipped

`fingerprints/METHODOLOGY_INPUTS_r1.sha256.ots` is an OpenTimestamps proof that was still PENDING (calendar attestation only, no
Bitcoin block yet) when version 1.0 was released; its status was not re-checked for version 2.0. It can be upgraded later with `ots upgrade`; the fingerprint list it covers does not change.

## Licenses

Code and scripts: MIT (`LICENSE`). Text, figures and data files: CC BY 4.0 (`LICENSE-DOCS`).

## AI use

AI use: substantial; see the paper's Contributions and AI disclosure.
