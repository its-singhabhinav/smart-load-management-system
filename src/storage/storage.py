
from collections import deque

class Store:
    def __init__(self, max_points: int = 500):
        self.devices = {}
        self.readings = deque(maxlen=max_points)  # dict(timestamp, device_id, kw, on)
        self.commands = []

STORE = Store()
