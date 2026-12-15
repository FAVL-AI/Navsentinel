# NAVSENTINEL

**Memory-Conditioned, Distribution-Shift-Aware Safety Assurance for Long-Horizon Embodied AI Navigation**

![Stage: G0 Calibration Sanity Check](https://img.shields.io/badge/Research_Stage-G0_Calibration_Sanity_Check-1f6feb)
![Tests: 5/5 Passing](https://img.shields.io/badge/G0_Unit_Tests-5%2F5_Passing-2ea043)
![Python: 3 Stdlib](https://img.shields.io/badge/G0_Starter-Python_3_Stdlib-3776ab)
![Platform: Isaac Sim + ROS 2](https://img.shields.io/badge/Target_Stack-Isaac_Sim_%7C_ROS_2-0969da)
![Verification: Strict Evidence Gate](https://img.shields.io/badge/Scientific_Integrity-Evidence_Gated-8250df)

> **Transparency & Scope Notice (Gate G0):** This repository currently contains the **research charter, verification governance, citation/claims ledgers, planned directory scaffold, and executable G0 synthetic calibration sanity check (v0.1)**. No Isaac Sim closed-loop evaluation, physical robot trial, upstream ReconVLA reproduction, or Feynman independent audit has been executed yet. Google Scholar citation verification remains open. **No novelty, SOTA, or physical safety guarantee is claimed at this stage.**

---

## About NAVSENTINEL

**NAVSENTINEL** is an independent doctoral research program under **FAVL-AI** investigating closed-loop runtime safety assurance for autonomous mobile robots controlled by learned navigation and Vision-Language-Action (VLA) policies.

Rather than designing yet another navigation foundation model to push benchmark success rates slightly higher, NAVSENTINEL addresses a deeper reliability question for embodied AI operating in partially observable, dynamic environments:

> **Can an autonomous robot reliably anticipate its own failures and intervene before an unsafe event occurs, even when its previous actions and imperfect memory continuously alter the distribution of its future observations?**

The program combines four tightly coupled pillars:
1. **Memory-conditioned uncertainty quantification** — tracking how observation age, occlusions, localization drift, and world-model residuals erode stored spatial beliefs.
2. **Online conformal calibration under feedback shift** — adapting uncertainty thresholds online without masking vacuous/uninformative prediction sets.
3. **Intervention-aware outcome accounting** — separating predicted hazards, factual outcomes under executed interventions, and simulator-based counterfactuals.
4. **Decoupled runtime safety architecture** — isolating statistical monitoring from an independent 50 Hz ROS 2 safety supervisor that stays operational during model stalls, communication loss, or GPU memory exhaustion.

---

## Research Description

### 1. Problem Statement & Positioning Against Prior Art

Offline uncertainty calibration breaks down when deployed on an embodied agent: a robot's actions change what it observes next (**policy-induced distribution shift**), dynamic obstacles disappear behind occlusions (**memory degradation**), and safety outcomes arrive late or are censored whenever the robot stops to avoid a collision (**intervention-dependent censoring**).

Initial literature verification (tracked in [CITATION_REGISTER.csv](CITATION_REGISTER.csv)) confirms substantial peer-reviewed and 2025–2026 prior art in conformal robotics—including adaptive conformal motion planning (Dixit et al., 2023; Liang et al., 2026), interactive policy-induced shift (Mirzaeedodangeh et al., 2026), learnable conformal robotics (ICRA 2026), and robust conformal CBF/CLF controllers (arXiv:2606.15366). Consequently, NAVSENTINEL explicitly rejects broad claims around generic conformal prediction for robotics, CBF+conformal integration, or memory-augmented navigation alone.

**Target Research Gap (pending Gate G0 Google Scholar & Feynman novelty audit):**  
Formalizing and empirically testing the interaction between **memory reliability degradation**, **policy-induced feedback shift**, **delayed/intervention-censored safety labels**, and **prediction-set informativeness** in long-horizon embodied navigation.

### 2. Falsifiable Hypotheses

Every hypothesis below is designed to be falsifiable; negative and contradictory results are permanently preserved in the repository record ([CLAIMS.md](CLAIMS.md)).

| ID | Hypothesis | Evaluation Focus |
|---|---|---|
| **H1** *(Primary)* | Memory-conditioned adaptive calibration reduces unsafe navigation events and improves calibration under policy-induced distribution shift compared with offline-calibrated detectors, without imposing excessive navigation interruption. | Closed-loop safety & calibration |
| **H2** | Memory reliability predicts future navigation errors beyond instantaneous visual uncertainty and simple non-learned baselines (memory-age threshold, geometric tracker). | Predictive signal of memory state |
| **H3** | Intervention-aware calibration is more reliable than calibration that ignores preventive interventions and outcome censoring. | Censoring & factual vs. counterfactual accounting |
| **H4** | Memory-conditioned nonconformity scores reduce uninformative (vacuous/full) prediction sets compared with standard Adaptive Conformal Inference (ACI) under shift. | Calibration efficiency vs. conservatism |
| **H5** | The runtime assurance stack remains computationally viable on an embedded mobile robot (Jetson Orin NX 16 GB) while maintaining a 50 Hz independent safety supervisor (`p99 < 20 ms`). | Embedded real-time feasibility |

### 3. Proposed System Architecture

A strict architectural boundary separates the learned/statistical assurance pipeline from the deterministic physical safety supervisor:

```mermaid
flowchart LR
    S["Sensors (RGB-D 15-30 Hz, LiDAR 10 Hz, Pose)"] --> P["Learned Navigation / VLA Policy (2-10 Hz)"]
    S --> M["Memory Reliability Engine (5-10 Hz)"]
    P --> U["Candidate Score S_t = w1*R_t + w2*U_t + w3*D_t + w4*M_t"]
    M --> U
    U --> C["Online Conformal Monitor (Outcome-Driven ACI)"]
    C -->|"Hazard Alert & Uncertainty Set"| R["Recovery & Intervention Coordinator"]
    P -->|"Nominal Action"| R
    S -->|"Independent Sensor Feed"| SUP["Independent ROS 2 Safety Supervisor (50 Hz)"]
    R -->|"Monitored Command"| SUP
    SUP -->|"Safe Velocity Command (50 Hz)"| ACT["Mobile Robot / Isaac Sim"]
    ACT -->|"Factual Outcomes (Logged Separately from Counterfactuals)"| L["Evidence Logger & Calibration Feedback"]
    L --> C
```

- **Memory Reliability Engine:** Tracks observation age, time since last obstacle visibility (e.g., pedestrian occluded behind a corridor corner), localization uncertainty, world-model prediction residuals, cross-sensor disagreement, and post-action scene changes.
- **Candidate Nonconformity Score:** $S_t = w_1 R_t + w_2 U_t + w_3 D_t + w_4 M_t$ (weights fixed or selected strictly on development splits, never tuned on held-out test environments).
- **Online Conformal Baseline:** Unprojected Adaptive Conformal Inference update $\alpha_{t+1} = \alpha_t + \gamma(\alpha - e_t)$ (Gibbs & Candès, 2021).
- **Why Per-Step Coverage Is Not Mission Safety:** Under independent steps with per-step failure rate $p = 5\%$ over $T = 100$ decisions, $P(\text{at least one failure}) = 1 - (1 - p)^T \approx 99.41\%$. NAVSENTINEL strictly distinguishes per-step marginal coverage, time-average coverage, horizon-level risk, and physical constraint satisfaction.

---

## Executed Evidence — G0 Calibration Sanity Check (v0.1)

To establish an immediate, verifiable baseline before simulation and upstream model audits, the starter package implements a split-conformal quantile and immediate-feedback unprojected ACI update using only the Python 3 standard library.

### Quickstart

```sh
python3 -m unittest -v
python3 smoke.py
```

### Recorded Synthetic Results (500 Calibration + 1,500 Test Steps, Seed 42)

| Regime | Observations | Fixed Offline Miscoverage | Adaptive (ACI) Miscoverage | Uninformative Full Sets (`aci_full`) | Empty Sets (`aci_empty`) |
|---|---:|---:|---:|---:|---:|
| Nominal (`scale=1.0`) | 500 | 10.2% (`0.102`) | 10.2% (`0.102`) | 0.0% (`0.000`) | 0.0% (`0.000`) |
| Distribution shift (`scale=2.5`) | 500 | 48.4% (`0.484`) | 10.8% (`0.108`) | **59.2% (`0.592`)** | 0.0% (`0.000`) |
| Return to nominal (`scale=1.0`) | 500 | 8.8% (`0.088`) | 9.0% (`0.090`) | 0.2% (`0.002`) | 0.0% (`0.000`) |
| **Overall** | **1,500** | **22.5% (`0.225`)** | **10.0% (`0.100`)** | **19.8% (`0.198`)** | **0.0% (`0.000`)** |

**Key Methodological Finding:** Standard ACI maintained the 10% target miscoverage across the shift, but achieved this largely by emitting **unbounded, uninformative prediction sets on 59.2% of shifted observations**. On a physical robot, vacuous uncertainty translates into excessive stopping or mission failure—directly motivating Hypothesis **H4**.

*Artifacts:* [calibration.py](calibration.py) · [smoke.py](smoke.py) · [test_calibration.py](test_calibration.py) · [synthetic_trace.csv](synthetic_trace.csv) · [synthetic_summary.txt](synthetic_summary.txt) · [test_log.txt](test_log.txt)

*Caveat:* This synthetic stream is exogenous and is **not** closed-loop robotics evidence, a ReconVLA reproduction, or a safety proof. Always report `aci_full` and `aci_empty` rates; never silently clip ACI state or discard infinite thresholds.

---

## Staged Research Program & Evaluation Plan

### Four Separated Work Tiers

| Tier | Scope | Integrity Rule |
|---|---|---|
| **R1 — Original Reproduction** | Audit and reproduce ReconVLA on its original supported VLA, manipulation task, calibration protocol, and metrics. | No changes to original methodology; audit code, license, checkpoints, and VRAM before declaring feasible. |
| **R2 — Navigation Adaptation** | Transfer uncertainty calibration to ViNT, NoMaD, and navigation VLAs in Isaac Sim + ROS 2. | Clearly separated from `R1` and novel `R3` claims. |
| **R3 — Novel Methodology** | Memory-conditioned scoring, intervention-aware calibration, and recovery supervision with controlled ablations. | Must benchmark against simple non-learned memory-age and geometric tracker controls. |
| **R4 — Physical Validation** | Controlled trials on the Yahboom ROSMASTER M3 Pro to study sim-to-real distribution shift. | Independent 50 Hz safety supervisor always active; zero uncontrolled trials. |

### Benchmark (`NAVSENTINEL-Bench`) & Hardware Platform

- **Planned Stress Scenarios (`S1`–`S6`):** Dynamic obstacle (`S1`), occluded obstacle (`S2`), visual degradation (`S3`), memory corruption (`S4`), long-horizon revisit gaps (`S5`), and sensor latency/disagreement (`S6`).
- **Planned Baselines (`B0`–`B7`):** Unmodified policy (`B0`), fixed threshold (`B1`), offline conformal (`B2`), standard ACI (`B3`), conventional safety supervisor (`B4`), adaptive conformal motion planning (`B5`), memory-conditioned monitor with stop (`B6`), and complete NAVSENTINEL with recovery (`B7`), plus non-learned simplicity controls.
- **Workstation:** NVIDIA RTX 4080 SUPER (16 GB VRAM) — Isaac Sim, offline inference, calibration, and ablations.
- **Physical Robot:** Yahboom ROSMASTER M3 Pro with Jetson Orin NX (16 GB) — onboard perception, independent 50 Hz ROS 2 safety supervisor, and controlled physical trials.

---

## Repository Structure

Only the G0 calibration sanity check files and research governance documents are populated today. Subdirectories marked **Scaffolded** represent the planned research architecture for Gates `G0`–`G6` and do **not** yet contain implemented code.

| Path | Description | Status |
|---|---|---|
| `calibration.py`, `smoke.py`, `test_calibration.py` | Reference split-CP quantile, unprojected ACI update, synthetic runner, and 5 unit tests | **Implemented & Verified (G0)** |
| `synthetic_trace.csv`, `synthetic_summary.txt`, `test_log.txt` | Recorded outputs from G0 seed-42 sanity check and unit test run | **Verified Evidence (G0)** |
| [RESEARCH_CHARTER.md](RESEARCH_CHARTER.md) | Complete research blueprint, hypotheses, KPIs, benchmark design, SWOT, and 16-week roadmap | **Active (Draft v0.1)** |
| [AGENTS.md](AGENTS.md) | Independent research & reproduction verification protocol and milestone reporting schema | **Active** |
| [CLAIMS.md](CLAIMS.md) | Verification ledger (`VERIFIED` / `PARTIALLY VERIFIED` / `UNVERIFIED` / `CONTRADICTED`) | **Active** |
| [CITATION_REGISTER.csv](CITATION_REGISTER.csv) | 19 foundational, recent-lead, and competing papers with explicit audit status | **Populated (Scholar Audit Open)** |
| [assurance/feynman/README.md](assurance/feynman/README.md) | Pinned Feynman (`Companion-Inc/Feynman`) setup and planned audit commands | **Ready (Not Yet Executed)** |
| [assurance/evidence_ledger/g0_quality_gate.md](assurance/evidence_ledger/g0_quality_gate.md) | G0 repository quality gate review record | **Recorded (G0)** |
| `upstream/{reconvla,visualnav,uniwm}` | Pinned upstream repositories, license audits, and checkpoint manifests | Scaffolded (Planned — G1) |
| `research/{hypotheses,literature,preregistration,mathematics,counterexamples,limitations}` | Proofs, formal counterexamples, preregistration, and literature reviews | Scaffolded (Planned — G0–G2) |
| `navsentinel/{perception,policies,memory,uncertainty,conformal,feedback,safety,recovery}` | Core NAVSENTINEL Python assurance package | Scaffolded (Planned — G2–G3) |
| `simulation/{isaac_sim,scenarios,fault_injection}` | Isaac Sim environments and `S1`–`S6` fault-injection scenarios | Scaffolded (Planned — G3) |
| `ros2_ws/src/{navigation_adapter,memory_monitor,conformal_monitor,safety_supervisor,evidence_logger}` | ROS 2 nodes including isolated 50 Hz safety supervisor | Scaffolded (Planned — G3–G5) |
| `benchmarks/{manifests,baselines,metrics,evaluators}` | Frozen evaluation manifests, `B0`–`B7` wrappers, and paired-seed evaluators | Scaffolded (Planned — G3–G4) |
| `experiments/{reproduction,pilot,ablations,physical_robot}` | Experimental protocols and logs for `R1`–`R4` | Scaffolded (Planned — G1–G5) |
| `tests/`, `artifacts/`, `paper/` | Expanded test suites, experimental artifacts, and manuscript assets | Scaffolded (Planned — G1–G6) |

---

## Delivery Roadmap & Open Blockers

Proposed 16-week gated program (**15 Dec 2026 – 5 Apr 2027**). Gates do **not** advance automatically on failure.

| Gate | Target Date | Deliverable | Status |
|---|---|---|---|
| **G0** | 21 Dec 2026 | Literature verification (incl. Google Scholar), novelty audit, starter sanity check | **In Progress** |
| **G1** | 11 Jan 2027 | Original baseline reproduction (`R1`) or documented reproduction blocker | Pending |
| **G2** | 1 Feb 2027 | Formal method, counterexamples, and calibration unit/stress tests | Pending |
| **G3** | 15 Feb 2027 | Isaac Sim / ROS 2 closed-loop benchmark (`NAVSENTINEL-Bench`) | Pending |
| **G4** | 15 Mar 2027 | Main experiments and controlled ablation results | Pending |
| **G5** | 29 Mar 2027 | Controlled physical robot evaluation (`R4`) | Pending |
| **G6** | 5 Apr 2027 | Independent critique and manuscript evidence package | Pending |

### Current Open Blockers

1. **Google Scholar verification** across [CITATION_REGISTER.csv](CITATION_REGISTER.csv) is open (direct automated search access failed; manual/Scholar verification required before closing `G0`).
2. **Feynman independent validation** has not yet been installed, authenticated, pinned, or executed for NAVSENTINEL.
3. **Upstream ReconVLA audit** (`cqr-vla-uncertainty` source code, license, checkpoints, and 16 GB VRAM profile) has not yet been completed.
4. **Formal mathematical guarantees** under memory degradation, delayed labels, and intervention censoring are not yet established.
5. **Isaac Sim and physical robot evaluations** have not yet been constructed or run.

---

## Key Starter References

- **Gibbs & Candès (2021)**, *Adaptive Conformal Inference Under Distribution Shift*, NeurIPS — https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html
- **Tibshirani et al. (2019)**, *Conformal Prediction Under Covariate Shift*, NeurIPS — https://papers.neurips.cc/paper_files/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html
- **Fannjiang et al. (2022)**, *Conformal Prediction Under Feedback Covariate Shift for Biomolecular Design*, PNAS — https://doi.org/10.1073/pnas.2204569119
- **Barber et al. (2023)**, *Conformal Prediction Beyond Exchangeability*, Annals of Statistics — https://doi.org/10.1214/23-AOS2276
- **SafeVLA (2025)**, NeurIPS — https://doi.org/10.52202/085713-5128

See [CITATION_REGISTER.csv](CITATION_REGISTER.csv) for the full 19-entry register including competing 2026 robotics papers and verification status.
