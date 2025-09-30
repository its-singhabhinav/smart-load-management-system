
from typing import Dict, List, Any
from .storage import STORE
from ..algorithms import algorithms as algo

def compute_aggregate_now() -> Dict[str, Any]:
    latest = {}
    for r in list(STORE.readings)[-200:]:
        latest[r['device_id']] = r
    total_kw = sum(x['kw'] for x in latest.values())
    on_count = sum(x['on'] for x in latest.values())
    return {'total_kw': total_kw, 'on_count': on_count, 'devices': latest}

def optimize_peak_shaving(target_peak_kw: float, deferrable_ids: List[str]) -> Dict[str, Any]:
    snap = compute_aggregate_now()
    dev_kw = {k: v['kw'] for k,v in snap['devices'].items()}
    priority = {k: (3 if k in deferrable_ids else 1) for k in dev_kw.keys()}
    shed = algo.priority_shed(dev_kw, priority, target_peak_kw)
    STORE.commands.extend([{'device_id': d, 'command': 'OFF'} for d in shed])
    total_after = snap['total_kw'] - sum(dev_kw[d] for d in shed)
    reduction_pct = 0.0 if snap['total_kw'] == 0 else 100*(snap['total_kw']-total_after)/snap['total_kw']
    return {'before_kw': snap['total_kw'], 'after_kw': total_after, 'shed': shed, 'reduction_pct': reduction_pct}
