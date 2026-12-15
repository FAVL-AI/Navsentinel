"""Deterministic synthetic score stream; deliberately NOT closed-loop."""
import csv
import math
import random
from pathlib import Path
from calibration import ACI, threshold


def run(seed=42):
    rng = random.Random(seed)
    calibration = sorted(abs(rng.gauss(0, 1)) for _ in range(500))
    aci = ACI()
    fixed_q = threshold(calibration, aci.target)
    rows = []
    for regime, scale in [('nominal', 1), ('shift', 2.5), ('return', 1)]:
        for _ in range(500):
            score = abs(rng.gauss(0, scale))
            q = threshold(calibration, aci.alpha)
            miss = int(score > q)
            rows.append(dict(step=len(rows), regime=regime, score=score,
                             fixed_miss=int(score > fixed_q), aci_miss=miss,
                             aci_alpha=aci.alpha, aci_threshold=q,
                             aci_full=int(q == math.inf), aci_empty=int(q == -math.inf)))
            aci.update(miss)
    # Exact algebraic identity for immediate, unprojected updates.
    observed = sum(r['aci_miss'] for r in rows) / len(rows)
    expected = aci.target + (aci.target - aci.alpha) / (aci.gamma * len(rows))
    assert abs(observed - expected) < 1e-12
    return rows


def main():
    rows = run()
    with Path(__file__).with_name('synthetic_trace.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for regime in ['nominal', 'shift', 'return', 'ALL']:
        r = [x for x in rows if regime == 'ALL' or x['regime'] == regime]
        print(regime, 'n=', len(r), *(f'{k}={sum(x[k] for x in r)/len(r):.3f}' for k in ['fixed_miss','aci_miss','aci_full','aci_empty']))

if __name__ == '__main__':
    main()
