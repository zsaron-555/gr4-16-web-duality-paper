# Web duality in Gr(4,16): paper companion files

This repository collects the code and data needed to inspect the computational claims in the current `arxiv_complete.tex` draft. It is a curated companion to the paper, not a new pairing computation. The archived files came from [the research repository](https://github.com/zsaron-555/Tableaux-Hourglass-Plabic-Graphs-and-Web-Duality) at commit [`719e0604bf54d4586b1437d7a0fb2c40efe0935f`](https://github.com/zsaron-555/Tableaux-Hourglass-Plabic-Graphs-and-Web-Duality/tree/719e0604bf54d4586b1437d7a0fb2c40efe0935f). The corrected benzene tables were packaged separately on October 30, 2026; see their [provenance](data/benzene_corrected/provenance.json).

## Where to start

| Question | Files |
| --- | --- |
| Which pairs passed the initial tests? | [`lemma46_survivors.csv`](lemma46_survivors.csv), [`survivors_after_lemma49_and_lemma48.tsv`](survivors_after_lemma49_and_lemma48.tsv), and the two [`sl4_lemma48_zero_patterns`](sl4_lemma48_zero_patterns) and [`sl4_lemma49_zero_patterns`](sl4_lemma49_zero_patterns) directories |
| What did the August calculations report? | [`All_pairings_0806.tsv`](All_pairings_0806.tsv), [`Benzene_Free_Pairings_0827.tsv`](Benzene_Free_Pairings_0827.tsv), and [`transpose_sign_discrepancies_0802.tsv`](transpose_sign_discrepancies_0802.tsv) |
| What do the corrected benzene recurrences give? | [`data/benzene_corrected/README.md`](data/benzene_corrected/README.md), the two TSVs, and the filterable workbook in that directory |
| How were the six octagon surgeries checked? | [`Octagon_surgery_sources/README.txt`](Octagon_surgery_sources/README.txt), the recorded JSON states, diagrams, and replay code |
| Which programs are cited by the draft? | [`code/`](code) contains the batch, exact-state, presentation, explorer, and verification sources; [`docs/`](docs) contains usage notes |

The historical August benzene exports (`benzene_only_0826.tsv`, `chain_benzene_0826.tsv`, and `chain_benzene_results_0826.tsv.zip`) remain here because the current draft cites them. Their smoothing labels are historical; **use the corrected tables in `data/benzene_corrected/` for the recurrence comparison**. A row in those corrected tables fixes an exact presentation of both webs and appears only when at least one constituent pairing survived the vanishing lemma and was computed. Missing rows do not independently certify zero.

## Graph catalogue

The small catalogue indices and the benzene-presentation JSONs are included under [`4x4_All_graph_data/`](4x4_All_graph_data), [`hourglass_disk_4x4_promotion_reps/`](hourglass_disk_4x4_promotion_reps), and [`hourglass_disk_4x4_transpose_reps/`](hourglass_disk_4x4_transpose_reps). The 24,024 full graph JSONs are distributed as this repository's [versioned catalogue ZIP](https://github.com/zsaron-555/gr4-16-web-duality-paper/releases/download/sl4-paper-catalogue-v1/4x4_All_graph_data_paper_v1.zip). This archive also contains the same presentation JSONs and index as this checkout; its SHA-256 is in [`CATALOGUE_SHA256.txt`](CATALOGUE_SHA256.txt). Extract it at the repository root before running catalogue-wide commands. The paper's row words, indices, and presentation IDs are preserved; different presentations are not identified during a pairing calculation.

## Small checks

Run these from the repository root. The first two use only the files in this repository:

```sh
(cd Octagon_surgery_sources && python3 verify_surgeries.py)
node code/test_web_trip_explorer.cjs Octagon_surgery_sources/jsons
(cd data/benzene_corrected && shasum -a 256 -c CHECKSUMS.sha256)
```

After extracting the full catalogue, the independent exceptional-pairing check is:

```sh
python3 code/anc/verify_nonunit.py .
```

The first command checks 176 square-move states and 12 octagon matches. The Node check covers 45 saved octagon JSONs and 2,160 trip endpoints. The exceptional-pairing script checks seven nonunit entries, their corrections, and three isolated-benzene pairings. These checks have different scopes; the surgery replay does not evaluate skein coefficients. The [trip explorer](code/web_trip_explorer.html) and [web explorer](web_explorer_v4.html) can be opened locally. To start the pairing explorer after installing its Python dependencies and extracting the graph data, use `python3 code/wrench_web_app_0714.py --project-root .`.

## Current manuscript alignment

See [`PAPER_SOURCE_AUDIT.md`](PAPER_SOURCE_AUDIT.md) before changing the manuscript's GitHub citation. In particular, the current complete draft reverses the isolated-benzene subtraction and addition counts relative to the corrected October table, and names `anc/verify_octagon_trips.py`, which is absent from the available source bundles. The manuscript's existing code links also need a `code/` prefix for this curated layout. These are open editorial and reproducibility items, not claims that the missing check passed.

The source manuscript remains in the live Overleaf project while the abstract and introduction are being revised by the collaborators. No draft `.tex` file is mirrored here yet.
