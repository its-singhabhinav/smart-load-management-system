
import time, numpy as np, pandas as pd
from ..storage.storage import STORE

def run_simulation(devices_csv: str, baseline_csv: str, speed: float = 5.0):
    devices = pd.read_csv(devices_csv)
    schedule = pd.read_csv(baseline_csv, parse_dates=['timestamp']).sort_values('timestamp')
    for ts, slot_df in schedule.groupby('timestamp'):
        for _, row in slot_df.iterrows():
            did = row['device_id']; on = int(row['on'])
            base_kw = float(devices.loc[devices['device_id']==did, 'base_kw'].iloc[0])
            kw = max(0.0, np.random.normal(base_kw, base_kw*0.1))
            STORE.readings.append({'timestamp': ts.isoformat(), 'device_id': did, 'kw': kw if on else 0.0, 'on': on})
        time.sleep(0.2/max(speed,1.0))
