# ==============================================================================
# Project     : struct-kinase-tnbc
# File        : src/struct_kinase_tnbc/xvg.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

from __future__ import annotations

from pathlib import Path

import numpy as np


def read_xvg(path: str | Path) -> np.ndarray:
    """Read numeric columns from a GROMACS XVG file."""
    rows: list[list[float]] = []
    with Path(path).open(encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if not stripped or stripped.startswith(("#", "@")):
                continue
            rows.append([float(value) for value in stripped.split()])
    if not rows:
        raise ValueError("No numeric XVG data found.")
    data = np.asarray(rows, dtype=float)
    if data.ndim != 2 or data.shape[1] < 2:
        raise ValueError("XVG data must contain time and at least one measurement.")
    return data


def summarize_xvg(data: np.ndarray) -> dict[str, float | int]:
    """Summarize the first measurement column without claiming convergence."""
    values = data[:, 1]
    return {
        "n_frames": int(values.size),
        "time_start_ps": float(data[0, 0]),
        "time_end_ps": float(data[-1, 0]),
        "mean": float(np.mean(values)),
        "standard_deviation": float(np.std(values, ddof=1))
        if values.size > 1
        else 0.0,
        "minimum": float(np.min(values)),
        "maximum": float(np.max(values)),
    }

