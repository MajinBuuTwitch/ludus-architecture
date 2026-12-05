# Release notes · The Ludus Architecture · version 2.0 · 4 December 2026

## What version 2.0 is

Version 1.0 was written without the folder of notes the author had collected for it (Part III of the paper). Version 2.0 keeps the
text of version 1.0 as Part I, adds Part II (the history that folder held), Part III (the omission as a case study), a table of
corrections to version 1.0, a Supplement (Addendum A to the Lanista Prompt) and a contributions record. Version 1.0 stays
published under the tag `v1.0` and is not edited.

## Sources and build

- `paper/LUDUS_ARCHITECTURE.md` (SHA-256 2a341ae622463934f995519f66c1a2e93121ba7ca4fc7624ad16cead6ea5652f). Part I, from "# Abstract of version 1.0" to the line before
  "# Part II.", is the released version 1.0 text (SHA-256 of that file 0ffb0a5d22c0311377ac44fa6123c3051d48cf0c8454d2175323af480a2873c7)
  from its abstract onward, byte for byte, once four headings are restored to their version 1.0 wording: "Abstract",
  "Contributions and AI disclosure", "Data and code availability" and "References" each carry "version 1.0" in this edition.
- `paper/LUDUS_ARCHITECTURE.pdf` (SHA-256 5931ace53b996738d5dc6cb885c29c8384aff534c973b6c9c36bc651f579a0d9): 83 pages, US Letter, fonts embedded, built from the
  Markdown through HTML and headless Chromium. This is a different toolchain from version 1.0's PDF (pandoc and Tectonic), so the
  two editions do not look alike. One PDF is used for this repository, Zenodo and arXiv.
- `LANISTA_PROMPT.md` and everything under `supplements/` and `paper/figures/` are unchanged from version 1.0.
  `LANISTA_PROMPT_ADDENDUM_A.md` is the text of the paper's Supplement.
- `fingerprints/METHODOLOGY_ARCHIVE_v2.sha256` is new. The version 1.0 fingerprint lists are unchanged; the status of the
  OpenTimestamps proof was not re-checked for this release.

## Review record

An outline and three drafts were reviewed on 4 December by Argon (Gemini) and the Codex Physics Inspector (GPT), the two reviewers
of version 1.0, each asked three separate questions (claims, coverage, purpose). Both knew of the omission. Review closed in its
third round with no open blocking note. Code (Claude Code) confirmed that Part I is the released text, recounted the figures it
was asked to recount, read the filing times of 3 December from the drive and ran the text searches for quotations. No reader who
had seen neither edition read version 2.0 before release, and neither did the Weapons Inspector, who keeps much of the archive.
Both reviewers and the planner had recommended those two reads.

## The author's release order

The author's message to the planner on 4 December (New York time), quoted in part: "can you please finalize the paper, then
provide its final link to download, and all instructions for me to update everywhere".

## Choices made for this release

- Finalised without a fresh reader and without a coverage read by the Weapons Inspector. The paper says so (abstract; III.9).
- Files outside the designated notes folder that a reviewer named from a directory listing were not opened and are out of scope.
- The author's messages of 4 December are quoted with their spelling. One expletive is replaced by "[...]", and personal details
  of that evening are left out.
- Three items from the archive are given only in general terms: an incident of 10 November that the note holds for the author's
  decision, and two notes marked off the record.
- The methodology archive, the reconciliation with its supplements and table, and the source contract stay private. Their
  fingerprints are in `fingerprints/METHODOLOGY_ARCHIVE_v2.sha256`, with file names withheld because several name unreleased game
  content or matters the paper gives only in general terms.
- The sentences that waited on the release order were completed by the planner after review closed and were not reviewed. The
  paper lists them under "How this edition was made".

---

# Release notes · The Ludus Architecture · version 1.0 · 3 December 2026

## Sources and build

- Paper source: draft r8 with Appendix B's profanity softened (`LUDUS_PAPER_draft_r8_SOFTENED.md`, SHA-256 3afc317335a93b7d08185c64e628ee4393c1fe2fed64c3c8fa0cf139a8fa3cc0), released as
  `paper/LUDUS_ARCHITECTURE.md` (SHA-256 0ffb0a5d22c0311377ac44fa6123c3051d48cf0c8454d2175323af480a2873c7). The only edits: the author line without an e-mail address, and the date line
  "Version 1.0 · 3 December 2026".
- Lanista Prompt source: draft r5 (SHA-256 e811884783f15e6077346f476c71f8e0d2732c95f43c6badb8626a0b3d34369d), released as `LANISTA_PROMPT.md` (SHA-256 9a4675b0bd8a529ccbc0074caaf48f3cdf56cc34e0cd9a3d76fa02ebf4bf3bc1). The only edits: "Version 1.0",
  and "Contact details are in the paper's release repository."
- `paper/LUDUS_ARCHITECTURE.pdf` (SHA-256 3b516ed08443513ee009a0bbd85035b5d12a13f7fbaa10bd43c88d4d92a66df9): 39 pages, built with pandoc 3.13 and Tectonic 0.17.0 (XeTeX), DejaVu fonts and
  Latin Modern Math, the same toolchain as the version 2 paper; LaTeX log: 0 errors, 0 overfull boxes. Appendices A and B are set
  in landscape.

## Review record

Six review rounds and a confirmation round: Argon (Gemini; thread entries 995 to 1007) and the Codex Physics Inspector (GPT;
notes 106 to 112). The browser Inspectors did not review this paper. The final draft (r8) was confirmed with no blocking note by
both, and the Lanista Prompt (r5) was cleared by both in round 6.

## The author's release order

Thread entry 993, quoted exactly: "great. once the draft is complete run it for a few rounds between eveyrone back and forth for
notes until you have a draft everyone is confident in, then push it to the git and publish."

## Choices made for this release

- Appendix B's profanity is softened to its first letter and dashes (one dash per letter); the rest of each quote is exact.
- No e-mail address is published in this release; contact is through this repository's issues.
- OpenTimestamps: the proof of `fingerprints/METHODOLOGY_INPUTS_r1.sha256` was still pending (no Bitcoin block) when shipped.
