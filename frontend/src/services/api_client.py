import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")

if not BASE_URL:
    raise ValueError("ERROR: Variabel BASE_URL tidak ditemukan .env!")

def get_tasks():
    try:
        response = requests.get(f"{BASE_URL}/tasks")
        if response.status_code == 200:
            return response.json()
        return []
    except requests.exceptions.ConnectionError:
        print("ERROR: Gagal terhubung ke Backend. Pastikan server Golang menyala!")
        return []

def create_task(data: dict):
    try:
        response = requests.post(f"{BASE_URL}/tasks", json=data)
        if response.status_code in [200, 201]:
            return True
        return False
    except requests.exceptions.ConnectionError:
        print("ERROR: Gagal terhubung ke Backend.")
        return False

def get_tasks():
    try:
        response = requests.get(f"{BASE_URL}/tasks")
        if response.status_code == 200:
            data = response.json()
            print("=== ISI DARI BACKEND GOLANG ===")
            print(data) # <-- CCTV 1
            print("===============================")
            return data
        return []
    except requests.exceptions.ConnectionError:
        print("ERROR: Gagal terhubung ke Backend.")
        return []