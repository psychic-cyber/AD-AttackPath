# Phase 1 — Research Baseline and Reproducibility Audit


**Project:** AD-AttackPath

**Research Title:** Robustness of Active Directory Attack-Path Ranking Under Incomplete Graph Visibility: An Empirical Study Using Synthetic Attack Graphs

**Institution:** King Fahd University of Petroleum and Minerals (KFUPM)

**Audit Date:** December 20, 2026

**Status:** Completed — Scoped Baseline Audit


---

## 1. Audit Objectives

This audit evaluated the existing research implementation before extending the project toward journal publication.

The objectives were to:

1. Verify repository structure and dataset availability.
2. Validate the integrity of five synthetic ADSynth graphs.
3. Review structural exposure scoring and relationship-masking implementations.
4. Verify privileged-target identification.
5. Inspect machine learning features and graph-level dataset splits.
6. Reproduce saved structural baseline and Random Forest evaluation metrics.
7. Regenerate the enhanced machine learning dataset from the retained ADSynth JSON files.
8. Identify methodological limitations requiring further investigation.

The audit was conducted without modifying the original research implementation or experimental datasets.

## 2. Research Baseline

The original SEC511 assignment version is preserved through the Git tag:

`sec511-assignment-v1`

The existing study investigates the robustness of structural exposure rankings under incomplete Active Directory graph visibility.

The research uses two complementary experimental settings:

- **RQ1 and RQ2:** Uniform and relationship-specific visibility masking on one synthetic reference graph.
- **RQ3:** Machine learning evaluation using five synthetic graph realizations, with graph-level training, validation, and testing.

The supplementary Windows Server and Kali Linux environment is documented separately and is not treated as empirical validation of the synthetic graph results.

## 3. Software Environment

The following installed versions were verified:

| Component | Version |
|---|---|
| Python | 3.12.16 |
| NetworkX | 3.7 |
| NumPy | 2.5.5 |
| Pandas | 3.1.2 |
| Scikit-learn | 1.9.1 |
| SciPy | 1.18.1 |
| Matplotlib | 3.11.2 |

The virtual environment did not contain an importable `pip` module during the audit. This did not prevent execution of the existing tests or ML reproduction checks.

## 4. Automated Testing

The existing test suite was executed using:

`python -m unittest discover -s tests -v`

**Result:** 26 tests passed, with no reported failures or errors.

The tests covered graph construction, ML dataset integrity, structural exposure ranking, relationship filtering, and relationship-specific masking.

Passing unit tests does not independently establish complete methodological correctness.

## 5. Synthetic Dataset Integrity

Five retained ADSynth JSON datasets were successfully loaded through the existing graph loader.

| Graph | Nodes | Relationships | Duplicate node IDs | Missing endpoints |
|---|---:|---:|---:|---:|
| Seed 1 | 1,107 | 7,128 | 0 | 0 |
| Seed 2 | 1,110 | 7,157 | 0 | 0 |
| Seed 3 | 1,113 | 7,111 | 0 | 0 |
| Seed 4 | 1,110 | 7,189 | 0 | 0 |
| Seed 5 | 1,110 | 7,084 | 0 | 0 |

The verified node range was 1,107–1,113, and the relationship range was 7,084–7,189.

Each JSON dataset had a distinct SHA-256 checksum.

These checks establish basic graph integrity but do not independently establish that the original ADSynth generation procedure can reproduce the same files.

## 6. Privileged-Target Verification

The following privileged groups were discovered in all five datasets:

| Node ID | Group |
|---|---|
| 40 | Administrators |
| 68 | Schema Admins |
| 69 | Enterprise Admins |
| 70 | Domain Admins |

All 20 group-level SID-pattern checks passed.

These checks validate expected identifier patterns and group names, not actual privilege escalation feasibility.

Although fixed IDs are valid for the five retained graphs, future expanded experiments should use dynamic privileged-target discovery.

## 7. Structural Exposure and Visibility Masking

The security projection includes nine relationship types:

- MemberOf
- GenericAll
- GenericWrite
- WriteDacl
- WriteOwner
- AdminTo
- AddMember
- AddSelf
- ForceChangePassword

The implementation preserves graph nodes and selected directed relationships.

Structural exposure is defined as:

\[
S(v) =
\begin{cases}
R(v)/(1+d_{\min}(v)), & R(v)>0,\\
0, & R(v)=0.
\end{cases}
\]

Here, \(R(v)\) is the number of reachable privileged targets, and \(d_{\min}(v)\) is the shortest directed distance to a reachable privileged target.

The code uses reversed-graph shortest-path traversal to calculate distances efficiently.

The scoring model is a structural exposure proxy rather than evidence of an executable attack path.

### RQ1 — Uniform Visibility Masking

The implementation uses:

- One reference graph.
- Five masking rates: 0%, 10%, 20%, 30%, and 40%.
- Five masking seeds: 11, 22, 33, 44, and 55.
- A total of 25 masking runs.

The evaluated masking procedure operates on the security-aware graph projection.

### RQ2 — Relationship-Specific Masking

Four categories were evaluated:

1. Membership.
2. ACL Permissions.
3. Administrative.
4. Group Modification.

The design includes 100 masking runs across categories, rates, and masking seeds.

Only eligible edges belonging to the selected category are withheld.

### Additional observations

The uniform masking helper does not explicitly sort edge identifiers before random sampling. Its reproducibility may therefore depend on graph construction and iteration order.

The Top-20 ranking uses deterministic node-ID tie-breaking, which should be considered when interpreting ranking overlap.

## 8. Machine Learning Dataset

The enhanced dataset contained:

**88,250 observations across five graph realizations.**

| Graph | Split | Observations |
|---|---|---:|
| Seed 1 | Training | 17,575 |
| Seed 2 | Training | 17,650 |
| Seed 3 | Training | 17,725 |
| Seed 4 | Validation | 17,650 |
| Seed 5 | Held-out test | 17,650 |

The dataset contained 13 columns, including seven predictive features.

No missing values or duplicate observation keys were found.

The seven predictive features were:

1. In-degree.
2. Out-degree.
3. User indicator.
4. Group indicator.
5. Observed structural exposure score.
6. Observed reachable privileged-target count.
7. Observed nearest privileged-target distance.

The prediction target was the complete-graph structural exposure score.

Feature generation was based on observed incomplete graphs, while target values came from the corresponding complete reference graphs.

No direct target-as-feature leakage was identified in the inspected implementation. However, this does not constitute a comprehensive proof that all forms of leakage or dependence have been excluded.

## 9. Exposure Distribution Variation

The proportion of unique candidates with positive reference exposure differed substantially across graph realizations.

| Graph | Positive candidates | Total candidates | Positive rate |
|---|---:|---:|---:|
| Seed 1 | 154 | 703 | 21.91% |
| Seed 2 | 4 | 706 | 0.57% |
| Seed 3 | 198 | 709 | 27.93% |
| Seed 4 | 31 | 706 | 4.39% |
| Seed 5 | 92 | 706 | 13.03% |

This variation indicates substantial differences in the reference-exposure distributions of the evaluated graphs.

The effect of this distribution shift on model generalization requires further experiments.

## 10. Structural Baseline Reproduction

The structural baseline metrics were independently recalculated from the enhanced ML dataset.

| Metric | Validation | Held-out test |
|---|---:|---:|
| MAE | 0.021860245515 | 0.065639754485 |
| RMSE | 0.177504117354 | 0.286214727090 |
| Spearman | 0.800015892251 | 0.751963279693 |

The recalculated values matched the saved experimental results to the displayed precision.

## 11. Random Forest Reproduction

The enhanced Random Forest model was retrained using:

- 100 estimators.
- Maximum depth of 10.
- Minimum leaf size of 5.
- Random state 42.
- Seven observed-graph predictive features.

The training set contained 42,360 observations.

Each evaluation split contained 14,120 observations after excluding the 0% masking condition.

| Metric | Validation | Held-out test |
|---|---:|---:|
| MAE | 0.114756928489 | 0.136308107751 |
| RMSE | 0.203949649411 | 0.274573443408 |
| Spearman | 0.277254542076 | 0.469672092493 |

The reproduced values matched the saved results to the displayed precision.

The structural baseline achieved lower MAE and higher Spearman correlation on both evaluation graphs. Random Forest achieved a slightly lower RMSE on the held-out test graph.

These results do not establish general superiority of either method across unseen graph distributions.

## 12. End-to-End Enhanced Dataset Reproduction

The enhanced feature-generation pipeline was executed using the retained raw ADSynth JSON datasets.

The regenerated CSV was written to a temporary directory, preserving the original research file.

**Regenerated observations:** 88,250.

Original dataset SHA-256:

`027ec07b4a9690b6b00b826e28b03ae63f3f0b85212039d5091d0aa5a9cee585`

Regenerated dataset SHA-256:

`027ec07b4a9690b6b00b826e28b03ae63f3f0b85212039d5091d0aa5a9cee585`

**Result: Exact byte-for-byte match.**

The working tree remained clean after reproduction.

This verifies deterministic regeneration of the enhanced ML dataset from the retained raw JSON inputs under the audited environment. It does not verify regeneration of those JSON files from the original ADSynth generator.

## 13. Remaining Methodological Limitations

The following issues require attention before journal submission:

1. Only one held-out graph was used for the final ML evaluation.
2. Graph-level positive-exposure distributions vary substantially.
3. Multiple masking observations share the same candidate identity and reference target.
4. Structural reachability simplifies conditional AD permission semantics.
5. Quantitative experiments use synthetic graphs rather than production AD observations.
6. The requested feature-ablation study has not yet been implemented.
7. Original ADSynth generator-level reproducibility remains unverified.
8. Uniform masking should be assessed for reproducibility across environments.
9. The current ML feature set contains mathematically related predictors.
10. Statistical uncertainty should be assessed at appropriate graph-level units.

These are research limitations and improvement opportunities, not evidence that the existing results are fabricated or invalid.

## 14. Audit Conclusion

The scoped Phase 1 audit confirmed that the retained datasets pass basic structural checks, the existing 26 automated tests pass, the structural and Random Forest metrics can be reproduced, and the enhanced ML dataset can be regenerated byte-for-byte from the retained raw ADSynth JSON inputs.

The existing implementation provides a reproducible experimental baseline for further research.

However, journal publication readiness remains dependent on a clear research contribution, expanded independent-graph evaluation, feature ablation, statistical validation, literature review, and additional methodological checks.

**Phase 1 outcome:** Baseline audit completed within the documented scope.

**Next phase:** Research gap, novelty, and publication contribution assessment.