
# Smart Load Management System (IoT · Power Systems · Load Algorithms)

An end‑to‑end reference implementation for **real‑time load monitoring & control** in industrial setups:
- **IoT sensor integration** (simulated publisher; optional MQTT).
- **Load balancing algorithms** (peak shaving, priority-based, round-robin, threshold-based).
- **Demand response**: cut peaks in simulation by rescheduling deferrable loads.
- **FastAPI backend** exposing APIs for monitoring/control.
- **Excel template** for reporting and parameter tweaks.

## Quickstart

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

# Run server
uvicorn src.backend.app:app --reload --port 8000
# In another terminal, run simulator
python scripts/run_simulation.py
```
Open: http://127.0.0.1:8000/docs

## Config
Edit `config.yaml` (peak limit, deferrable loads, MQTT options).
