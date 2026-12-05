import os
import requests
from dotenv import load_dotenv

load_dotenv()
BASE_URL = os.getenv("BASE_URL", "http://localhost:8080/api")

def get_tasks():
    try:
        response = requests.get(f"{BASE_URL}/tasks")
        if response.status_code == 200:
            return response.json()
        return []
    except requests.exceptions.ConnectionError:
        print("ERROR: Gagal terhubung ke Backend.")
        return []

def create_task(data: dict):
    try:
        response = requests.post(f"{BASE_URL}/tasks", json=data)
        
        print(f"STATUS BACKEND: {response.status_code}")
        if response.status_code != 201 and response.status_code != 200:
            print(f"PESAN ERROR DARI BACKEND: {response.text}")
            
        return response.status_code in [200, 201]
    except requests.exceptions.ConnectionError:
        print("ERROR: Gagal terhubung ke Backend.")
        return False