# SEG1202-MongDBBenchmarks
Reproducible benchmarking scripts evaluating how compound-index ordering (specifically Equality–Sort–Range, ESR) and query selectivity affect MongoDB query-planner behavior, read latency, storage footprint, and statistical significance.


**Environment \& Setup**

OS: Microsoft Windows 10/11

Database: MongoDB Community Server (WiredTiger engine; configure cache size in mongod.cfg and restart before benchmarking)

Python: Python 3.13.x


Install dependencies

```powershell

python -m pip install -r requirements.txt


Execution Order
Seed deterministic datasets (e.g., seed = 42 across target collection sizes):
python scripts/seed\_data.py

Run benchmark \& explain() capture (clear plan cache between configurations, run warm-ups, log latencies and index sizes):
python scripts/run\_benchmarks.py

Compute statistics \& generate charts (mean, p50, p95, p99, Welch's t-test, Mann–Whitney U test, and 300 DPI plots):
python scripts/analyze\_results.py


Outputs
results: Raw latency logs (latencies.csv), aggregated metrics (summary\_stats.csv), hypothesis tests (stat\_tests.csv), planner diagnostics (explain\_stats.csv), and index storage stats (storage\_stats.csv).
charts: Exported figures (fig1\_latency\_1m.png, fig2\_scaling\_high\_sel.png).

