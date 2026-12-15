# NAVSENTINEL

**Memory-conditioned, distribution-shift-aware safety assurance for embodied AI.**

> **Current Status (G0 — Calibration Sanity Check):** Executable synthetic smoke test and research governance scaffold only. No physical robot, Isaac Sim environment, original ReconVLA reproduction, or Feynman independent audit has been executed yet. Google Scholar citation verification remains open. **No novelty, SOTA, or physical safety guarantee is established by this repository at this stage.**

---

## Research Question

> Can an autonomous robot reliably anticipate its own failures and intervene before an unsafe event occurs, even when its previous actions and imperfect memory continuously change the distribution of its observations?

Rather than building another Vision-Language-Action (VLA) navigation model solely to raise success rates, NAVSENTINEL investigates the interaction between **memory degradation**, **policy-induced feedback distribution shift**, **delayed or intervention-censored safety outcomes**, and **runtime statistical calibration** for long-horizon mobile navigation.

See [RESEARCH_CHARTER.md](RESEARCH_CHARTER.md) for the complete blueprint, hypotheses (`H1`–`H5`), competing literature analysis, benchmark specification (`NAVSENTINEL-Bench`), and 16-week gate roadmap (`G0`–`G6`).

---

## Executed Experiment — G0 Starter Calibration Sanity Check (v0.1)

The frozen G0 starter files at the repository root implement a reference split-conformal order statistic and an immediate-feedback, unprojected Adaptive Conformal Inference (ACI) scalar update (Python 3 standard library only):

- `calibration.py` — finite-sample split conformal quantile (`threshold`) and unprojected ACI update (`ACI`).
- `smoke.py` — deterministic synthetic stream (500 calibration scores + 1,500 test scores across `nominal`, `shift`, and `return` regimes, fixed seed `42`).
- `test_calibration.py` — 5 unit tests covering quantile behavior, extreme $\alpha$ handling, ACI updates, determinism, and miss bookkeeping.
- `synthetic_trace.csv`, `synthetic_summary.txt`, `test_log.txt` — recorded outputs from the G0 sanity check.

### Run Locally (Python 3 stdlib only)

```sh
python3 -m unittest -v
python3 smoke.py
```

### Recorded G0 Synthetic Results (Seed 42)

| Regime | Observations | Fixed Offline Miscoverage | Adaptive (ACI) Miscoverage | Uninformative Full Sets (`aci_full`) | Empty Sets (`aci_empty`) |
|---|---:|---:|---:|---:|---:|
| Nominal | 500 | 10.2% (`0.102`) | 10.2% (`0.102`) | 0.0% (`0.000`) | 0.0% (`0.000`) |
| Distribution shift | 500 | 48.4% (`0.484`) | 10.8% (`0.108`) | **59.2% (`0.592`)** | 0.0% (`0.000`) |
| Return to nominal | 500 | 8.8% (`0.088`) | 9.0% (`0.090`) | 0.2% (`0.002`) | 0.0% (`0.000`) |
| **Overall** | **1,500** | **22.5% (`0.225`)** | **10.0% (`0.100`)** | **19.8% (`0.198`)** | **0.0% (`0.000`)** |

**Key takeaway and caveat:** The synthetic stream is exogenous and is **not** evidence about policy feedback, memory, failure detection, or physical safety. In particular, ACI achieved ~10% target miscoverage under shift partly by outputting unbounded, uninformative prediction sets on **59.2%** of shifted steps. Do not silently clip the ACI state or discard infinite thresholds; always report the uninformative-set rate alongside coverage.

**Starter References:**
- Gibbs & Candès (2021), *Adaptive Conformal Inference Under Distribution Shift*, NeurIPS — https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html
- Tibshirani et al. (2019), *Conformal Prediction Under Covariate Shift*, NeurIPS — https://papers.neurips.cc/paper_files/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html

---

## Repository Architecture

Only the G0 calibration sanity check files and research governance artifacts are currently populated. Subdirectories below represent the planned research architecture scaffolded for Gates `G0`–`G6` and are **not** yet implemented unless explicitly marked.

| Path | Role | Current Status |
|---|---|---|
| `calibration.py`, `smoke.py`, `test_calibration.py`, `synthetic_trace.csv`, `synthetic_summary.txt`, `test_log.txt` | G0 calibration sanity check code, tests, and recorded outputs | **Implemented & Verified (G0)** |
| `RESEARCH_CHARTER.md` | Full research blueprint, hypotheses, architecture, KPIs, and roadmap | **Authored (Draft v0.1)** |
| `AGENTS.md` | Independent research & reproduction verification protocol | **Authored (Active)** |
| `CLAIMS.md` | Verification ledger (`VERIFIED` / `PARTIALLY VERIFIED` / `UNVERIFIED` / `CONTRADICTED`) | **Authored (Active)** |
| `CITATION_REGISTER.csv` | Literature & competing-work register with Scholar/venue audit status | **Populated (Scholar Audit Open)** |
| `upstream/{reconvla,visualnav,uniwm}` | Pinned upstream repositories and license/checkpoint audits | Scaffolded (Planned — G1) |
| `research/{hypotheses,literature,preregistration,mathematics,counterexamples,limitations}` | Formal theory, counterexamples, preregistration, and literature reviews | Scaffolded (Planned — G0–G2) |
| `navsentinel/{perception,policies,memory,uncertainty,conformal,feedback,safety,recovery}` | Core NAVSENTINEL Python package modules | Scaffolded (Planned — G2–G3) |
| `simulation/{isaac_sim,scenarios,fault_injection}` | Isaac Sim environments and NAVSENTINEL-Bench scenarios (`S1`–`S6`) | Scaffolded (Planned — G3) |
| `ros2_ws/src/{navigation_adapter,memory_monitor,conformal_monitor,safety_supervisor,evidence_logger}` | ROS 2 runtime nodes including independent 50 Hz safety supervisor | Scaffolded (Planned — G3–G5) |
| `benchmarks/{manifests,baselines,metrics,evaluators}` | Frozen evaluation manifests, baseline wrappers (`B0`–`B7`), and metrics | Scaffolded (Planned — G3–G4) |
| `experiments/{reproduction,pilot,ablations,physical_robot}` | Experimental protocols and logs for `R1`–`R4` | Scaffolded (Planned — G1–G5) |
| `assurance/{feynman,independent_reviews,negative_controls,evidence_ledger}` | Feynman audits, negative controls, and evidence integrity ledger | Scaffolded (G0 Quality Gate Recorded) |
| `tests/`, `artifacts/`, `paper/` | Automated test suites, experiment artifacts, and manuscript assets | Scaffolded (Planned — G1–G6) |

---

## Hardware Platform

- **Workstation:** NVIDIA RTX 4080 SUPER (16 GB VRAM) — primary simulation (Isaac Sim), offline model inference, calibration experiments, and ablations.
- **Physical Robot:** Yahboom ROSMASTER M3 Pro with Jetson Orin NX (16 GB) — onboard perception, independent 50 Hz ROS 2 safety supervisor, and controlled physical trials (`R4`).

---

## Immediate Next Gates

1. Complete mandatory Google Scholar title, author, DOI, and venue audit across `CITATION_REGISTER.csv`.
2. Resolve Feynman authentication, pin its release commit, and execute the independent novelty and ReconVLA audits.
3. Audit upstream ReconVLA implementation, licensing, checkpoint availability, and workstation VRAM feasibility before declaring `R1` reproduction feasible.
4. Formalize memory-conditioned nonconformity scoring, intervention-censoring semantics, and counterexamples (`G2`).
5. Build independent Isaac Sim / ROS 2 closed-loop benchmark (`G3`), run controlled ablations (`G4`), and qualify physical robot trials (`G5`).
