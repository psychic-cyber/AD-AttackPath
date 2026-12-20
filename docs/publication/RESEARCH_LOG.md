# AD-AttackPath — Research Log

**Project:** AD-AttackPath

**Institution:** King Fahd University of Petroleum and Minerals (KFUPM)

**Publication Development Started:** December 20, 2026

**Current Phase:** Phase 1 completed; Phase 2 pending.

---

## 1. Purpose

This document maintains a chronological record of research development, experimental verification, methodological decisions, and publication-related changes.

The log distinguishes verified results from proposed experiments and unresolved questions.

Research findings must remain traceable to the corresponding datasets, scripts, configuration settings, and output files.

## 2. Original Research Baseline

**Baseline tag:** `sec511-assignment-v1`

**Research topic:** Robustness of Active Directory attack-path ranking under incomplete graph visibility.

The original study investigated:

- RQ1: Structural exposure-ranking stability under uniform relationship masking.
- RQ2: Relationship-category sensitivity.
- RQ3: Machine learning estimation of complete-graph exposure from incomplete observed graphs.

The original assignment was submitted before the journal publication development process.

The submitted research version remains preserved through the baseline Git tag and retained assignment materials.

## 3. December 20, 2026 — Phase 1 Audit

### 3.1 Repository and environment

Verified the availability of the research scripts, experimental outputs, test suite, manuscript, and five local ADSynth datasets.

Recorded the Python and scientific-library versions.

The Git working tree was clean during the audit.

### 3.2 Automated tests

Executed the existing unit test suite.

**Result:** 26 tests passed.

### 3.3 Graph integrity

Validated five ADSynth graph realizations.

Node counts ranged from 1,107 to 1,113.

Relationship counts ranged from 7,084 to 7,189.

No duplicate node IDs or missing relationship endpoints were detected.

### 3.4 Privileged targets

Verified the four expected privileged groups in all five datasets.

All 20 SID-pattern checks passed.

### 3.5 Structural exposure and masking

Reviewed the security-aware relationship projection, directed structural exposure scoring, uniform masking, and relationship-specific masking implementations.

The existing study used 25 uniform masking runs and 100 relationship-category masking runs.

### 3.6 Machine learning dataset

Verified the enhanced ML dataset containing 88,250 observations.

Confirmed graph-level splits:

- Training: graph seeds 1–3.
- Validation: graph seed 4.
- Testing: graph seed 5.

No missing values or duplicate observation keys were detected.

### 3.7 Structural baseline reproduction

Recomputed validation and held-out test metrics from the retained enhanced ML dataset.

The results matched the saved experimental metrics.

### 3.8 Random Forest reproduction

Retrained the enhanced Random Forest using the original seven features and recorded hyperparameters.

Validation and test metrics matched the saved results to the displayed precision.

### 3.9 End-to-end dataset reproduction

Regenerated the enhanced ML dataset from the five retained ADSynth JSON files.

**Observations:** 88,250.

**Result:** Exact SHA-256 match with the original enhanced ML dataset.

**SHA-256:**

`027ec07b4a9690b6b00b826e28b03ae63f3f0b85212039d5091d0aa5a9cee585`

### 3.10 Phase 1 outcome

The scoped baseline audit was completed.

The existing experimental implementation provides a reproducible starting point for expanded research.

The audit did not establish journal acceptance readiness or independent ADSynth generator-level reproducibility.

**Detailed evidence:** `PHASE1_AUDIT_REPORT.md`

---

## 4. Research Limitations Identified

The following issues were identified for future investigation:

1. Limited number of independently generated graphs.
2. Only one held-out graph in the final ML evaluation.
3. Substantial graph-level exposure-distribution variation.
4. Repeated masking observations sharing candidate identities.
5. Simplified Active Directory relationship semantics.
6. Synthetic-only quantitative evaluation.
7. Feature redundancy and missing ablation experiments.
8. Incomplete generator-level reproducibility verification.

These findings must be considered when interpreting expanded experimental results.

## 5. Publication Development Requirements

The following research improvements were discussed with the prospective academic collaborator:

- Conduct a feature-ablation study.
- Evaluate the effects of adding and removing ML features.
- Identify feature sets associated with stronger performance.
- Expand the Related Work section toward approximately 50 relevant references.
- Prepare a revised journal manuscript after completing the research improvements.

The target journal, its ranking, publication fees, and formatting requirements remain subject to independent verification.

## 6. Phase 2 — Pending

**Topic:** Research Gap, Novelty, and Publication Contribution.

Planned activities:

- Review the existing research gap.
- Compare current contributions against relevant prior literature.
- Refine research questions.
- Define hypotheses for ablation and expanded evaluation.
- Establish measurable criteria for journal-level experimental improvements.

No Phase 2 experiments have been completed at the time of this entry.

---

## 7. Future Research Log Template

For each new research activity, record:

**Date:**

**Phase:**

**Research question or objective:**

**Dataset and graph seeds:**

**Script or implementation:**

**Configuration and parameters:**

**Baseline or comparison method:**

**Output files:**

**Verified results:**

**Interpretation:**

**Limitations:**

**Decision and next action:**

---

## 8. Research Integrity Principles

- Do not fabricate or manipulate experimental results.
- Preserve negative and inconclusive findings.
- Verify bibliographic references.
- Separate observed evidence from interpretations and hypotheses.
- Prevent training/test leakage.
- Preserve reproducibility information.
- Record methodological changes before interpreting new results.
- Maintain transparent research authorship and contributions.

---

**Log status:** Active — To be updated throughout journal publication development.