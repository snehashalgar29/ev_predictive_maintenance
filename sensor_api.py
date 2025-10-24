import requests
import pandas as pd

def get_live_vehicle_data(api_url, num_points=50):
    """
    Fetches real-time EV sensor data from API
    """
    df = pd.DataFrame()
    for _ in range(num_points):
        try:
            response = requests.get(api_url)
            data = response.json()
            df = pd.concat([df, pd.DataFrame([data])], ignore_index=True)
        except Exception as e:
            print("Error fetching data:", e)
    return df
