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
