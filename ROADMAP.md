# Roadmap

## Phase 0 — Repository scaffold

- [x] Define research question and scientific safeguards
- [x] Add reproducible Python package, configuration, tests, and CI
- [x] Add GROMACS parameter templates
- [ ] Register environment and hardware provenance

## Phase 1 — Data and structures

- [ ] Freeze variant inclusion/exclusion criteria
- [ ] Curate TNBC, breast-cancer, and comparator variants separately
- [ ] Select PDB structures and record experimental quality
- [ ] Evaluate AlphaFold pLDDT and PAE where predicted structures are used
- [ ] Curate ligands and measured bioactivity endpoints

## Phase 2 — Structure preparation and docking

- [ ] Prepare wild-type structures
- [ ] Generate Rosetta variant ensembles
- [ ] Validate docking by crystallographic redocking
- [ ] Refine and cluster supported poses

## Phase 3 — Molecular dynamics

- [ ] Complete a three-replicate 50 ns pilot
- [ ] Assess equilibration and between-replicate convergence
- [ ] Expand selected systems to 100–200 ns
- [ ] Calculate comparative MM/PBSA estimates with uncertainty

## Phase 4 — Integration and reporting

- [ ] Construct Structural Resistance Score
- [ ] Perform weight-sensitivity and bootstrap analyses
- [ ] Integrate with the RTK/NRTK Composite Target Score
- [ ] Freeze a reproducible release and archive it
- [ ] Prepare manuscript figures and methods

