# Benzene pairing data

These results tables record the scalar pairings used to compare the corrected
top, middle, and bottom benzene presentations in Gr(4,16). They package
saved computations with the documented September 5 smoothing assignment.
No pairing engine was rerun to produce these tables.

## Files and coverage

| Table | Comparisons | Contents |
| --- | ---: | --- |
| S1: `isolated_pairings.tsv` | 18,492 | Two corrected expressions for an isolated benzene |
| S2: `chain_pairings.tsv` | 4,622 | Three corrected expressions for a chain of two benzenes |
| `benzene_pairings.xlsx` | Both tables | Filterable sheets with formulas for the corrected values and differences |
| `provenance.json` | Source metadata | File hashes, label mapping, row counts, and coverage |

Each row fixes a W family and an exact X presentation. The files contain
only comparisons with at least one constituent pairing that survived the
vanishing checks and was explicitly computed. A row may also contain
zeros supplied by those checks. No all-X Cartesian table is part of this
results package. An omitted row must not be treated as zero solely
because it is absent, especially outside the screened candidate pool.

The workbook stores Yamanouchi words as **text**, preserving all 16 digits.
When importing TSV files into Excel, select Text for both word columns
and all identifier columns. Direct numeric import can round 16-digit words.
Use the workbook for ordinary browsing and the TSV files for scripts.

## Reading the numbers

Every column named by a web U records `<U,X>` with the X presentation
specified in that row. W and X are not replaced by other representatives.

For S1, `T` and `B` are the top and bottom benzene presentations of
the same rotated W. `T'` is the web after surgery on the top benzene of
`T`, and `B'` is the web after surgery on the bottom benzene of `B`.
The four input columns are T, T', B, and B'. The calculated columns are

```text
Top corrected    = <T,X> - <T',X>
Bottom corrected = <B,X> - <B',X>
Difference       = Top corrected - Bottom corrected
```

For S2, `C_T`, `C_M`, and `C_B` are the top, middle, and bottom
presentations. `C_T'` and `C_B'` are the upper and
lower square resolutions; `(TM)'` and `(MB)'` are the upper and lower
horizontal webs; and `E` is the common vertical web. The eight input
columns are C_T, C_T', (MB)', C_M, (TM)', E, C_B, and C_B'.
The calculated columns are

```text
Top corrected    = <C_T,X> - <C_T',X> - <(MB)',X>
Middle corrected = <C_M,X> - <(TM)',X> - <(MB)',X> - 2<E,X>
Bottom corrected = <C_B,X> - <C_B',X> - <(TM)',X>
Top - middle     = Top corrected - Middle corrected
Middle - bottom  = Middle corrected - Bottom corrected
```

The correction terms refer to the expressions in the manuscript's
single- and double-benzene diagrams. E retains its recorded sign;
the factor -2 is part of the middle recurrence coefficient.

All recurrence differences in these tables are zero. This is agreement
of the tested corrected expressions in the recorded pairing convention.
It does not by itself establish self-duality with both arguments corrected.
The comparison between the local GPPSS tagged-tensor convention and the
recorded FLL terminal convention remains unresolved.

## Presentations and value origins

The columns after the numerical results preserve the W family ID, the
exact X presentation ID, the original state IDs of every term, and the
line number in the historical TSV. The historical `canonical` label in
`X presentation` means the catalogue presentation; it does not authorize
substitution for a different X presentation.

Each term also has an `origin` column:

- `computed`: its value matches the saved exact-state computation record.
- `vanishing`: it is zero by a saved prefilter vanishing record.

| Table | Computed constituent values | Vanishing-zero entries |
| --- | ---: | ---: |
| S1 | 35,911 | 38,057 |
| S2 | 12,759 | 24,217 |

These origin labels describe historical provenance. They do not label
fresh computations. Exact graph states and complete reduction traces
remain in the original project audits and are not bundled here.

## Isolated smoothing assignment

The historical compact S1 export associated the two surgery states
with opposite public smoothing labels. The September 5 graph-incidence
check gives the uniform mapping

```text
T' = the exact state historically identified by __sm_bottom
B' = the exact state historically identified by __sm_top
```

S1 applies this mapping to both values and state-ID columns, then
calculates the corrected totals. Every scalar remains attached to its
original exact state. The historical state-ID suffixes are intentionally
preserved, even when they differ from the corrected public column label.
No subset of rows was selectively changed. The chain assignment is unchanged.

## Source data

The original compact exports are already present in the project repository:

- [Isolated historical export](https://github.com/zsaron-555/Tableaux-Hourglass-Plabic-Graphs-and-Web-Duality/blob/main/benzene_only_0826.tsv)
- [Chain historical export](https://github.com/zsaron-555/Tableaux-Hourglass-Plabic-Graphs-and-Web-Duality/blob/main/chain_benzene_0826.tsv)

Their Git blob identifiers and SHA-256 hashes are recorded in
`provenance.json`. The isolated repository export still uses the historical
smoothing labels. This supplement applies the separately documented
September 5 mapping and is the version corresponding to the corrected
recurrence comparison.

The supporting project records are `confirmed_smoothing_recheck_20260905`,
`pairing_continuity_20260905`, and
`ISOLATED_SMOOTHING_LABEL_CORRECTION_20260905.json`. Packaging checks matched
every term against the saved recheck and its computed or vanishing origin.
They checked the transcription and recurrence arithmetic, without
repeating the underlying mathematical computations.
