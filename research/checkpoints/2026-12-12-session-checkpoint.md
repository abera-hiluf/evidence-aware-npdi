# NPDI Research Checkpoint — 2026-12-12

## Current stage
Stage 2 — Reproduction and methodological audit. Stage 1 dataset feasibility audit is substantially complete. Do not restart foundational dataset inspection unless correcting a discrepancy.

## Research direction (provisional, not a novelty claim)
Evidence-aware and generalization-aware NPDI prediction; assess provenance/evidence quality, calibration, and entity-disjoint evaluation against conventional KGE baselines. Novelty must be validated by literature review before claiming it.

## Confirmed dataset audit
Source: Taneja et al. (2025), repository `sanyabt/npkg-embedding`, file `data/reference-data/reference_data_curie_edges_20240905.tsv`.
- 1,341 rows, 3 columns: source, target, interaction_type
- positive: 1,124; negative: 144; both: 73
- 82 unique sources; 509 unique targets; 1,341 unique source-target pairs
- no nulls in these columns
- `both` is present and must be handled as in the original code (excluded from binary classifier training/evaluation and separately predicted), not silently recoded.

## Methodological audit findings already observed in source code
- Pair-level shuffled stratified CV permits entity overlap between train and test; it evaluates pairs involving familiar entities, not cold-start generalization.
- `extract_features` silently skips pairs with missing embeddings on KeyError; potential X/y misalignment if labels are built from the full dataframe. Empirical count is NOT YET verified.
- The original script's `both` prediction uses the classifier fitted on the last CV fold, not a refit on all eligible binary examples.
- Reports fold means without variability estimates.
- Source-grouped/NP-disjoint StratifiedGroupKFold was previously tested: zero shared source entities per fold, but uneven fold sizes/class support; caveat required.

## Current stopping point
In Colab, the raw Curie edge TSV was loaded and verified. A new/fresh session lacked `refdf`, `edges`, `node_embeddings_df`, and `edge_feature_method`; then `refdf` was recreated from the raw URL. Do not assume embedding variables are loaded. Feature/label alignment test is blocked until embeddings and the original feature extraction pipeline are loaded.

## Immediate next task
1. Locate the original repository's embedding-generation and embedding pickle artifacts, plus exact expected file names/model choice.
2. Determine whether embeddings are downloadable/precomputed or must be generated from the original KG and code.
3. Reproduce feature extraction against the Curie TSV and explicitly preserve row indices/pair keys.
4. Report: total reference rows, eligible pairs with both embeddings, skipped pairs, and whether feature rows remain aligned to labels. Never silently drop rows.
5. Then document the audit findings and move to Stage 3 literature-gap validation—do not spend another session reprinting basic dataset counts.

## Resume instruction
Start next session by saying: “We are at Stage 2, checkpoint 2026-12-12. Dataset label audit is complete; next we locate/load the original embedding artifact and empirically test missing-embedding feature/label alignment.”

## Persistence
This checkpoint is committed to GitHub main. Colab runtime variables are ephemeral and may disappear; repository files, scripts, outputs, and checkpoints persist when committed/pushed. Save notebooks and outputs to Drive/GitHub as needed; never commit credentials or private tokens.
