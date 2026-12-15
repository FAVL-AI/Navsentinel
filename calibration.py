"""Reference split-conformal quantile and immediate-feedback ACI sanity check.
Not a robot experiment, not a ReconVLA reproduction, and not a safety proof.
"""
import math


def threshold(sorted_scores, alpha):
    """Finite-sample split CP order statistic with full/empty conventions."""
    if not sorted_scores:
        raise ValueError('Calibration scores cannot be empty')
    if alpha <= 0:
        return math.inf
    if alpha >= 1:
        return -math.inf
    k = math.ceil((len(sorted_scores) + 1) * (1 - alpha))
    return math.inf if k > len(sorted_scores) else sorted_scores[k - 1]


class ACI:
    """Unprojected ACI update; assumes feedback for each prediction in order."""
    def __init__(self, alpha=0.1, gamma=0.02):
        if not 0 < alpha < 1 or gamma <= 0:
            raise ValueError('Require 0 < alpha < 1 and gamma > 0')
        self.target = self.alpha = alpha
        self.gamma = gamma

    def update(self, miss):
        if miss not in (0, 1):
            raise ValueError('miss must be binary')
        self.alpha += self.gamma * (self.target - miss)
