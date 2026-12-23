#!/usr/bin/env bash
# ==============================================================================
# Project     : struct-kinase-tnbc
# File        : scripts/run_gromacs_stage.sh
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

set -euo pipefail

if [[ $# -ne 4 ]]; then
  echo "Usage: $0 <stage-name> <mdp> <coordinates> <topology>"
  exit 2
fi

stage_name="$1"
mdp_file="$2"
coordinate_file="$3"
topology_file="$4"

command -v gmx >/dev/null || {
  echo "Error: gmx is not available in PATH."
  exit 127
}

gmx grompp \
  -f "$mdp_file" \
  -c "$coordinate_file" \
  -p "$topology_file" \
  -o "${stage_name}.tpr" \
  -maxwarn 0

gmx mdrun -deffnm "$stage_name"

