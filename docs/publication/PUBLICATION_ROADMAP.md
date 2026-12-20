# AD-AttackPath — Journal Publication Roadmap

**Research Title:** Robustness of Active Directory Attack-Path Ranking Under Incomplete Graph Visibility: An Empirical Study Using Synthetic Attack Graphs

**Institution:** King Fahd University of Petroleum and Minerals (KFUPM)

**Research Lead:** Zaeem Ahmad

**Academic Collaborator:** Ma'am Sana (Prospective)

**Publication Development Started:** December 20, 2026

**Current Status:** Phase 1 completed — Phase 2 next

**Original Research Baseline:** `sec511-assignment-v1`

---

## 1. Research Objective

The objective is to extend the existing SEC511 research project into a scientifically rigorous, reproducible, and journal-submission-ready study.

The research investigates how incomplete Active Directory graph visibility affects structural exposure estimation, privileged-target reachability, ranking stability, and machine learning generalization.

The publication extension will focus on identifying meaningful research contributions rather than merely increasing the number of experiments or improving a particular model's reported metrics.

All experimental findings must remain reproducible, accurately interpreted, and supported by retained evidence.

## 2. Publication Development Principles

1. Preserve the original assignment baseline.
2. Maintain the existing Git repository and `main` branch.
3. Verify experimental implementations before extending them.
4. Establish research novelty before committing to major experiments.
5. Use reproducible datasets, seeds, configurations, and evaluation protocols.
6. Prevent training, validation, and test leakage.
7. Compare machine learning methods against transparent structural baselines.
8. Preserve negative, inconclusive, and unsuccessful experimental results.
9. Verify all academic references and bibliographic metadata.
10. Do not claim journal acceptance or publication before official confirmation.

## 3. Ten-Phase Publication Plan

### Phase 1 — Research Baseline and Code Audit

**Status:** COMPLETED — Scoped Audit

**Objective:** Establish a verified experimental baseline.

**Completed activities:**

- Repository inventory and dependency verification.
- Execution of 26 automated tests.
- Basic integrity checks on five ADSynth datasets.
- Verification of privileged-target identifiers and SID patterns.
- Review of structural exposure scoring and visibility masking.
- Review of ML feature generation and graph-level splits.
- Structural baseline metric reproduction.
- Random Forest metric reproduction.
- Enhanced ML dataset regeneration from retained raw JSON files.
- Exact SHA-256 comparison of regenerated and original enhanced datasets.

**Deliverables:**

- `PHASE1_AUDIT_REPORT.md`
- `RESEARCH_LOG.md`
- Verified experimental baseline.

**Remaining limitations:** ADSynth generator-level reproduction and broader methodological validation remain open research tasks.

**Completion criterion:** Scoped baseline checks documented with evidence and unresolved issues explicitly recorded.

---

### Phase 2 — Research Gap, Novelty, and Contribution

**Status:** NOT STARTED

**Objective:** Establish a defensible publication contribution.

**Planned activities:**

- Analyze the existing research gap.
- Compare the current work with relevant published research.
- Identify methodological limitations and opportunities.
- Refine research questions and hypotheses.
- Determine whether feature ablation and expanded graph evaluation provide sufficient novelty.
- Discuss the proposed research direction with the academic collaborator.

**Deliverables:**

- Research gap assessment.
- Refined research questions.
- Publication contribution statement.
- Proposed experimental hypotheses.

**Completion criterion:** A clearly articulated contribution supported by relevant prior work and an approved experimental direction.

---

### Phase 3 — Expanded Literature Review

**Status:** NOT STARTED

**Objective:** Build a rigorous literature foundation.

**Planned activities:**

- Identify approximately 50 relevant academic references, as requested by the prospective collaborator.
- Verify authors, titles, venues, publication years, and DOIs.
- Study Active Directory attack graphs and defense.
- Study incomplete graph visibility and uncertainty.
- Study structural risk and exposure ranking.
- Study graph-based machine learning and feature ablation.
- Identify methodological differences and unresolved research questions.
- Expand the literature comparison matrix.

**Deliverables:**

- Verified bibliography.
- Expanded literature matrix.
- Structured Related Work draft.

**Completion criterion:** References are relevant, verified, critically synthesized, and connected to the research contribution.

---

### Phase 4 — Ablation Study Design

**Status:** NOT STARTED

**Objective:** Design controlled feature-ablation experiments.

**Existing features:**

1. In-degree.
2. Out-degree.
3. User indicator.
4. Group indicator.
5. Observed structural exposure score.
6. Observed reachable privileged-target count.
7. Observed nearest privileged-target distance.

**Planned activities:**

- Define feature-removal experiments.
- Define meaningful feature-group comparisons.
- Investigate justified additional graph-derived features.
- Specify model configurations and baselines.
- Establish graph-level training and evaluation procedures.
- Select evaluation metrics and uncertainty estimates.
- Document hypotheses before inspecting new results.

**Deliverables:**

- Ablation experimental protocol.
- Feature-set definitions.
- Reproducibility configuration.

**Completion criterion:** A complete, reproducible experimental plan with appropriate controls.

---

### Phase 5 — Ablation Study Implementation

**Status:** NOT STARTED

**Objective:** Execute the approved ablation experiments.

**Planned activities:**

- Extend the existing ML pipeline.
- Train models using controlled feature subsets.
- Compare individual and grouped feature contributions.
- Evaluate MAE, RMSE, and Spearman correlation.
- Compare all relevant configurations against the structural baseline.
- Retain results from unsuccessful configurations.
- Generate reproducible result tables and figures.

**Deliverables:**

- Ablation scripts.
- Experimental CSV/JSON outputs.
- Feature-comparison tables.
- Ablation figures.
- Experimental interpretation.

**Completion criterion:** All planned ablation experiments executed, validated, and documented.

---

### Phase 6 — Expanded ML and Cross-Graph Evaluation

**Status:** NOT STARTED

**Objective:** Strengthen generalization evidence beyond the original five-graph study.

**Planned activities:**

- Generate additional independent ADSynth graphs.
- Verify graph generation configurations and target discovery.
- Evaluate multiple held-out graph realizations.
- Investigate graph-level distribution shift.
- Compare justified ML estimators and structural baselines.
- Maintain strict graph-level data separation.
- Assess performance under multiple visibility-loss conditions.

**Deliverables:**

- Expanded synthetic graph dataset.
- Cross-graph evaluation results.
- Model comparison tables.
- Generalization analysis.

**Completion criterion:** Expanded experiments provide independently replicated evidence with documented limitations.

---

### Phase 7 — Statistical Analysis and Robustness Validation

**Status:** NOT STARTED

**Objective:** Evaluate reliability and uncertainty of experimental findings.

**Planned activities:**

- Analyze between-graph performance variation.
- Analyze masking-seed variability.
- Estimate appropriate confidence intervals.
- Compare error distributions.
- Examine class imbalance and exposure prevalence.
- Evaluate robustness of ranking metrics.
- Investigate failure cases.
- Verify statistical assumptions and dependence structures.

**Deliverables:**

- Statistical analysis scripts.
- Robustness tables and figures.
- Uncertainty estimates.
- Updated threats-to-validity assessment.

**Completion criterion:** Major conclusions supported by appropriate uncertainty analysis and independent experimental units.

---

### Phase 8 — Journal Manuscript Development

**Status:** NOT STARTED

**Objective:** Prepare the expanded research manuscript.

**Planned activities:**

- Refine the title, abstract, and introduction.
- Integrate the expanded literature review.
- Describe the complete experimental methodology.
- Present feature-ablation results.
- Present expanded cross-graph evaluations.
- Include statistical analysis and uncertainty.
- Discuss findings and limitations.
- Explain reproducibility and ethical considerations.
- Prepare journal-quality figures and tables.

**Deliverables:**

- Complete journal manuscript draft.
- Verified bibliography.
- Final research figures and tables.
- Reproducibility documentation.

**Completion criterion:** Manuscript claims traceable to verified research evidence.

---

### Phase 9 — Academic Review and Journal Selection

**Status:** NOT STARTED

**Objective:** Validate scientific and submission readiness.

**Planned activities:**

- Obtain technical feedback from the academic collaborator.
- Review research novelty and methodological quality.
- Verify manuscript claims against experimental outputs.
- Check citation accuracy and originality.
- Finalize authorship and contribution statements.
- Identify an appropriate peer-reviewed journal.
- Verify journal scope, indexing, quartile, fees, and policies.
- Apply the official journal manuscript template.
- Complete required ethics and AI-use disclosures.

**Deliverables:**

- Reviewed manuscript.
- Verified target journal.
- Final author and contribution information.
- Submission-ready supporting materials.

**Completion criterion:** Manuscript and submission requirements approved by the research authors.

---

### Phase 10 — Journal Submission and Peer Review

**Status:** NOT STARTED

**Objective:** Submit the research to a legitimate peer-reviewed journal.

**Planned activities:**

- Prepare the final manuscript and supplementary materials.
- Prepare the cover letter.
- Complete required author declarations.
- Submit through the official journal system.
- Retain official submission confirmation.
- Respond to editorial and reviewer feedback.
- Revise the manuscript where scientifically justified.

**Deliverables:**

- Official journal submission record.
- Reviewer-response documentation when applicable.
- Revised manuscript versions.

**Completion criterion:** Official submission completed and documented. Peer-review revisions continue as required.

**Note:** Submission does not guarantee acceptance or publication.

---

## 4. Current Progress Tracker

| Phase | Description | Status |
|---|---|---|
| 1 | Research Baseline and Code Audit | Completed |
| 2 | Research Gap and Novelty | Next |
| 3 | Expanded Literature Review | Pending |
| 4 | Ablation Study Design | Pending |
| 5 | Ablation Study Implementation | Pending |
| 6 | Expanded ML Evaluation | Pending |
| 7 | Statistical Robustness Validation | Pending |
| 8 | Journal Manuscript Development | Pending |
| 9 | Academic Review and Journal Selection | Pending |
| 10 | Journal Submission and Peer Review | Pending |

## 5. Research Evidence Management

All future experiments should record:

- Research objective and hypothesis.
- Dataset and graph generation parameters.
- Random seeds.
- Source-code revision or Git commit.
- Feature definitions.
- Model hyperparameters.
- Training, validation, and testing protocol.
- Baseline comparison.
- Evaluation metrics.
- Result files and figure locations.
- Statistical uncertainty.
- Interpretation and limitations.

Experimental results should not be overwritten without preserving the previous version or a traceable record.

The `RESEARCH_LOG.md` file will serve as the chronological record of research activities and decisions.

## 6. Publication Readiness Criteria

Before journal submission, the project should demonstrate:

- A clearly defined and literature-supported research contribution.
- Reproducible experimental procedures.
- Appropriate graph-level evaluation.
- Controlled feature-ablation results.
- Meaningful baseline comparisons.
- Statistically defensible conclusions.
- Accurate academic citations.
- Transparent limitations.
- Verified authorship and research contributions.
- Compliance with the selected journal's submission requirements.

## 7. Research Integrity and Scope

The research uses synthetic Active Directory graphs for quantitative experiments.

Structural exposure and reachability are model-dependent proxies and must not be interpreted as confirmed exploitation paths or real-world compromise probabilities.

The supplementary Windows Server and Kali Linux environment is a separate practical component.

Research findings must not be exaggerated beyond the evaluated graph configurations, visibility-loss models, and experimental conditions.

---

**Roadmap Status:** Active

**Next Milestone:** Phase 2 — Research Gap, Novelty, and Publication Contribution.