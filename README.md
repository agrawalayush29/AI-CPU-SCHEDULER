# AI CPU Scheduler

A random forest that learns CPU scheduling by imitating shortest remaining time first (SRTF), tested in a simulated operating system.

## Results

Averages over 15 workloads the model had not seen, with 12 processes each:

| Scheduler | Average wait (ticks) | Average turnaround (ticks) |
| --- | --- | --- |
| SRTF (the teacher) | 16.21 | 23.35 |
| **Learned model** | **16.93** | **24.07** |
| Shortest job first | 20.13 | 27.27 |
| Priority | 30.96 | 38.10 |
| Round robin (quantum 2) | 34.16 | 41.29 |

The learned model's average wait is within 5% of SRTF. Like SRTF, it uses each process's remaining time, which a real operating system can only estimate.

## How it works

1. `cpu_env.py` simulates process arrivals, bursts, and priorities, and implements the classic policies.
2. `train_imitation.py` records SRTF's choice at every tick across 500 workloads and trains a random forest to predict it.
3. `run_learned_scheduler.py` runs the trained model as a scheduler.
4. `app.py` serves the simulator through FastAPI with a small web page.

## Run it

```bash
pip install -r requirements.txt
python train_imitation.py    # saves models/scheduler_imitation.pkl
python benchmark.py          # reproduces the table above
uvicorn app:app --reload     # http://localhost:8000
```

## Stack

Python, scikit-learn, pandas, NumPy, and FastAPI.
