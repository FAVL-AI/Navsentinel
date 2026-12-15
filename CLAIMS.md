# CLAIMS.md — NAVSENTINEL Verification & Claims Ledger

Every scientific, engineering, and bibliographic claim in NAVSENTINEL is tracked here and classified strictly as `VERIFIED`, `PARTIALLY VERIFIED`, `UNVERIFIED`, or `CONTRADICTED`. No claim may be promoted to `VERIFIED` without reproducible evidence paths and human review.

---

## Active Claims Register

| Claim ID | Statement | Status | Evidence Path(s) | Notes / Open Blockers |
|---|---|---|---|---|
| **C001** | Reference split-conformal quantile and unprojected ACI scalar update pass all 5 unit tests deterministically (Python 3 stdlib). | `VERIFIED` | `calibration.py`, `test_calibration.py`, `test_log.txt` | Verified via `python3 -m unittest -v` (5/5 passed, 0.007s–0.009s). |
| **C002** | On a 1,500-step exogenous synthetic Gaussian stream (500 calibration, seed 42), offline calibration miscoverage rises to 48.4% under variance shift (`scale=2.5`), while unprojected ACI holds shift miscoverage at 10.8% (10.0% overall) by emitting unbounded full prediction sets on 59.2% of shifted steps. | `VERIFIED` | `smoke.py`, `synthetic_trace.csv`, `synthetic_summary.txt` | Algebraic identity verified to `< 1e-12`. **Not** evidence of closed-loop behavior, memory dynamics, or physical safety. |
| **C003** | Core peer-reviewed foundation papers (11 papers) and 2 competing 2026 adaptive conformal robotics papers exist in official proceedings/indexes and establish that plain online conformal prediction for robotics is not novel. | `PARTIALLY VERIFIED` | `CITATION_REGISTER.csv`, `RESEARCH_CHARTER.md` | Cross-checked via official proceedings/publisher records; **blocked** from `VERIFIED` until manual Google Scholar verification gate is completed. |
| **C004** | Target conference rankings (ICRA/ECCV/NeurIPS/ICML `A*`, IROS `A`, RSS `CORE 2023 TBR`, RA-L journal N/A) match official ICORE/CORE portal records. | `PARTIALLY VERIFIED` | `RESEARCH_CHARTER.md`, `CITATION_REGISTER.csv` | Retrieved during initial literature screening; preserve timestamped ICORE export snapshot under `research/literature/` at G0 sign-off. |
| **C005** | ReconVLA (`R1`) is reproducible on the RTX 4080 SUPER (16 GB) workstation using official code and checkpoints. | `UNVERIFIED` | — | Upstream implementation (`cqr-vla-uncertainty`), licensing, checkpoints, and VRAM requirements not yet audited. |
| **C006** | Independent Feynman literature, citation, reproduction, and novelty audits support the narrowed NAVSENTINEL research gap. | `UNVERIFIED` | `assurance/feynman/README.md` | Feynman CLI not yet installed, authenticated, pinned, or executed for NAVSENTINEL. |
| **C007** | **H1:** Memory-conditioned adaptive calibration reduces unsafe navigation events and improves calibration under policy-induced shift vs. offline detectors without excessive interruption. | `UNVERIFIED` | — | Requires `G2` formalization, `G3` Isaac Sim / ROS 2 benchmark, and `G4` controlled experiments. |
| **C008** | **H2:** Memory reliability predicts future navigation errors beyond instantaneous visual uncertainty. | `UNVERIFIED` | — | Must be tested against non-learned memory-age threshold and geometric tracker controls. |
| **C009** | **H3:** Intervention-aware calibration is more reliable than calibration ignoring interventions and outcome censoring. | `UNVERIFIED` | — | Requires explicit separation of factual vs. simulator counterfactual logs. |
| **C010** | **H4:** Memory-conditioned nonconformity scores reduce uninformative full prediction sets compared with standard ACI under shift. | `UNVERIFIED` | — | Directly motivated by C002 (59.2% uninformative full sets under shift). |
| **C011** | **H5:** The NAVSENTINEL runtime stack (including 50 Hz independent safety supervisor with p99 < 20 ms) is computationally viable on the Yahboom ROSMASTER M3 Pro (Jetson Orin NX 16 GB). | `UNVERIFIED` | — | Hardware feasibility table in `RESEARCH_CHARTER.md` is an engineering estimate only; no onboard profiling executed yet. |
| **C012** | A formal statistical guarantee links memory-conditioned online calibration to horizon-level or closed-loop navigation safety. | `UNVERIFIED` | — | No theorem or proof exists yet; per-step coverage does not imply mission-level safety. |

---

## Explicit Non-Claims

- No SOTA or first-of-its-kind claim is made.
- No closed-loop simulation, physical robot validation, or safety certification has been performed.
- No UniWM autoregressive rollout with ground-truth actions may be cited as closed-loop navigation evidence.
