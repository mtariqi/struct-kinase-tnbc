# ==============================================================================
# Project     : struct-kinase-tnbc
# File        : src/struct_kinase_tnbc/cli.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

from __future__ import annotations

import json
from pathlib import Path

import click
import pandas as pd

from .config import load_config
from .variants import prioritize_variants
from .xvg import read_xvg, summarize_xvg


@click.group()
def cli() -> None:
    """Utilities for the STRUCT-KINASE-TNBC workflow."""


@cli.command("validate-config")
@click.option("--config", "config_path", required=True, type=click.Path(exists=True))
def validate_config(config_path: str) -> None:
    config = load_config(config_path)
    click.echo(
        f"Valid configuration for {config['project']['id']} "
        f"({len(config['targets'])} targets)."
    )


@cli.command("prioritize-variants")
@click.option("--input", "input_path", required=True, type=click.Path(exists=True))
@click.option("--output", "output_path", required=True, type=click.Path())
@click.option(
    "--config",
    "config_path",
    default="config/study.yml",
    show_default=True,
    type=click.Path(exists=True),
)
def prioritize(input_path: str, output_path: str, config_path: str) -> None:
    config = load_config(config_path)
    settings = config["variant_scoring"]
    ranked = prioritize_variants(
        pd.read_csv(input_path),
        weights=settings["weights"],
        missing_value=settings["missing_value"],
    )
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    ranked.to_csv(destination, index=False)
    click.echo(f"Wrote {len(ranked)} ranked variants to {destination}.")


@cli.command("summarize-xvg")
@click.option("--input", "input_path", required=True, type=click.Path(exists=True))
@click.option("--output", "output_path", required=True, type=click.Path())
def xvg_summary(input_path: str, output_path: str) -> None:
    summary = summarize_xvg(read_xvg(input_path))
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    click.echo(f"Wrote XVG summary to {destination}.")


if __name__ == "__main__":
    cli()

