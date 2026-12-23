# ==============================================================================
# Project     : struct-kinase-tnbc
# File        : tests/test_variants.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

import pandas as pd
import pytest

from struct_kinase_tnbc.variants import prioritize_variants

WEIGHTS = {
    "frequency": 0.25,
    "functional_damage": 0.25,
    "kinase_proximity": 0.30,
    "clinical_evidence": 0.20,
}


def test_prioritize_variants_orders_scores() -> None:
    variants = pd.DataFrame(
        [
            {
                "gene": "EGFR",
                "variant": "A",
                "frequency": 1.0,
                "functional_damage": 1.0,
                "kinase_proximity": 1.0,
                "clinical_evidence": 1.0,
            },
            {
                "gene": "PTK2",
                "variant": "B",
                "frequency": 0.0,
                "functional_damage": 0.0,
                "kinase_proximity": 0.0,
                "clinical_evidence": 0.0,
            },
        ]
    )
    result = prioritize_variants(variants, WEIGHTS)
    assert result.loc[0, "variant"] == "A"
    assert result.loc[0, "variant_priority_score"] == pytest.approx(1.0)


def test_prioritize_variants_rejects_unscaled_values() -> None:
    variants = pd.DataFrame(
        [
            {
                "gene": "EGFR",
                "variant": "A",
                "frequency": 2.0,
                "functional_damage": 1.0,
                "kinase_proximity": 1.0,
                "clinical_evidence": 1.0,
            }
        ]
    )
    with pytest.raises(ValueError, match="frequency"):
        prioritize_variants(variants, WEIGHTS)

