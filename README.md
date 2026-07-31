# STRUCT-KINASE-TNBC

[![Project Status: In Progress](https://img.shields.io/badge/status-in%20progress-f4a261)](ROADMAP.md)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB)](environment.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![CI](https://github.com/mtariqi/struct-kinase-tnbc/actions/workflows/ci.yml/badge.svg)](https://github.com/mtariqi/struct-kinase-tnbc/actions/workflows/ci.yml)

Integrative structural bioinformatics and molecular-dynamics analysis of **EGFR**
and **PTK2/FAK** inhibitor response in triple-negative breast cancer (TNBC).

> **Status — active development:** this repository currently contains the study
> design, reproducible scaffold, configuration, quality controls, and starter
> analysis code. It does not yet report completed docking or molecular-dynamics
> results.

## Research question

How do cancer-associated variants alter kinase stability, binding-pocket
geometry, molecular dynamics, and predicted inhibitor binding in EGFR and
PTK2/FAK?

## Workflow

1. Curate variants from TCGA/GDC and cBioPortal with documented provenance.
2. Prioritize experimental PDB structures; use AlphaFold models only where
   appropriate and retain pLDDT/PAE confidence information.
3. Prepare and relax wild-type and variant structures with Rosetta.
4. Validate docking by redocking co-crystallized ligands before screening.
5. Run replicated GROMACS simulations under consistent conditions.
6. Quantify RMSD, RMSF, radius of gyration, contacts, hydrogen bonds, pocket
   geometry, and comparative MM/PBSA estimates.
7. Integrate structural evidence into a sensitivity-tested Structural
   Resistance Score.

## Tool map

| Tool | Role |
|---|---|
| PyMOL | Structural alignment and publication figures |
| ChimeraX | Structure/confidence inspection and trajectory visualization |
| AlphaFold DB | Predicted structures and confidence metadata |
| Rosetta | Relaxation, variant modelling, stability and pose refinement |
| GROMACS | Replicated atomistic molecular dynamics |
| RDKit | Ligand standardization and conformer generation |
| MDAnalysis | Reproducible trajectory analysis |

## Quick start

```fish
git clone https://github.com/mtariqi/struct-kinase-tnbc.git
cd struct-kinase-tnbc
conda env create -f environment.yml
conda activate struct-kinase-tnbc
pip install -e .
pytest
```

Inspect and edit `config/study.yml`, then validate it:

```fish
struct-kinase validate-config --config config/study.yml
```

Prioritize a curated variant table:

```fish
struct-kinase prioritize-variants \
    --input data/metadata/example_variants.csv \
    --output results/tables/prioritized_variants.csv
```

Summarize a GROMACS RMSD `.xvg` file:

```fish
struct-kinase summarize-xvg \
    --input path/to/rmsd.xvg \
    --output results/tables/rmsd_summary.json
```

## Scientific safeguards

- Experimental ligand-bound structures take priority over predicted models.
- AlphaFold confidence is not experimental validation.
- Docking and Rosetta scores are not measured binding affinities.
- MD conclusions require independent replicates and convergence assessment.
- MM/PBSA values are reported as comparative estimates with uncertainty.
- Findings will be described as computational hypotheses until independently
  validated.

## Repository layout

```text
config/                 Study configuration
data/metadata/          Small, version-controlled metadata tables
docs/                   Protocol and data documentation
gromacs/mdp/            Versioned simulation parameter templates
notebooks/              Exploratory analyses
results/                Generated tables and figures
scripts/                Workflow entry scripts
src/struct_kinase_tnbc/ Reusable Python package
tests/                  Unit tests
```

Large structures, trajectories, checkpoints, and derived simulation files are
excluded from Git. Each analysis must retain source identifiers, checksums,
software versions, random seeds, and simulation parameters.

## Citation

Citation metadata is provided in [`CITATION.cff`](CITATION.cff). Please cite the
archived release rather than the moving development branch once a DOI becomes
available.

## License

Code is released under the [MIT License](LICENSE). Third-party datasets,
software, structures, and model weights retain their original terms.

