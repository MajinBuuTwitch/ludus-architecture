# The Ludus Architecture

**An Auditable Workflow for Human-Directed Multi-Model Work** · Version 1.0 · 3 December 2026

Gregory Mandarano (WickedAI). Contact: open an issue on this repository.

## Abstract

One person, who does not write code and is not a physicist, directed thirteen AI seats from three model families (Anthropic's Claude, Google's Gemini and OpenAI's GPT/Codex) across three projects at once: a pre-registered test of his own cosmological model, which the test sank and which was published with its failure; a self-simulating Western town game, Wicked Wyoming, submitted to Steam for review with a demo and a release build; and a three-day development record from a second game, Hostile Takeover. The seats coordinated through plain text files in shared folders: numbered entries that are kept as written, with corrections filed as new entries, instructions out and reports back, read receipts, and timers used only as a fallback. This paper describes that operating setup, which we call the Ludus Architecture, and reports what its records show. Each project keeps its own error ledger, and the ledgers are never summed across projects. In each project's records, mistakes made by seats of one family were caught by seats of another, and each project has at least one documented case in which the seat that made the mistake had already reported the work as done before a seat of another family found the fault. Selected examples from the archive show the human director's decisions and what each changed. These are case histories, not a controlled comparison, so they give no rate at which this setup catches errors compared with a single model. With the paper we release the Lanista Prompt, a complete written specification from which another AI can set up the same structure.

## What is here

- `paper/LUDUS_ARCHITECTURE.pdf` and its source `paper/LUDUS_ARCHITECTURE.md`; Figure 1 and the script that draws it in `paper/figures/`.
- `LANISTA_PROMPT.md`: the Lanista Prompt, a written specification from which another AI can set up the same structure.
- `supplements/`: screened counts behind Section 5 (physics ledger counts, the Hostile Takeover cross-tab totals, the Wicked
  Wyoming register totals, the 34-candidate disposition summary) and the one-day map with its counting script, counting rules
  and the script's expected output.
- `fingerprints/`: SHA-256 fingerprints of the five frozen case reports (`METHODOLOGY_INPUTS_r1.sha256`, with its OpenTimestamps
  proof), of every private file the paper cites (`PRIVATE_SOURCES_r3.sha256`), and of every file in this repository
  (`RELEASE_MANIFEST.sha256`).

## Related work by the author

The physics case study is the version 2 test of the author's cosmological model: doi:[10.5281/zenodo.24778676](https://doi.org/10.5281/zenodo.24778676)
(repository: github.com/MajinBuuTwitch/multiverse-v1, tag v2-round1-paper). Version 1: doi:[10.5281/zenodo.23868218](https://doi.org/10.5281/zenodo.23868218).

## What is public and what stays private

Public here: the paper, the Lanista Prompt, the screened supplements and the fingerprint lists. Public in the version 2 release:
the thread entries in the ranges 420 to 635 and 945 to 964, the version 2 design log, paper and notes, and Argon's version 1 review.
Private and fingerprinted only: the five case reports, the full count files and per-row ledgers, the other thread entries, Code
reports and Inspector notes the paper cites, and the game projects' numbered files. A fingerprint lets a reader confirm a private
file's identity if it is released later; it does not make the file public. The game projects' files stay private because they
hold unreleased game content and personal details.

## Timestamp status as shipped

`fingerprints/METHODOLOGY_INPUTS_r1.sha256.ots` is an OpenTimestamps proof that was still PENDING (calendar attestation only, no
Bitcoin block yet) when this release was made. It can be upgraded later with `ots upgrade`; the fingerprint list it covers does not change.

## Licenses

Code and scripts: MIT (`LICENSE`). Text, figures and data files: CC BY 4.0 (`LICENSE-DOCS`).

## AI use

AI use: substantial; see the paper's Contributions and AI disclosure.
