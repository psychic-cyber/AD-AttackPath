# 🛡️ AD-AttackPath

### Robustness of Active Directory Attack-Path Ranking Under Incomplete Graph Visibility

**An Empirical Study Using Synthetic Active Directory Attack Graphs**

![Python](https://img.shields.io/badge/Python-Research%20Implementation-3776AB?logo=python&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-Graph%20Analysis-2563EB)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn&logoColor=white)
![Research](https://img.shields.io/badge/Research-Academic-0F766E)
![Status](https://img.shields.io/badge/Status-Manuscript%20Prepared-64748B)

**Author:** Zaeem Ahmad and Muhammad Ehsan Ul Haq
**Institution:** King Fahd University of Petroleum and Minerals (KFUPM)  
**Research Domain:** Active Directory Security · Attack Graph Analysis · Security Analytics

---

## 📖 Overview

Active Directory (AD) attack graphs provide a structural representation of security-relevant relationships between users, groups, computers, and privileged resources.

However, real-world security data collection may produce **incomplete graph observations**, potentially concealing attack paths and affecting defensive prioritization.

**AD-AttackPath** investigates the robustness of structural exposure rankings when relationships are missing from observed Active Directory attack graphs.

Using synthetic graphs generated with **ADSynth**, this study evaluates controlled relationship masking, ranking stability, privileged-target reachability, relationship-category sensitivity, and graph-derived machine learning.

The research emphasizes **transparent baselines, reproducible experimentation, and scientifically bounded conclusions**.

> **Research status:** Academic research manuscript prepared using an IEEE-style layout. This work is not claimed to be peer-reviewed, accepted, or formally published.

---

## 🎯 Research Questions

| ID | Research question |
|---|---|
| **RQ1** | How does incomplete relationship visibility affect structural exposure-ranking stability? |
| **RQ2** | Which Active Directory relationship categories most strongly influence ranking agreement and privileged-target reachability? |
| **RQ3** | Can graph-derived machine learning improve complete-graph exposure estimation relative to direct scoring of incomplete observed graphs? |

---

## 🧪 Research Methodology

The study consists of two distinct experimental branches.

**RQ1 and RQ2 — Structural Robustness**

A single synthetic reference graph is used to evaluate uniform relationship masking and relationship-category-specific sensitivity.

**RQ3 — Machine Learning Evaluation**

Five independently seeded synthetic AD graphs are used for graph-level training, validation, and held-out testing.

### Research Workflow

![Research methodology workflow](paper/SEC511_AD_AttackPath_IEEE_Paper/figures/research_workflow.png)

The workflow includes:

1. ADSynth synthetic graph generation.
2. Security-aware graph projection.
3. Privileged-target identification.
4. Controlled relationship masking.
5. Structural exposure ranking.
6. Ranking stability and reachability evaluation.
7. Graph-derived machine learning comparison.

### Experimental Configuration

| Parameter | Configuration |
|---|---|
| Synthetic AD graphs | 5 |
| Graph generation seeds | 1–5 |
| Graph representation | Directed multigraph |
| Missing-relationship rates | 0%, 10%, 20%, 30%, 40% |
| Masking seeds | 11, 22, 33, 44, 55 |
| Uniform ranking-stability runs | 25 |
| Relationship-specific runs | 100 |
| Privileged target groups | 4 |
| ML training graphs | Seeds 1, 2, 3 |
| ML validation graph | Seed 4 |
| ML held-out test graph | Seed 5 |

### Security-Relevant Relationships

The security-aware projection retains nine relationship types:

`MemberOf` · `GenericAll` · `GenericWrite` · `WriteDacl` · `WriteOwner` · `AdminTo` · `AddMember` · `AddSelf` · `ForceChangePassword`

Relationship-specific masking evaluates four categories: Membership, ACL Permissions, Administrative, and Group Modification.

---

## 📊 Key Research Findings

### 1. Ranking Stability Under Incomplete Visibility

Uniform relationship masking reduced mean Spearman ranking correlation as missing visibility increased.

| Missing relationships | Mean Spearman correlation |
|---|---:|
| 0% | 1.0000 |
| 10% | 0.8786 |
| 20% | 0.7062 |
| 30% | 0.7033 |
| 40% | 0.5877 |

![Ranking stability](results/figures/ranking_stability.png)

**Finding:** At 40% missing relationships, mean ranking correlation decreased to approximately **0.588**.

These measurements represent five masking seeds on one synthetic reference graph, not five independent graph realizations.

### 2. Privileged-Target Reachability Loss

Missing relationships also affected observed reachability toward privileged groups.

![Reachability loss](results/figures/reachability_loss.png)

At 40% masking, mean reachability loss reached approximately **0.543 privileged targets per candidate**.

This measurement is an average target count, not a percentage of candidates or an attack success probability.

### 3. Relationship-Category Sensitivity

![Relationship sensitivity](results/figures/relationship_sensitivity.png)

Membership relationships exhibited the strongest ranking sensitivity under the evaluated conditions.

At 40% membership-specific masking, mean Spearman correlation was approximately **0.630**.

ACL-permission, administrative, and group-modification masking produced no measured change in ranking correlation or mean reachability loss within the tested conditions.

This does not establish that those relationship categories are universally unimportant.

### 4. Held-Out Machine Learning Evaluation

The enhanced Random Forest estimator was evaluated against direct observed-graph structural scoring.

| Metric | Structural baseline | Enhanced Random Forest |
|---|---:|---:|
| **MAE ↓** | **0.06564** | 0.13631 |
| **RMSE ↓** | 0.28621 | **0.27457** |
| **Spearman ↑** | **0.75196** | 0.46967 |

![Machine learning comparison](results/figures/ml_final_metrics.png)

**Finding:** The structural baseline achieved lower mean absolute error and stronger ranking agreement, while Random Forest achieved slightly lower RMSE.

The evaluated machine learning model did not demonstrate consistent superiority over the direct structural baseline.

### 5. Positive-Exposure Classification

Predicted structural exposure scores were thresholded at zero.

| Metric | Structural baseline | Random Forest |
|---|---:|---:|
| Precision | 1.000 | 0.143 |
| Recall | 0.592 | 1.000 |
| F1-score | 0.744 | 0.250 |
| False-positive rate | 0.000 | 0.898 |

![Positive-exposure trade-offs](results/figures/positive_exposure_tradeoffs.png)

The Random Forest achieved full recall but produced a substantially higher false-positive rate.

These are thresholded structural-exposure predictions, **not real-world attack detection results**.

---

## 🗂️ Repository Structure

```text
SEC511-AD-AttackPath/
├── datasets/
│   └── raw/                    # Synthetic ADSynth graph data
├── experiments/                # Reserved for experiment documentation
├── lab-notes/                  # Reserved for research notes
├── literature/
│   ├── literature_matrix.csv
│   └── research_gap.md
├── paper/
│   └── SEC511_AD_AttackPath_IEEE_Paper/
│       ├── figures/
│       ├── main.tex
│       └── references.bib
├── results/
│   ├── figures/
│   └── *.csv / *.json          # Experimental outputs
├── scripts/                    # Research implementation
├── tests/                      # Automated validation tests
├── requirements.txt
└── README.md
```

---

## ⚙️ Reproducibility

The project uses Python, NetworkX, NumPy, pandas, SciPy, scikit-learn, and Matplotlib.

Run the following commands from the repository root.

### 1. Prepare the Python environment

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The supplied `requirements.txt` contains pinned packages from the research environment, including development and notebook dependencies. Installation compatibility may depend on the Python version and operating system.

### 2. Run automated tests

```bash
python -m unittest discover -s tests -v
```

The previously validated research environment passed **26 automated tests**.

### 3. Evaluate ranking stability

```bash
python -m scripts.evaluate_ranking_stability
```

### 4. Evaluate relationship-category sensitivity

```bash
python -m scripts.evaluate_relationship_sensitivity
```

### 5. Build the enhanced ML dataset

```bash
python -m scripts.build_enhanced_ml_features
```

### 6. Run held-out ML evaluation

```bash
python -m scripts.evaluate_final_ml
```

### 7. Analyze positive-exposure predictions

```bash
python -m scripts.analyze_positive_exposure
```

**Reproduction notes:**

- The experiment scripts expect the corresponding synthetic ADSynth datasets in `datasets/raw/`.
- ML evaluation depends on the enhanced dataset generated by the preceding dataset-building step.
- Masking seeds are fixed for reproducibility.
- The complete workflow has not yet been independently verified in a fresh environment.
- Running evaluation scripts may overwrite existing result files. Preserve the original results before regenerating them.

---

## 📄 Research Manuscript

The research paper source is available in:

[`paper/SEC511_AD_AttackPath_IEEE_Paper/`](paper/SEC511_AD_AttackPath_IEEE_Paper/)

The manuscript includes the experimental methodology, research questions, numerical results, limitations, and academic references.

The paper is an **academic research manuscript**, not a claim of IEEE publication or peer-reviewed acceptance.


---

## 🖥️ Practical Active Directory Lab

Alongside the synthetic graph experiments, a separate
virtualized Active Directory lab was configured using
Windows Server 2025 and Kali Linux in Oracle VirtualBox.

The documented lab setup includes:

- Windows Server configuration (`DC01`).
- Active Directory Domain Services role installation.
- Kali Linux network configuration.
- Isolated VirtualBox Internal Network.
- Verified ICMP connectivity between both virtual machines.

The practical lab documentation is maintained separately
from the quantitative ADSynth research experiments.

📁 **[Explore Windows Server & Kali Linux AD Lab](lab-notes/windows-server-kali-ad-lab/README.md)**

---

## ⚠️ Research Limitations

This study has several important limitations:

- All graphs were synthetically generated using ADSynth.
- Ranking stability and relationship sensitivity were evaluated on one reference graph.
- ML evaluation used five graph realizations and one held-out test graph.
- Controlled random masking does not capture every real-world collection failure.
- Structural graph reachability is not equivalent to verified exploitability.
- Repeated observations of the same candidate are not statistically independent.
- Supervised prediction targets were derived from the structural exposure model rather than real compromise outcomes.

The findings characterize structural exposure estimation under controlled experimental conditions.

---

## 🔐 Research Ethics

This project uses synthetic Active Directory graphs for controlled security research.

No production Active Directory infrastructure was targeted or modified.

The project is intended for academic research, defensive security analysis, and reproducible experimentation.

---

## 🤝 Authors and Acknowledgment

**Zaeem Ahmad** — First Author
**Muhammad Ehsan Ul Haq** — Second Author

**King Fahd University of Petroleum and Minerals (KFUPM)**  
Dhahran, Saudi Arabia

This work was developed as an academic cybersecurity research project.

Generative AI tools assisted with aspects of research planning, implementation support, debugging, manuscript drafting, and formatting. Research outputs and claims were reviewed against the available implementation and experimental evidence. Responsibility for the final work remains with the authors.

---

**🛡️ AD-AttackPath — Understanding how incomplete graph visibility affects Active Directory security prioritization.**