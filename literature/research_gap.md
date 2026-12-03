# SEC 511 — Preliminary Literature Review and Research Gap

**Working Title:** Robustness of Active Directory Attack-Path Risk Ranking Under Incomplete Graph Visibility

**Status:** Preliminary literature review — December 2026

## 1. Research Background

Active Directory (AD) environments contain interconnected users, groups, computers, organizational units, and access-control relationships. Graph-based security analysis represents these relationships to help defenders identify potential privilege-escalation paths and prioritize remediation.

However, an observed AD graph may not contain every relationship present in the underlying environment. Missing observations can affect path discovery, reachability estimates, and the prioritization of security-relevant relationships.

## 2. Related Work

Nguyen et al. (2024) introduced ADSynth, a synthetic Active Directory attack-graph generator designed to produce realistic organizational structures and security misconfigurations. ADSynth provides a reproducible foundation for evaluating graph-analysis methods [1].

Zhang et al. (2025) investigated limitations of shortest-path-based attack-path management and proposed a connection-based choke-point metric. Their work demonstrates that shortest-path prioritization can produce unstable or suboptimal defensive outcomes [2].

Nguyen et al. (2025) proposed an α-metagraph model that captures dependencies between Active Directory permissions and policy-defined relationships, improving defensive analysis compared with conventional node-to-node representations [3].

Zhang et al. (2024) investigated defensive edge-removal optimization for reducing connectivity between low-privileged sources and high-privileged targets [4].

Earlier attack-graph research also studied uncertain edge existence and probabilistic reachability, demonstrating that graph uncertainty is an established research area [5].

## 3. Candidate Research Gap

The reviewed literature motivates further empirical investigation of how incomplete observations affect Active Directory attack-path prioritization.

This study proposes to evaluate controlled missing-edge scenarios using synthetic AD graphs, distinguishing observational incompleteness from actual permission removal.

The precise novelty claim remains provisional until a more comprehensive review of related studies is completed.

## 4. Proposed Research Questions

**RQ1:** How does relationship visibility loss affect the stability of Active Directory attack-path risk rankings?

**RQ2:** Are certain AD relationship categories more influential than others when missing from an observed graph?

**RQ3:** Can graph-derived machine learning features improve ranking agreement with a complete-graph reference compared with traditional graph-based baselines?

## 5. Proposed Experimental Method

1. Generate multiple synthetic Active Directory graphs using ADSynth and record generator versions, configurations, and random seeds.
2. Establish reference risk rankings using complete graphs and explicitly defined security-relevant relationship semantics.
3. Simulate controlled visibility loss by withholding selected edges from observed graphs without modifying the complete reference graphs.
4. Compare shortest-path-based and structural ranking baselines against machine learning approaches.
5. Evaluate ranking agreement using Spearman correlation, top-K overlap, and other appropriate metrics.
6. Repeat experiments across independently generated graphs and random seeds.

## 6. Expected Contribution

The intended contribution is an empirical comparison of attack-path ranking robustness under incomplete Active Directory graph observations, including relationship-specific visibility scenarios and a reproducible evaluation framework.

No performance improvement or novel algorithm is claimed before experimental validation.

## 7. References

[1] N. L. Nguyen, N. Falkner, and H. X. Nguyen, “ADSynth: Synthesizing Realistic Active Directory Attack Graphs,” DSN, 2024. DOI: 10.1109/DSN58291.2024.00021.

[2] Y. Zhang, M. Ward, and H. Nguyen, “Rethinking Attack Path Management: A New Metric for Choke Points in Attack Graphs,” IEEE CSF, 2025. DOI: 10.1109/CSF64896.2025.00018.

[3] N. L. Nguyen, N. Falkner, and H. X. Nguyen, “Scalable Active Directory Defense with α-Metagraph,” RAID, 2025. DOI: 10.1109/RAID67961.2025.00073.

[4] Y. Zhang, M. Ward, and H. Nguyen, “Practical Anytime Algorithms for Judicious Partitioning of Active Directory Attack Graphs,” IJCAI, 2024. DOI: 10.24963/ijcai.2024/782.

[5] “Survey of Attack Graph Analysis Methods from the Perspective of Data and Knowledge Processing,” 2019. DOI: 10.1155/2019/2031063. Full bibliographic metadata to be verified.
