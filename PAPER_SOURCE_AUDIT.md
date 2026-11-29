# Paper source and repository audit (November 28, 2026)

## Drafts inspected

The downloaded Overleaf project contains `arxiv_complete.tex` (the current complete draft), `arxiv-Musiker.tex` (Gregg's introduction revision), `arxiv.tex` (a shorter draft containing a newer abstract), `arxiv_short.tex`, and `REU_report.tex`. The collaborators are still integrating the abstract and introduction. This repository therefore holds the cited computational materials, not a competing manuscript snapshot.

The paper currently pins the original research repository to commit `719e0604bf54d4586b1437d7a0fb2c40efe0935f` through `\repoRoot` and `\repoCommit`. The source files here were copied from that commit, except `code/anc/verify_nonunit.py`, which was recovered from the Overleaf project's bundled `figures/arxiv-source.zip`, and the corrected benzene tables, whose separate source and date are recorded in `data/benzene_corrected/provenance.json`.

## Checks performed on this curated checkout

- `Octagon_surgery_sources/verify_surgeries.py`: passed; 176 square states and 12 octagon matches, plus the chain unzip check.
- `code/test_web_trip_explorer.cjs` on `Octagon_surgery_sources/jsons`: passed; 45 files and 2,160 endpoints.
- `code/anc/verify_nonunit.py` against the full graph data in the archived research checkout: passed; seven exceptional values, correction pairings, and three isolated-benzene pairings.
- `data/benzene_corrected/CHECKSUMS.sha256`: all listed files matched.
- All 28 curated Python sources parsed successfully. This is a syntax check, not a full pipeline rerun.

## Items to reconcile in the manuscript

1. **Isolated-benzene signs.** The corrected table records `Top corrected = <T,X> - <T',X>` and `Bottom corrected = <B,X> - <B',X>`. With the September 5 smoothing assignment, all 18,492 retained rows agree. The addition comparison agrees in 16,988 rows. The current `arxiv_complete.tex` text assigns the 16,988 count to subtraction and the 18,492 count to addition. Check the paper's chosen diagram and sign convention before changing either the statement or table. The corrected table was packaged from saved records; it is not a new pairing-engine run.
2. **Missing ancillary script.** Section 8 names `anc/verify_octagon_trips.py`. It was absent from the downloaded Overleaf source, its bundled source ZIP, and the archived research repository. The available `Octagon_surgery_sources/verify_surgeries.py` checks geometric surgery matching but is not the claimed trip-promotion script. Supply the missing script and run it, or narrow the manuscript claim.
3. **Pattern validator.** `python3 code/validate_sl4_lemma49_patterns.py sl4_lemma49_zero_patterns` reports `extra_outer_pair_four_fan.json: case disagrees with manifest`. The paper already notes this mismatch. The validator should not be described as passing without a manifest correction and rerun.
4. **Paths.** Data paths from the complete draft are mostly preserved. Python, the trip explorer, the Node test, and three usage notes are now under `code/` or `docs/`; update those `\repofile` links and example commands when changing the repository citation. `web_explorer_v4.html` and the octagon sources remain at the paths used in the draft.
5. **Full catalogue.** The new repository's `sl4-paper-catalogue-v1` release contains the complete graph JSON collection and the presentation JSONs from the pinned source commit. The old `sl4-web-data-v1` archive contains older presentation JSONs; Section 8's download link should therefore point to the new release. The new archive was integrity-tested, and its 706 overlapping files match the copies in this Git checkout byte for byte.

Older August TSVs are retained as historical checkpoints. Their sign disagreements should not be presented as corrected results.
