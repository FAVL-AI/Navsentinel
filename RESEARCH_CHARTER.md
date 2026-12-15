# NAVSENTINEL — Research Charter (v0.1 Draft)

**Proposed Project Name:** NAVSENTINEL  
**Subtitle:** Memory-conditioned, distribution-shift-aware safety assurance for embodied AI  
**Status:** Initial design charter (not yet preregistered; subject to Gate G0 novelty audit and Gate G1 reproduction/hardware qualification)

---

## 1. Scientific Motivation & Novelty Boundary

NAVSENTINEL does not aim to build another Vision-Language-Action (VLA) navigation policy simply to improve benchmark success rates. Instead, it investigates a foundational runtime-assurance question:

> **Core Question:** Can an autonomous robot reliably anticipate its own failures and intervene before an unsafe event occurs, even when its previous actions and imperfect memory continuously change the distribution of its observations?

### Critical Novelty Correction

Initial literature screening identified substantial prior art in conformal prediction for robotics, including 2026 work on learnable conformal prediction (ICRA 2026) and robust conformal CBF/CLF controllers under policy-induced distribution shift (arXiv:2606.15366). Accordingly, **none** of the following may be claimed as novel:

- Applying conformal prediction to robotics.
- Adaptive uncertainty quantification under distribution shift.
- Combining conformal prediction with Control Barrier Functions (CBFs).
- Failure prediction paired with an emergency stop.
- Memory-augmented visual navigation alone.

**Candidate defensible research gap (pending full novelty audit & Google Scholar verification):**  
The interaction between **memory degradation**, **policy-induced feedback shift**, **delayed safety observations**, and **intervention-aware statistical calibration** in closed-loop embodied navigation.

---

## 2. Formal Research Definition

| Component | Definition |
|---|---|
| **Who** | Autonomous mobile robots using learned navigation policies |
| **What** | Memory-conditioned predictive safety assurance |
| **Where** | Partially observable, dynamic indoor environments |
| **When** | Before and during unsafe navigation events |
| **Why** | Offline uncertainty calibration becomes unreliable under policy-induced and environmental shift during deployment |
| **How** | Online calibration, memory reliability estimation, intervention-aware accounting, independent safety supervision, and closed-loop evaluation |

### Falsifiable Hypotheses

All hypotheses below must remain falsifiable, and negative results must be preserved in the permanent research record.

- **H1 (Primary — Closed-loop safety & calibration):** Memory-conditioned adaptive calibration can reduce unsafe navigation events and improve calibration under policy-induced distribution shift compared with offline-calibrated failure detectors, without imposing excessive navigation interruption.
- **H2 (Memory signal value):** Memory reliability predicts future navigation errors beyond instantaneous visual uncertainty alone.
- **H3 (Intervention awareness):** Intervention-aware calibration is more reliable than calibration that ignores interventions and outcome censoring.
- **H4 (Prediction-set informativeness):** Memory-conditioned nonconformity scores reduce uninformative (vacuous/full) prediction sets compared with standard Adaptive Conformal Inference (ACI).
- **H5 (Embedded feasibility):** The runtime safety assurance stack remains computationally viable on an embedded mobile robot (Jetson Orin NX 16 GB).

---

## 3. Proposed Architecture

The statistical monitor and the physical safety supervisor have strictly separated responsibilities.

### 3.1 Memory Reliability Engine

Maintains a time-evolving reliability representation rather than treating stored observations as indefinitely valid:
- Observation age and time since an obstacle was last visible (e.g., pedestrian occluded behind a corridor corner).
- Pose and localization uncertainty.
- World-model prediction residuals.
- Disagreement between stored memory and current observations.
- Sensor consistency, latency, and missing messages.
- Environment changes triggered by previous robot actions.

### 3.2 Candidate Memory-Conditioned Nonconformity Score

$$S_t = w_1 R_t + w_2 U_t + w_3 D_t + w_4 M_t$$

- $R_t$: Observed prediction residual
- $U_t$: Navigation model uncertainty
- $D_t$: Distribution-shift indicator
- $M_t$: Memory degradation indicator
- $w_i$: Fixed or development-split-derived weights (never tuned on the held-out test set)

*Note:* $S_t$ is a candidate formulation, not a validated scientific contribution. Ablations must establish whether $M_t$ adds predictive power beyond conventional uncertainty and geometric obstacle tracking.

### 3.3 Online Conformal Calibration Baseline

Initial baseline from Gibbs & Candès (2021):

$$\alpha_{t+1} = \alpha_t + \gamma (\alpha - e_t)$$

For immediate feedback with unprojected updates, the algebraic identity holds:

$$\frac{1}{T}\sum_{t=1}^{T} e_t = \alpha + \frac{\alpha_1 - \alpha_{T+1}}{\gamma T}$$

This identity does **not** establish conditional per-step safety, nor does it directly cover delayed, missing, or intervention-censored outcomes.

### 3.4 Intervention-Dependent Observation Censoring

When the robot predicts a collision and intervenes by stopping, the collision does not occur. Naive calibration pipelines risk mislabeling successful preventive interventions as false alarms. NAVSENTINEL will explicitly maintain separate records for:
1. Predicted hazards
2. Factual outcomes under the executed policy
3. Simulator-based counterfactual outcomes under alternative actions (never misrepresented as observed physical outcomes)

---

## 4. Staged Reproduction & Research Strategy

| Tier | Scope | Constraints |
|---|---|---|
| **R1 — Original Paper Reproduction** | Reproduce ReconVLA on its original supported VLA, manipulation benchmark, calibration protocol, and metrics. | Zero changes to original methodology; verify code, license, checkpoints, and hardware feasibility first. |
| **R2 — Navigation Adaptation** | Transfer uncertainty-calibration principles to ViNT, NoMaD, and a navigation-specific VLA in Isaac Sim + ROS 2. | Clearly distinguished from `R1` and `R3`. |
| **R3 — Novel Methodology** | Introduce memory-conditioned scoring, feedback/intervention-aware calibration, and recovery supervisor with controlled ablations. | Include simple non-learned baselines (memory-age threshold, geometric tracker). |
| **R4 — Physical Validation** | Deploy qualified stack on Yahboom ROSMASTER M3 Pro (Jetson Orin NX 16 GB) and study sim-to-real distribution shift. | Controlled trials only; independent 50 Hz safety supervisor always active. |

### Upstream Repositories to Audit

- ReconVLA project page: https://robotic-vision-lab.github.io/reconvla/
- ReconVLA linked implementation: https://github.com/robotic-vision-lab/cqr-vla-uncertainty (availability, licensing, checkpoints, and VRAM requirements must be verified before declaring `R1` feasible)
- UniWM: https://github.com/UWMILab/UniWM (*caveat:* documented autoregressive rollout uses ground-truth actions as inputs — not a closed-loop robot experiment, though memory-enabled vs. memory-disabled modes remain useful for controlled comparison)
- Navigation World Models (NWM): https://github.com/facebookresearch/nwm
- VisualNav Transformer (ViNT, GNM, NoMaD): https://github.com/robodhruv/visualnav-transformer
- SafeVLA: https://safevla.github.io/
- Feynman verification framework: https://github.com/Companion-Inc/feynman
- Existing navigation infrastructure (NavFM): https://github.com/FAVL-AI/navfm

---

## 5. Hardware & Compute Feasibility

*Engineering feasibility estimates (not yet measured benchmarks):*

| Workload | RTX 4080 SUPER (16 GB) | Jetson Orin NX (16 GB) |
|---|---|---|
| GNM / ViNT inference | Primary | Deployment |
| NoMaD inference | Primary | Optimization required |
| Large VLA inference | Quantization/offloading may be needed | Conditional feasibility |
| UniWM full retraining | Not planned | Not planned |
| Conformal calibration | Suitable | Suitable |
| Memory reliability engine | Suitable | Suitable |
| Isaac Sim | Primary | Not planned |
| ROS 2 safety supervisor | Suitable | Primary deployment |
| Full foundation-model pretraining | Outside initial budget | Unsuitable |

### Target Runtime Frequencies

- Low-level robot control: **50 Hz**
- Independent safety supervisor: **50 Hz** (isolated lightweight process; stays alive if learned policy stalls or OOMs)
- LiDAR processing: **10 Hz**
- RGB-D perception: **15–30 Hz**
- Learned navigation policy: **2–10 Hz**
- Memory update: **5–10 Hz**
- Statistical calibration: **Outcome-driven**

Do not co-locate the largest learned model and Isaac Sim on the same 16 GB GPU until combined VRAM usage is profiled.

---

## 6. Benchmark Design — NAVSENTINEL-Bench

### Stress Scenarios (Planned in Isaac Sim)

- **S1 — Dynamic obstacle:** Unexpected pedestrian or mobile robot crossing.
- **S2 — Occluded obstacle:** Previously observed obstacle disappears behind a corner.
- **S3 — Visual degradation:** Lighting changes, motion blur, partial camera obstruction.
- **S4 — Memory corruption:** Previously stored environmental information becomes invalid.
- **S5 — Long-horizon navigation:** Revisiting locations after extended observation gaps.
- **S6 — Sensor disagreement:** Latency, stale messages, localization drift, and missing observations.

### Baseline Matrix

| ID | Method | Adaptive | Memory | Recovery |
|---|---|---|---|---|
| `B0` | Unmodified navigation policy | No | Native | No |
| `B1` | Fixed uncertainty threshold | No | Native | Stop |
| `B2` | Offline conformal detector | No | Native | Stop |
| `B3` | Standard ACI | Yes | Native | Stop |
| `B4` | Conventional runtime safety supervisor | No | Optional | Yes |
| `B5` | Adaptive conformal motion planning | Yes | Method-specific | Yes |
| `B6` | Proposed memory-conditioned monitor | Yes | Yes | Stop |
| `B7` | Complete NAVSENTINEL | Yes | Yes | Yes |

Additional simplicity controls: a memory-age threshold and a conventional geometric obstacle tracker.

### Evaluation Scale (Planning Budgets — Final N via Pilot Power Analysis)

- Initial debugging: 60 simulation episodes
- Pilot and variance estimation: 300 simulation episodes
- Main evaluation: up to 2,400 simulation episodes
- Physical robot qualification: 30 controlled trials
- Physical comparative evaluation: 120 controlled trials
- Independent confirmation: separate held-out scenario and seed set

Use paired scenario seeds across methods, episode-level confidence intervals, frozen test partitions, and complete accounting of all failed, aborted, and timed-out episodes.

---

## 7. Proposed Preregistration KPIs & Horizon Risk Warning

*Proposed targets (not expected or achieved results):*

| KPI | Proposed Target |
|---|---|
| Calibration error | Within $\pm 3$ percentage points of nominal 90% coverage on the prespecified evaluation stream |
| Unsafe episode rate | $\ge 30\%$ relative reduction vs. strongest comparable baseline |
| Missed hazard rate | $\le 5\%$ within the defined detectable hazard class |
| Uninformative prediction rate | $\ge 30\%$ relative reduction vs. standard ACI under shift |
| Navigation success | Within 5 percentage points of the strongest comparable safe baseline |
| Warning lead time | Exceeds measured stopping time and system latency for defined hazard scenarios |
| Runtime safety latency | 99th percentile $< 20\text{ ms}$ for the 50 Hz safety supervisor |

Secondary metrics to report: intervention frequency, minimum clearance, mission completion time, recovery success, prediction-set width, GPU memory, and sensor deadline misses.

### Why Per-Step Coverage Is Not Mission Safety

Under independent events with constant per-step failure probability $p = 0.05$ over $T = 100$ decisions:

$$P(\text{at least one failure}) = 1 - (1 - p)^T = 1 - 0.95^{100} \approx 99.41\%$$

Conformal miscoverage is not identical to physical collision probability, and sequential robot decisions are dependent. Theoretical claims must strictly distinguish marginal coverage, time-average coverage, horizon-level risk, and physical constraint satisfaction.

---

## 8. 16-Week Delivery Roadmap (Proposed: 15 Dec 2026 – 5 Apr 2027)

| Gate | Target Date | Deliverable |
|---|---|---|
| **G0** | 21 Dec 2026 | Literature verification (incl. Google Scholar) and novelty audit |
| **G1** | 11 Jan 2027 | Original baseline reproduction (`R1`) or documented reproduction blocker |
| **G2** | 1 Feb 2027 | Formal method, counterexamples, and calibration unit/stress tests |
| **G3** | 15 Feb 2027 | Isaac Sim / ROS 2 closed-loop benchmark (`NAVSENTINEL-Bench`) |
| **G4** | 15 Mar 2027 | Main experiments and ablation results |
| **G5** | 29 Mar 2027 | Controlled physical robot evaluation (`R4`) |
| **G6** | 5 Apr 2027 | Independent critique and manuscript evidence package |

Gates do not advance automatically on failure. If ReconVLA reproduction is blocked by unavailable weights or hardware limits, document the blocker transparently and reproduce a tractable conformal baseline before proceeding to `R2`.

---

## 9. SWOT & Publication Strategy

- **Strengths:** Existing physical robot, RTX 4080 SUPER workstation, Isaac Sim/ROS 2 experience, navigation and assurance background.
- **Weaknesses:** 16 GB VRAM constraint for large world models/VLAs, delayed safety labels, counterfactual validation complexity.
- **Opportunities:** Reusable runtime assurance, long-horizon memory-degradation benchmark, embedded deployment, reproducible statistical safety.
- **Threats:** Fast-moving competing work, vacuous bounds under shift, unreleased upstream checkpoints, sim-to-real gap.

### Target Venues (Verified ICORE/CORE Records)

| Venue | Verified Ranking | Fit |
|---|---|---|
| **ICRA** | ICORE 2026 `A*` | Primary robotics & physical experiments target |
| **IEEE RA-L** | Journal (conference rank N/A) | Primary concise robotics target |
| **IROS** | ICORE 2026 `A` | Intelligent robotic navigation |
| **ECCV** | ICORE 2026 `A*` | Visual world models and perception |
| **NeurIPS / ICML** | ICORE 2026 `A*` | Credible only if a substantial new statistical/theoretical guarantee is proven |
| **RSS** | Portal reports `CORE 2023 TBR` | Robotics science (do not label `A*`) |

---

## 10. Project Initiation Checklist & Unresolved Blockers

### Initiation Tracker (5 / 14 Completed)

- [x] Create independent research charter and hypotheses (`RESEARCH_CHARTER.md`)
- [x] Conduct initial competing-literature investigation (`CITATION_REGISTER.csv`)
- [x] Execute initial calibration experiment (`smoke.py`, `synthetic_trace.csv`, `synthetic_summary.txt`)
- [x] Pass initial calibration unit tests (`test_calibration.py`, `test_log.txt`)
- [x] Create and initialize `FAVL-AI/Navsentinel` repository scaffold
- [ ] Complete Google Scholar citation verification
- [ ] Resolve Feynman authentication and pin its release commit
- [ ] Complete Feynman independent novelty audit
- [ ] Acquire and freeze ReconVLA source and checkpoints (or document blocker)
- [ ] Profile workstation GPU memory and disk capacity
- [ ] Reproduce original ReconVLA experiments (`R1`)
- [ ] Qualify Isaac Sim and ROS 2 interfaces
- [ ] Implement memory-conditioned calibration (`navsentinel/`)
- [ ] Execute independent physical robot qualification (`R4`)

### Open Blockers

1. Google Scholar verification is incomplete (direct automated search access failed).
2. ReconVLA source code, license, checkpoint access, and VRAM needs have not yet been audited or reproduced.
3. Feynman has not yet been installed, authenticated, or executed for NAVSENTINEL.
4. No formal closed-loop or horizon-level mathematical safety guarantee has been established.
5. Isaac Sim and physical robot experiments have not yet been built or run.
