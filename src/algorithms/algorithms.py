
from typing import Dict, List
import numpy as np

def round_robin(load_states: Dict[str, bool], step: int) -> Dict[str, bool]:
    ids = sorted(load_states.keys())
    idx = step % len(ids)
    result = {k: False for k in ids}
    result[ids[idx]] = True
    return result

def priority_shed(power_kw: Dict[str, float], priority: Dict[str, int], target_peak_kw: float) -> List[str]:
    total = sum(power_kw.values())
    if total <= target_peak_kw:
        return []
    order = sorted(power_kw.keys(), key=lambda k: (priority.get(k,3), power_kw[k]), reverse=True)
    shed=[]; running=total
    for dev in order:
        if running <= target_peak_kw: break
        shed.append(dev); running -= power_kw[dev]
    return shed

def threshold_based(current_kw: Dict[str, float], threshold_kw: float) -> List[str]:
    total = sum(current_kw.values())
    if total <= threshold_kw: return []
    avg = total/len(current_kw)
    return [k for k,v in current_kw.items() if v >= avg]

def shift_deferrable(schedule: np.ndarray, deferrable_mask: np.ndarray, window: int = 4) -> np.ndarray:
    sched = schedule.copy()
    agg = sched.sum(axis=0)
    peak_idx = int(np.argmax(agg))
    for i,is_def in enumerate(deferrable_mask):
        if not is_def: continue
        on_slots = np.where(sched[i]==1)[0]
        for s in on_slots:
            if s == peak_idx:
                candidates = list(range(max(0, s-window), s)) + list(range(s+1, min(s+window+1, sched.shape[1])))
                if not candidates: continue
                best = min(candidates, key=lambda c: agg[c])
                if agg[best] < agg[s]:
                    sched[i, s] = 0; sched[i, best] = 1
                    agg[s] -= 1; agg[best] += 1
    return sched
