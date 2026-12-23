# ==============================================================================
# Project     : struct-kinase-tnbc
# File        : src/struct_kinase_tnbc/variants.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

from __future__ import annotations

import pandas as pd

FEATURES = (
    "frequency",
    "functional_damage",
    "kinase_proximity",
    "clinical_evidence",
)
REQUIRED_COLUMNS = {"gene", "variant", *FEATURES}


def prioritize_variants(
    variants: pd.DataFrame,
    weights: dict[str, float],
    missing_value: float = 0.0,
) -> pd.DataFrame:
    """Calculate a transparent weighted variant-priority score.

    Input features must be scaled to [0, 1]. This function does not infer
    clinical significance and must only be applied to curated evidence.
    """
    missing_columns = REQUIRED_COLUMNS.difference(variants.columns)
    if missing_columns:
        raise ValueError(f"Missing columns: {sorted(missing_columns)}")

    if set(weights) != set(FEATURES):
        raise ValueError(f"Weights must contain exactly: {list(FEATURES)}")
    if abs(sum(weights.values()) - 1.0) > 1e-8:
        raise ValueError("Variant-score weights must sum to 1.0.")

    result = variants.copy()
    for feature in FEATURES:
        result[feature] = pd.to_numeric(result[feature], errors="coerce").fillna(
            missing_value
        )
        if not result[feature].between(0, 1).all():
            raise ValueError(f"{feature} values must lie within [0, 1].")

    result["variant_priority_score"] = sum(
        result[feature] * weight for feature, weight in weights.items()
    )
    return result.sort_values(
        ["variant_priority_score", "gene", "variant"],
        ascending=[False, True, True],
    ).reset_index(drop=True)

