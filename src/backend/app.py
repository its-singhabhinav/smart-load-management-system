
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import yaml
from ..storage.storage import STORE
from ..control.control import compute_aggregate_now, optimize_peak_shaving

app = FastAPI(title="Smart Load Management System")

class OptimizeReq(BaseModel):
    target_peak_kw: float
    deferrable_ids: Optional[List[str]] = None

class CommandReq(BaseModel):
    device_id: str
    command: str  # 'ON'/'OFF'

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/loads/now")
def loads_now():
    return compute_aggregate_now()

@app.post("/control/optimize")
def control_optimize(req: OptimizeReq):
    cfg = _load_cfg()
    defers = req.deferrable_ids or cfg['plant'].get('deferrable_load_ids', [])
    result = optimize_peak_shaving(req.target_peak_kw, defers)
    return result

@app.post("/control/command")
def control_command(req: CommandReq):
    STORE.commands.append(req.dict())
    return {"status": "accepted", "command": req.dict()}

@app.get("/reports/savings")
def report_savings():
    agg = compute_aggregate_now()
    return {"current_total_kw": agg['total_kw'], "commands_issued": STORE.commands[-20:]}

def _load_cfg() -> Dict[str, Any]:
    with open("config.yaml","r",encoding="utf-8") as f:
        return yaml.safe_load(f)
