# Evidence-Aware NPDI Research

## Project status
Early exploratory research. The research question and claimed gap are provisional and have not been validated through a complete literature review.

## Working direction
Investigate whether evidence provenance and evidence-quality information can improve reliability, calibration, and generalization in natural product–drug interaction (NPDI) prediction compared with conventional knowledge-graph embedding approaches.

### Provisional research question
Can evidence provenance and evidence-quality information improve the reliability, calibration, and generalization of NPDI prediction compared with conventional KGE approaches?

This is a candidate question, not a confirmed novelty claim.

## Dataset audit

Dataset under inspection: `reference_data_combined_interactions_nodrugclass_dedup_20240905_with_npkg_edges.tsv`

Source repository: https://github.com/sanyabt/npkg-embedding

### Initial observed structure
- Shape: 1,431 rows × 25 columns
- Unique NP identifiers: 84
- Unique drug identifiers: 521
- Interaction labels: positive 1,190; negative 155; both 86
- Exact duplicate rows: 0
- Duplicate NP–drug identifier pairs: 0

### Initial metadata observations
- `reference`: 427 blank values; also observed literal `PMID:nan` entries
- `evidence_type`: 821 blank values
- `overall_effect`: 477 blank values
- Several descriptive fields (including NP, drug, source_data, reference) contain pipe-delimited multi-values.

### Preliminary interpretation
Pipe-delimited fields may reflect aggregation or multi-source representation. Matching token counts across columns do **not** prove positional correspondence or independent evidence records. Do not split or reconstruct these fields until preprocessing code and schema semantics are inspected.

Missing reference/evidence metadata indicates traceability limitations in the inspected table, but does not establish that the underlying interaction lacks evidence.

## Immediate next steps
1. Inspect original preprocessing and merge scripts.
2. Trace how source records, references, evidence types, labels, and identifiers are combined.
3. Determine whether evidence-level provenance can be reconstructed and whether source references are independent.
4. Reconcile row/label counts with the paper's modeling subset and exclusions.
5. Review related literature and establish whether a defensible gap exists.
6. Only then finalize the research question, hypotheses, evaluation design, and model.

## Research practice
- Keep raw source data unchanged; do not redistribute it without checking license and permissions.
- Record scripts, notebook versions, assumptions, and findings.
- Separate observed facts from interpretations and hypotheses.
- Avoid leakage: use appropriate entity/record splits and report calibration and robustness only where evaluation supports them.

## Research log

### Initial dataset audit
Performed exploratory checks for dimensions, identifier counts, label distribution, exact duplicates, missing metadata, and pipe-delimited fields. Findings above are descriptive and require verification against source preprocessing and paper definitions.
