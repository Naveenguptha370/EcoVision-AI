"""CPU inference latency benchmark utility."""

from __future__ import annotations

import time
from typing import Callable, Dict, List

import numpy as np


def benchmark_callable(fn: Callable[[], object], warmup: int = 5, runs: int = 30) -> Dict[str, float]:
    for _ in range(warmup):
        fn()
    timings: List[float] = []
    for _ in range(runs):
        t0 = time.perf_counter()
        fn()
        timings.append((time.perf_counter() - t0) * 1000.0)
    arr = np.asarray(timings, dtype=np.float64)
    return {
        "runs": float(runs),
        "min_ms": round(float(np.min(arr)), 2),
        "mean_ms": round(float(np.mean(arr)), 2),
        "p50_ms": round(float(np.percentile(arr, 50)), 2),
        "p95_ms": round(float(np.percentile(arr, 95)), 2),
        "max_ms": round(float(np.max(arr)), 2),
    }
