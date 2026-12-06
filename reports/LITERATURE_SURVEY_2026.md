# AeroGuard — Literature survey and recent research trends (2022–2026)

**Status:** Proposed manuscript supplement, revised citation audit, 1 December 2026. AI-assisted drafting and literature discovery (ChatGPT); author review required. This document does not revise any frozen experimental record, change the published preprint, certify the system or constitute peer review.

## 1. Scope and selection

This focused narrative survey addresses aircraft aerodynamic stall warning and precursor identification, related aerodynamic modelling and temporal flight-risk prediction, transfer across evaluation domains, and aviation ML assurance. Public publisher records, institutional repositories and regulator publications were searched using combinations of “aerodynamic stall prediction machine learning”, “stall precursor detection cross aircraft”, “flight early warning LSTM QAR”, and “aviation machine learning assurance”. Priority was given to relevant 2022–2026 research and foundational regulatory context. Engine-compressor stall and surge studies were excluded because their physical phenomenon and labels differ from wing aerodynamic stall. This is not a systematic review: search completeness, duplicate screening and independent assessment were not established. Where publisher access was restricted, synthesis is limited to the indexed abstract and available institutional or preprint records. No comparative numerical result is attributed to an abstract-only source beyond what its accessible record supports.

## 2. Conventional warning and aerodynamic context

An aerodynamic stall involves flow separation and deterioration of lift, rather than a universally fixed airspeed. Conventional warning systems provide indications of approaching stall; US transport-aircraft requirements explicitly address adequate warning margin and distinguishability [1]. AeroGuard's simulation defines its own unsafe boundary and uses future boundary crossing as a research label. This is a different question from showing compliance with certification requirements. The simulation's assumptions, warning metrics and observed lead times are not evidence that a real aircraft would receive an equivalent warning.

De Visser and Pool [2] survey identification of nonlinear aerodynamic models from flight observations and the use of spline representations for simulation and flight-control research. Their work highlights why model identification and independent validation matter when representing stall behaviour. AeroGuard's longitudinal educational model does not have flight-test-derived aerodynamic identification or validation, so its physical precursor findings must remain conditional on the simulator and dataset generation process.

## 3. Physics-informed and data-driven aerodynamic research

Wang et al. [3] combines a physical aerodynamic model with learned corrections in a multifidelity framework and assesses unsteady aerodynamic-load prediction using wind-tunnel measurements. This illustrates an important trend: incorporating existing physical knowledge into data-driven models rather than treating all aerodynamic behaviour as a generic prediction task. The output is aerodynamic load prediction, not a trajectory-level binary early-warning event.

Saetta, Tognaccini and Iaccarino [4] investigate convolutional autoencoders on airfoil simulation data to distinguish aerodynamic behaviour associated with stall through pressure-distribution representations. Their approach concerns aerodynamic-state representation and interpretation. AeroGuard instead operates on simulated flight-state histories and asks whether a future stall-boundary event can be predicted. Neither task is an interchangeable benchmark for the other. AeroGuard's use of a physically motivated simulator and standard ML is not itself evidence of a new ML algorithm.

## 4. Temporal prediction and flight-risk warning

Hu et al. [5] use semi-physical simulator data and apply LSTM modelling to forecast approach and landing energy-state parameters, connecting temporal prediction with abnormal-state assessment. Lu et al. [6] use QAR features and LSTM networks to anticipate landing attitude exceedances. Both show how flight safety research has moved beyond retrospective threshold exceedance identification toward prediction from time-dependent observations. Their prediction targets differ from aerodynamic stall, and an attitude exceedance or low-energy condition is not equivalent to a stall event.

Ma et al. [7] combine flight energy assessment with real-time warning research using QAR data and case-based verification; the evidence is not an independent replication. Wang et al. [8] review QAR-based anomaly detection and risk warning, identifying persistent challenges including transferability, interpretation and reliable modelling of nonlinear temporal patterns. These works support evaluation of the scope of generalization rather than treating one high-performing test set as proof of broad operational reliability.

AeroGuard uses a simpler temporal classifier, with comparisons against an instantaneous classifier and an angle-of-attack rule. Its research value is the controlled examination of precursor availability and generalization in simulation, not a claim that Random Forest is preferable to LSTM or other architectures in operational conditions. A valid head-to-head comparison would require shared data, targets, horizons, splits and operating-point criteria.

## 5. Stall precursor identification, transfer and interpretability

Xiang et al. [9] describe causal meta multiple-instance learning for interpretable stall precursor identification in data-scarce settings, explicitly addressing cross-aircraft generalization. The publisher record acknowledges flight operations and flight-test data. This is particularly close related work and must be discussed prominently. Its existence rules out broad claims that AeroGuard is the first ML-based stall precursor or cross-aircraft generalization study. Access to the full publisher article was restricted during this survey; its quantitative performance, experimental design details and the precise operational definition of precursor time are not compared here.

AeroGuard's documented experiments distinguish transfer across different simulated control-input mechanisms from generalization to an entirely excluded regime. The repository reports partial transfer to one additional simulator aircraft model and a separate set of held-out simulated configurations. These findings are bounded by common labelling and feature conventions, the selected configurations and simulation assumptions. They are not equivalent to transfer across real aircraft, and no independent real-flight validation is claimed. The original Phase 4 row-level records were unavailable. A December 1 replay regenerated evidence and documented differences, but permanent access to all regenerated binary packages remains unverified; see the measured replay report.

## 6. Learning assurance and evaluation

EASA's 2023 AI roadmap [10] and 2024 concept paper [11] emphasize trustworthy human-centric aviation AI, learning assurance and explainability. The FAA's AI safety assurance programme [12] similarly situates ML within aviation safety evaluation. These publications are assurance context, not evidence that AeroGuard meets regulatory guidance. An interpretable feature or a high aggregate score does not establish safe behaviour.

For research comparisons, distinguish row-level classification scores from event-level warning coverage, lead time conditional on a detected event, and false-warning burden. Metrics must be read alongside the evaluated population and missed events. AeroGuard's README and frozen report explicitly describe its finite prediction horizon, exclusions at trajectory boundaries, repeated episodes and conditional lead-time calculation. The follow-up research documents false-warning burden and limitations of unmatched operating-point comparisons. These caveats should accompany any headline performance claim.

## 7. Comparative synthesis

| Source | Research target / evidence | Method or focus | Relevance and comparison limit |
|---|---|---|---|
| [2] de Visser & Pool (2023) | Flight-data aerodynamic identification | Nonlinear identification and splines | Motivation for physical validation; not an early-warning classifier |
| [3] Wang et al. (2022) | Unsteady aerodynamic loads; wind tunnel | Physics and ML multifidelity fusion | Related hybrid modelling; distinct output from event prediction |
| [4] Saetta et al. (2022 preprint; 2023 online article) | Airfoil simulation and stall | Convolutional autoencoder | Related aerodynamic representation; different inputs and labels |
| [5] Hu et al. (2024) | Approach/landing energy | LSTM forecasting | Temporal safety prediction; not a stall-boundary event benchmark |
| [6] Lu et al. (2025) | Landing attitude exceedances; QAR | Feature selection and LSTM | Early warning for a different hazard |
| [7] Ma et al. (2026) | Unstable approaches; QAR and verification cases | Energy-based assessment and warning | Limited validation coverage; different event definitions |
| [8] Wang et al. (2026) | Review of flight anomaly and risk warning | Statistical learning and ML synthesis | Broader context on interpretability and generalization |
| [9] Xiang et al. (2026) | Stall precursor detection | Causal meta multiple-instance learning | Closest direct work; no comparable quantitative claims from accessible abstract |
| AeroGuard | Simplified simulated longitudinal trajectories | Temporal and instantaneous ML, rule baseline, controlled dataset/transfer experiments | Simulation-only; no operational performance or cross-study ranking |

## 8. Positioning and remaining research gap

The literature establishes that ML aerodynamic stall prediction, hybrid aerodynamic modelling, temporal warning and cross-aircraft precursor generalization already exist. A defensible contribution for AeroGuard is therefore narrower: a transparent simulation-based experimental investigation of how trajectory generation affects the observable warning precursor and how prediction performance changes when evaluation scenarios are structurally different. In the repository's own documented scope, the controlled dataset intervention, precursor-duration analysis, baseline comparisons and regime-exclusion versus cross-mechanism transfer checks provide the relevant evidence.

This survey does not establish that no previous publication has used similar experimental designs. Claims of priority, superiority or real-world reliability are not supported by the present review. Future scholarly work should establish comparability of event definitions and validation domains, strengthen reproducibility of existing results, and seek independent evaluation using appropriately authorized data and qualified aviation research oversight. No actual aircraft experimentation is proposed here.

## References

1. US Government. *14 CFR §25.207 — Stall warning*, 2025 CFR edition. [Official CFR text](https://www.govinfo.gov/content/pkg/CFR-2025-title14-vol1/xhtml/CFR-2025-title14-vol1-chapI.html). Regulatory context, not an empirical ML paper.
2. de Visser, C. C., & Pool, D. M. (2023). Stalls and Splines: Current Trends in Flight Testing and Aerodynamic Model Identification. *Journal of Aircraft*, 60(5), 1480–1502. https://doi.org/10.2514/1.C037283. [TU Delft institutional record](https://resolver.tudelft.nl/uuid:30d2348f-ab43-428a-9ba9-3bcee5307fb4).
3. Wang, X., Kou, J., Zhang, W., & Liu, Z. (2022). Incorporating Physical Models for Dynamic Stall Prediction Based on Machine Learning. *AIAA Journal*, 60(7), 4428–4439. https://doi.org/10.2514/1.J061210. Indexed abstract and corroborating bibliographic records; full publisher text inaccessible.
4. Saetta, E., Tognaccini, R., & Iaccarino, G. Machine Learning to Predict Aerodynamic Stall. *International Journal of Computational Fluid Dynamics*, 36(7), 641–654 (2022 volume; online publication 2023). https://doi.org/10.1080/10618562.2023.2171021. [2022 preprint record](https://arxiv.org/abs/2207.03424).
5. Hu, Y., Yan, J., Cao, E., Yu, Y., Tian, H., & Huang, H. (2024). Approach and Landing Energy Prediction Based on a Long Short-Term Memory Model. *Aerospace*, 11(3), 226. https://doi.org/10.3390/aerospace11030226.
6. Lu, F., Jing, T., Xie, C., & Chen, H. (2025). Civil Aircraft Landing Attitude Ultra-Limit Warning System Based on mRMR-LSTM. *Aerospace*, 12(7), 581. https://doi.org/10.3390/aerospace12070581.
7. Ma, S., Guo, W., Zhao, G., Sun, X., & Yu, Y. (2026). Research on Flight Stability Assessment and Real-Time Early Warning System Based on Energy Management. *Aerospace*, 13(7), 615. https://doi.org/10.3390/aerospace13070615.
8. Wang, F., Zhang, Y., Wang, Y., Liu, T., Wei, Z., & He, H. (2026). QAR Data-Driven Flight Anomaly Detection and Risk Warning: A Review of Statistical Learning and Machine Learning Methods in Aviation Safety. *Aerospace*, 13(8), 693. https://doi.org/10.3390/aerospace13080693.
9. Xiang, Z., Gao, Z., Liu, J., & Wang, Y. (2026). Causal Meta Multiple-Instance Learning for Interpretable Stall Precursor Detection. *Journal of Aerospace Engineering*, 39(6), November 2026. https://doi.org/10.1061/JAEEEZ.ASENG-7057. Indexed abstract only; article number and full text not independently checked.
10. EASA (2023). *Artificial Intelligence Roadmap 2.0: A human-centric approach to AI in aviation*. https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-roadmap-20.
11. EASA (2024). *Artificial Intelligence Concept Paper Issue 2: Guidance for Level 1 & 2 machine-learning applications*. https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-concept-paper-issue-2.
12. FAA. *Technical Discipline: Artificial Intelligence – Machine Learning*. Official programme page including the FAA Roadmap for Artificial Intelligence Safety Assurance. https://www.faa.gov/aircraft/air_cert/step/disciplines/artificial_intelligence. Accessed 1 December 2026.

## Internal evidence and revision notes

AeroGuard's claims above are grounded in the repository [README](../README.md) and [frozen final report](../outputs/final/AEROGUARD_FINAL_RESEARCH_REPORT.md), with the README's summaries of subsequent experiments and archival limitations. This supplement introduces no new experiments or scores. The published manuscript and frozen reports remain unchanged. Before a revised preprint is released, the author should read the cited sources in full where available, complete the remaining article-number field if applicable, reconcile this supplement with the original paper's bibliography and numbering, verify all manuscript cross-references, and approve the AI-assisted text and disclosure. A subsequent version should retain the earlier published version and record the revision date.

## Citation audit (1 December 2026)

All eight journal DOI/title pairs were located in publisher or institutional indexed records. References 1, 10–12 were located on government/agency pages. References 5–8 were accessible as publisher HTML; [2] was corroborated by TU Delft's institutional record; [4] by the university record and arXiv abstract. References 3 and 9 were indexed but direct publisher opens returned HTTP 403. Author and issue metadata for [3] were corroborated by bibliographic citations (including https://hkxb.buaa.edu.cn/EN/abstract/article/1000-6893/19879); [9] by the ASCE indexed abstract and November 2026 issue listing. These checks establish bibliographic identity and support the limited descriptions, not independent verification of the papers' reported experimental results. No full-text review is claimed for sources not read in full. This remains a focused narrative survey, not a systematic review.

## Follow-up check (7 December 2026)
The two previously restricted publisher records were located again through web indexing: [Wang et al.](https://doi.org/10.2514/1.J061210) and [Xiang et al.](https://ascelibrary.com/doi/10.1061/JAEEEZ.ASENG-7057). Direct access to both full articles failed. No additional quantitative findings or full-text verification are claimed. The original December 1 audit is retained above as a historical account. Author review and access to restricted full texts remain open.
