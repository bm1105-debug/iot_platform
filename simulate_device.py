import requests
import random
import time
from datetime import datetime
import uuid

# Configuration
API_URL = "http://localhost:8000/api/data/"
DEVICE_ID = str(uuid.uuid4())  # Generate a unique UUID for this device
API_KEY = "your_api_key_here"
INTERVAL = 10  # seconds between readings

def generate_sensor_data():
    """Simulate sensor readings"""
    return {
        "temperature": round(random.uniform(20.0, 30.0), 2),
        "humidity": round(random.uniform(40.0, 80.0), 2),
        "pressure": round(random.uniform(990.0, 1020.0), 2)
    }

def send_data():
    """Send data to the IoT platform"""
    payload = {
        "device_id": DEVICE_ID,
        "api_key": API_KEY,
        "data": generate_sensor_data()
    }
    
    try:
        response = requests.post(API_URL, json=payload, timeout=5)
        
        if response.status_code == 200:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"✅ [{timestamp}] Data sent: {payload['data']}")
        else:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"❌ [{timestamp}] Error {response.status_code}: {response.text}")
            
    except requests.exceptions.ConnectionError:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"❌ [{timestamp}] Connection Error: Django server not running at {API_URL}")
    except Exception as e:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"❌ [{timestamp}] Error: {str(e)}")

if __name__ == "__main__":
    print("🚀 IoT Device Simulator Started")
    print(f"📡 Device ID: {DEVICE_ID}")
    print(f"📡 Sending to: {API_URL}")
    print("-" * 50)
    
    while True:
        send_data()
        time.sleep(INTERVAL)
