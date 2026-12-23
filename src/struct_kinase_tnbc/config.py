# ==============================================================================
# Project     : struct-kinase-tnbc
# File        : src/struct_kinase_tnbc/config.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

REQUIRED_TOP_LEVEL = {
    "project",
    "targets",
    "variant_scoring",
    "molecular_dynamics",
    "quality_control",
}


def load_config(path: str | Path) -> dict[str, Any]:
    """Load and minimally validate the study configuration."""
    config_path = Path(path)
    with config_path.open(encoding="utf-8") as handle:
        config = yaml.safe_load(handle)

    if not isinstance(config, dict):
        raise TypeError("Configuration must be a YAML mapping.")

    missing = REQUIRED_TOP_LEVEL.difference(config)
    if missing:
        raise ValueError(f"Missing configuration sections: {sorted(missing)}")

    replicates = config["molecular_dynamics"].get("replicates", 0)
    minimum = config["quality_control"].get(
        "minimum_independent_replicates", 3
    )
    if replicates < minimum:
        raise ValueError(
            f"Configured replicates ({replicates}) must be at least {minimum}."
        )
    return config
