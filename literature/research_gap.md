# SEC511 — Literature Review and Research Gap

**Working Title:** Robustness of Active Directory Attack-Path Risk Ranking Under Incomplete Graph Visibility

**Status:** Revised research foundation — December 2026

## 1. Research Background

Active Directory (AD) security environments contain interconnected users, computers, groups, organizational units, and access-control relationships. Graph-based security analysis represents these objects and relationships to identify potential paths toward privileged resources and support defensive prioritization.

However, an observed Active Directory graph may not capture every relationship present in the underlying environment. Incomplete collection, unavailable permissions, and missing relationship observations can affect graph reachability, shortest-path calculations, and the resulting prioritization of security-relevant nodes.

This research investigates how controlled relationship visibility loss affects structural exposure rankings in synthetic Active Directory graphs.

The term *structural exposure* refers to a graph-derived proxy based on reachability and distance to selected privileged groups. It does not represent a validated probability of compromise or exploitation.

## 2. Related Work

### 2.1 Synthetic Active Directory Graph Generation

Nguyen et al. introduced ADSynth, a synthetic Active Directory attack-graph generator designed to reproduce organizational structures and security-relevant misconfigurations [1].

ADSynth provides the experimental foundation for this study by enabling multiple synthetic graph realizations under controlled generation configurations.

### 2.2 Attack-Path Prioritization and Defensive Optimization

Zhang et al. investigated limitations of shortest-path-based attack-path management and proposed a connection-based choke-point metric [2].

Their work motivates careful evaluation of ranking stability rather than assuming shortest-path-based prioritization is always reliable.

Nguyen et al. introduced an α-metagraph representation for Active Directory defense that models dependencies between permissions and security relationships [3].

Zhang et al. also investigated anytime algorithms for defensive partitioning of Active Directory attack graphs [4].

These studies address defensive prioritization, permission dependencies, and graph modification.

However, defensive removal of a permission is conceptually different from an existing permission being absent from an observed graph.

### 2.3 Attack-Graph Analysis and Incomplete Information

Zeng et al. surveyed attack-graph analysis methods from the perspective of data and knowledge processing [5].

Palma et al. investigated progressive attack-graph generation using partial graphs and statistical quality measures [6].

Research on attack-tree attribute evaluation has also examined incomplete information in quantitative security models [7].

Zenitani provided an explanatory review of attack-graph analysis concepts and methodological considerations [8].

These studies establish that partial security models, graph uncertainty, and incomplete information are relevant research topics.

Nevertheless, the exact experimental setting of relationship-specific observation loss in synthetic Active Directory exposure-ranking analysis requires separate evaluation.

## 3. Research Gap

Existing literature investigates attack-graph generation, attack-path prioritization, defensive edge removal, permission dependencies, and incomplete security models.

This study focuses on a narrower empirical question:

**How robust are privileged-target structural exposure rankings when security-relevant relationships are missing from an observed Active Directory graph?**

The distinction between observational incompleteness and actual permission removal is central to the research design.

In this study, missing relationships are removed only from the observed graph. The complete reference graph remains unchanged.

The study does not claim that incomplete attack graphs or graph uncertainty are previously unexplored topics.

Instead, it contributes a controlled comparison of ranking stability, relationship-category sensitivity, and graph-derived machine learning under a defined synthetic Active Directory setting.

The novelty claim remains bounded by the reviewed literature and requires final full-text verification.

## 4. Research Questions

**RQ1 — Ranking Stability**

How does controlled relationship visibility loss affect agreement between observed-graph and complete-graph structural exposure rankings?

**RQ2 — Relationship-Specific Sensitivity**

How do missing membership, ACL-permission, administrative, and group-modification relationships differently affect reachability and ranking stability?

**RQ3 — Machine Learning Comparison**

Can graph-derived machine learning features improve complete-graph structural exposure estimation compared with direct scoring of incomplete observed graphs?

## 5. Experimental Methodology

### 5.1 Synthetic Graph Dataset

Five ADSynth graph realizations were generated using a common configuration and different random seeds.

The graphs contain approximately 1,100 nodes and 7,000 relationships each.

Four privileged groups were identified using name-based discovery and SID-pattern verification:

- Administrators
- Domain Admins
- Enterprise Admins
- Schema Admins

SID-pattern verification identifies expected privileged-group identifiers but does not independently validate exploitability.

### 5.2 Graph Representation

The original ADSynth relationships were represented using directed multigraphs.

A security-aware relationship projection selected a subset of relationships for structural exposure analysis.

This projection simplifies Active Directory permission semantics and does not fully reproduce all conditional or dependency-aware attack transitions.

### 5.3 Incomplete Visibility Simulation

Controlled edge masking was performed at missing-relationship rates of 0%, 10%, 20%, 30%, and 40%.

Five masking seeds were used for repeated experiments.

The complete reference graphs were preserved while observed graph relationships were selectively withheld.

Relationship-specific experiments examined membership, ACL permissions, administrative relationships, and group-modification relationships.

### 5.4 Structural Exposure Scoring

Candidate nodes were evaluated using privileged-target reachability and nearest-target distance.

The scoring function was:

S(v) = R(v) / (1 + d_min(v))

where R(v) represents the number of reachable privileged targets and d_min(v) is the nearest privileged-target distance.

Unreachable candidates receive a score of zero.

This is a structural prioritization proxy, not an independently validated measure of attack success probability.

### 5.5 Machine Learning Evaluation

The machine learning dataset contained 88,250 repeated candidate observations across five synthetic graphs and 25 masking conditions per graph.

A graph-level split was used:

- Training: Seeds 1–3
- Validation: Seed 4
- Held-out testing: Seed 5

Random Forest models were evaluated using degree-based and target-aware observed-graph features.

A residual-learning variant was also evaluated.

The primary comparison used the direct observed-graph structural exposure score as the baseline.

The final held-out evaluation focused on 10–40% missing-relationship conditions.

## 6. Empirical Findings

### 6.1 Cross-Graph Exposure Variation

The proportion of candidates with nonzero complete-graph structural exposure varied substantially across graph realizations.

Observed positive-exposure rates ranged from approximately 0.57% to 27.93%.

This indicates substantial variation in the structural exposure labels despite the use of a common synthetic generation configuration.

### 6.2 Ranking Robustness

Uniform relationship masking affected ranking agreement and privileged-target reachability.

Relationship-specific experiments showed that membership-edge masking had a stronger observed effect on the selected ranking and reachability metrics than several other relationship categories under the tested conditions.

These findings depend on the chosen relationship projection, masking strategy, scoring function, and synthetic graphs.

### 6.3 Held-Out Machine Learning Comparison

On the held-out Seed 5 graph, under 10–40% missing relationships, the following results were obtained:

| Metric | Structural Baseline | Enhanced Random Forest |
|---|---:|---:|
| Mean Absolute Error | 0.06564 | 0.13631 |
| Root Mean Squared Error | 0.28621 | 0.27457 |
| Spearman Correlation | 0.75196 | 0.46967 |

The structural baseline achieved lower average absolute error and stronger ranking agreement.

The enhanced Random Forest achieved slightly lower root mean squared error.

Therefore, the experiments do not support a general claim that the evaluated machine learning approach outperforms direct structural scoring.

### 6.4 Positive-Exposure Analysis

Candidate-level diagnostic analysis revealed different trade-offs.

The structural baseline produced no false-positive exposure classifications under the zero-score threshold but missed some positive-exposure observations.

The enhanced Random Forest achieved higher recall under the same threshold while producing substantially more false positives.

These classification metrics are diagnostic properties of thresholded structural scores, not calibrated compromise-detection performance.

## 7. Limitations

The study has several limitations.

1. All evaluated environments were generated synthetically using ADSynth.
2. Only five graph realizations were used, limiting generalization claims.
3. The security relationship projection does not model every Active Directory permission dependency.
4. Missing relationships were simulated through controlled edge deletion rather than empirically measured collection failures.
5. Privileged-target identities were assumed discoverable even under incomplete relationship visibility.
6. Machine learning labels were derived from the same structural scoring framework used in the baseline.
7. Repeated masked observations of the same candidate are not statistically independent.
8. The study does not establish real-world exploitability, compromise probability, or remediation effectiveness.

## 8. Research Contribution

This research contributes a reproducible experimental framework for examining the effects of incomplete Active Directory relationship visibility on structural exposure prioritization.

The empirical contributions include:

- Controlled uniform and relationship-specific visibility-loss experiments.
- Measurement of ranking stability and privileged-target reachability changes.
- Cross-graph analysis of structural exposure variability.
- Graph-level comparison of structural scoring and machine learning estimators.
- Documentation of prediction-error and exposure-classification trade-offs.

The results support a bounded empirical conclusion rather than a claim of universal algorithmic superiority.

## 9. References

[1] N. L. Nguyen et al., “ADSynth: Synthesizing Realistic Active Directory Attack Graphs,” DSN, 2024. DOI: 10.1109/DSN58291.2024.00021.

[2] Y. Zhang et al., “Rethinking Attack Path Management: A New Metric for Choke Points in Attack Graphs,” IEEE CSF, 2025. DOI: 10.1109/CSF64896.2025.00018.

[3] N. L. Nguyen et al., “Scalable Active Directory Defense with α-Metagraph,” RAID, 2025. DOI: 10.1109/RAID67961.2025.00073.

[4] Y. Zhang et al., “Practical Anytime Algorithms for Judicious Partitioning of Active Directory Attack Graphs,” IJCAI, 2024. DOI: 10.24963/ijcai.2024/782.

[5] J. Zeng et al., “Survey of Attack Graph Analysis Methods from the Perspective of Data and Knowledge Processing,” Security and Communication Networks, 2019. DOI: 10.1155/2019/2031063.

[6] A. Palma et al., “Progressive attack graph: a technique for scalable and adaptive attack graph generation,” International Journal of Information Security, 2025. DOI: 10.1007/s10207-025-01125-w.

[7] “Attribute evaluation on attack trees with incomplete information,” Computers & Security, 2020. DOI: 10.1016/j.cose.2019.101630.

[8] K. Zenitani, “Attack graph analysis: An explanatory guide,” Computers & Security, 2023. DOI: 10.1016/j.cose.2022.103081.

**Bibliographic note:** Final IEEE-formatted references, author lists, publication metadata, and full-text methodological comparisons require a final source audit before submission.
