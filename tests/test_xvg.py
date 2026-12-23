# ==============================================================================
# Project     : struct-kinase-tnbc
# File        : tests/test_xvg.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

import numpy as np

from struct_kinase_tnbc.xvg import summarize_xvg


def test_summarize_xvg() -> None:
    data = np.array([[0.0, 1.0], [1.0, 2.0], [2.0, 3.0]])
    summary = summarize_xvg(data)
    assert summary["n_frames"] == 3
    assert summary["mean"] == 2.0
    assert summary["time_end_ps"] == 2.0

