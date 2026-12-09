import os
import requests
from dotenv import load_dotenv

try:
    load_dotenv()
except Exception:
    pass 

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8080/api")

def get_dashboard_stats():
    """Mengambil data statistik & chart dari backend"""
    try:
        response = requests.get(f"{BASE_URL}/dashboard")
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

def get_tasks(search=None, priority=None, date=None):
    params = {}
    if search: params["search"] = search
    if priority: params["priority"] = priority
    if date: params["date"] = date

    try:
        response = requests.get(f"{BASE_URL}/tasks", params=params)
        
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []

def create_task(data: dict):
    try:
        response = requests.post(f"{BASE_URL}/tasks", json=data)
        return response.status_code in [200, 201]
    except requests.exceptions.ConnectionError:
        return False

def update_task(task_id, data: dict):
    try:
        response = requests.put(f"{BASE_URL}/tasks/{task_id}", json=data)
        return response.status_code in [200, 204]
    except requests.exceptions.ConnectionError:
        return False

def delete_task(task_id):
    try:
        response = requests.delete(f"{BASE_URL}/tasks/{task_id}")
        return response.status_code in [200, 204]
    except requests.exceptions.ConnectionError:
        return False