"""Reproducible dataset feasibility audit for the NPDI research project.

Run:
    python scripts/01_npdi_dataset_feasibility_audit.py

The script reads the public processed reference TSV used by Taneja et al.'s
NPDI knowledge-graph embedding study and reports core dataset counts.
"""
from pathlib import Path
import pandas as pd

DATA_URL = (
    "https://raw.githubusercontent.com/sanyabt/npkg-embedding/main/"
    "data/reference-data/"
    "reference_data_combined_interactions_nodrugclass_dedup_20240905_with_npkg_edges.tsv"
)


def main() -> None:
    df = pd.read_csv(DATA_URL, sep="\t")
    required = {"interaction_type", "npkg_edge"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Expected columns missing: {sorted(missing)}")

    print("Dataset loaded")
    print("Shape:", df.shape)
    print("\nInteraction labels:")
    print(df["interaction_type"].value_counts(dropna=False))
    print("\nNP-KG edge availability:")
    print(df["npkg_edge"].notna().value_counts(dropna=False))

    binary_df = df[df["interaction_type"].isin(["positive", "negative"])].copy()
    print("\nBinary classification population:", len(binary_df))
    print(binary_df["interaction_type"].value_counts())
    print("\nBinary pairs with existing KG edge:")
    print(binary_df["npkg_edge"].notna().value_counts())

    print("\nCross-tab:")
    print(pd.crosstab(df["npkg_edge"].notna(), df["interaction_type"], margins=True))


if __name__ == "__main__":
    main()
