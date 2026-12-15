# Feynman Independent Research Validation

**Status:** `NOT YET EXECUTED` (Blocker: Feynman CLI not installed/authenticated in the G0 starter environment; prior authentication failure from TRACE must be resolved before relying on Feynman output.)

## Pinned Setup Protocol

Use [Companion-Inc/Feynman](https://github.com/Companion-Inc/feynman), pinned to an explicit commit SHA recorded in this directory:

```sh
git clone https://github.com/Companion-Inc/feynman.git
cd feynman
git rev-parse HEAD
npm ci
npm test
feynman setup
```

## Planned G0–G1 Validation Commands

1. **Literature & Novelty Investigation**
   ```sh
   feynman deepresearch \
     "Closed-loop conformal safety guarantees for long-horizon embodied navigation under policy-induced distribution shift, memory corruption, delayed feedback and intervention-dependent outcomes. Identify competing methods and falsify novelty claims."
   ```

2. **ReconVLA Source & Claims Audit**
   ```sh
   feynman audit "https://arxiv.org/abs/2604.16677"
   ```

3. **ReconVLA Replication Protocol**
   ```sh
   feynman replicate "https://arxiv.org/abs/2604.16677"
   ```

4. **Competing Methods Comparison**
   ```sh
   feynman compare \
     "Adaptive conformal inference, feedback covariate shift, robust conformal CBF controllers, memory-conditioned uncertainty and safe interactive robot planning."
   ```

## Archival Requirements

For every run, preserve under this directory:
- Exact Feynman commit SHA and CLI version
- Raw command outputs and provenance manifests
- Identified critiques, counterexamples, and unresolved disagreements
- Explicit human sign-off decisions
