# utils/sensor_simulator.py
import random
import pandas as pd
import datetime

def generate_vehicle_data(num_points=50):
    """Simulate EV sensor data"""
    data = []
    start_time = datetime.datetime.now()
    for i in range(num_points):
        point = {
            "timestamp": start_time + datetime.timedelta(seconds=i*60),
            "speed": random.randint(0, 120),          # km/h
            "battery": random.randint(20, 100),       # %
            "temperature": random.randint(20, 100),   # °C
            "engine_health": random.uniform(0.5, 1.0) # 1 = perfect
        }
        data.append(point)
    df = pd.DataFrame(data)
    return df
