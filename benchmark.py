"""Compare the learned scheduler with classic policies on unseen workloads.

Run `python train_imitation.py` first.
"""
import joblib
import numpy as np

from cpu_env import generate_workload, simulate
from run_learned_scheduler import simulate_learned

SEEDS = range(100000, 100015)  # training uses seeds 11 to 510
POLICIES = ("srtf", "sjf", "priority", "rr")

model = joblib.load("models/scheduler_imitation.pkl")
model.n_jobs = 1

results = {name: [] for name in ("learned", *POLICIES)}
for seed in SEEDS:
    workload = generate_workload(n=12, seed=seed, lam=7)
    results["learned"].append(simulate_learned(workload, model)[1])
    for policy in POLICIES:
        results[policy].append(simulate(workload, policy=policy, time_quantum=2).metrics)

print(f"{'policy':<10}{'avg wait':>10}{'avg turnaround':>16}")
for name, rows in results.items():
    wait = np.mean([r["avg_wait"] for r in rows])
    turnaround = np.mean([r["avg_tat"] for r in rows])
    print(f"{name:<10}{wait:>10.2f}{turnaround:>16.2f}")
