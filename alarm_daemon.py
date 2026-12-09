import time
import datetime
import sqlite3
import os
import sys
import asyncio
from desktop_notifier import DesktopNotifier, Urgency
from playsound3 import playsound

# Folder data global yang dipakai bersama oleh Backend Golang dan Alarm Daemon
APP_DATA_DIR = os.path.join(os.path.expanduser("~"), ".todoin-app")
os.makedirs(APP_DATA_DIR, exist_ok=True)

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(os.path.abspath(sys.executable))
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 1. Cari Database SQLite (Prioritaskan ~/.todoin-app/todo_app.db)
possible_db_paths = [
    os.path.join(APP_DATA_DIR, "todo_app.db"),
    os.path.join(BASE_DIR, "todo_app.db"),
    os.path.abspath(os.path.join(BASE_DIR, "..", "backend", "todo_app.db")),
]

# 2. Cari Suara Alarm di semua kemungkinan struktur build (Linux, Windows, macOS, Dev)
possible_sound_paths = [
    os.path.join(BASE_DIR, "sounds", "alarm.mp3"),
    os.path.join(BASE_DIR, "assets", "sounds", "alarm.mp3"),
    os.path.join(BASE_DIR, "data", "flutter_assets", "sounds", "alarm.mp3"),
    os.path.abspath(os.path.join(BASE_DIR, "..", "Frameworks", "App.framework", "Resources", "flutter_assets", "sounds", "alarm.mp3")),
    os.path.abspath(os.path.join(BASE_DIR, "..", "Resources", "flutter_assets", "sounds", "alarm.mp3")),
    os.path.join(BASE_DIR, "frontend", "assets", "sounds", "alarm.mp3"),
]

SOUND_PATH = next((p for p in possible_sound_paths if os.path.exists(p)), None)
LOG_FILE = os.path.join(APP_DATA_DIR, "alarm.log")
PID_FILE = os.path.join(APP_DATA_DIR, "alarm.pid")

def write_log(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] {message}\n")
    except Exception:
        pass

def find_database():
    return next((p for p in possible_db_paths if os.path.exists(p)), None)

async def send_notification(title, message, is_urgent=False):
    try:
        notifier = DesktopNotifier(app_name="Todoin App")
        await notifier.send(
            title=title,
            message=message,
            urgency=Urgency.Critical if is_urgent else Urgency.Normal,
        )
        write_log(f"Notifikasi terkirim: {title}")
    except Exception as e:
        write_log(f"Gagal kirim notifikasi: {e}")

def play_alarm():
    sound_file = SOUND_PATH or next((p for p in possible_sound_paths if os.path.exists(p)), None)
    if sound_file:
        try:
            playsound(sound_file, block=False)
            write_log(f"Suara alarm diputar dari: {sound_file}")
        except Exception as e:
            write_log(f"Gagal memutar suara: {e}")
    else:
        write_log("File suara alarm.mp3 tidak ditemukan.")

def check_deadlines():
    # Simpan PID agar main.py tahu daemon sudah aktif dan tidak menjalankannya dua kali
    try:
        with open(PID_FILE, "w", encoding="utf-8") as f:
            f.write(str(os.getpid()))
    except Exception:
        pass

    notified_1h = set()
    notified_due = set()

    write_log("=== ALARM DAEMON MENYALA ===")
    write_log(f"Sound path: {SOUND_PATH}")

    while True:
        try:
            db_path = find_database()
            if not db_path:
                time.sleep(10)
                continue

            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, title, deadline_at FROM tasks 
                WHERE status NOT IN ('completed', 'overdue') 
                AND deadline_at IS NOT NULL 
                AND deadline_at != '0001-01-01T00:00:00Z'
            """)
            tasks = cursor.fetchall()
            conn.close()

            now = datetime.datetime.now(datetime.timezone.utc)

            for task in tasks:
                task_id, title, deadline_str = task

                try:
                    deadline_dt = datetime.datetime.fromisoformat(deadline_str.replace("Z", "+00:00"))
                    if deadline_dt.tzinfo is None:
                        deadline_dt = deadline_dt.replace(tzinfo=datetime.timezone.utc)
                except ValueError:
                    continue

                local_deadline = deadline_dt.astimezone()
                jam_deadline = local_deadline.strftime("%H:%M")
                diff_seconds = (deadline_dt - now).total_seconds()

                # 1. ALARM PERTAMA: Kurang 1 Jam
                if 3300 <= diff_seconds <= 3600 and task_id not in notified_1h:
                    notified_1h.add(task_id)
                    write_log(f"[ALARM 1 JAM] Tugas: {title}")
                    asyncio.run(send_notification(
                        "⏳ Pengingat Deadline",
                        f"Tugas '{title}' akan jatuh tempo dalam 1 jam (Pukul {jam_deadline})."
                    ))
                    play_alarm()

                # 2. ALARM KEDUA: Tepat Waktu
                elif -60 <= diff_seconds <= 30 and task_id not in notified_due:
                    notified_due.add(task_id)
                    write_log(f"[ALARM DEADLINE] Tugas: {title}")
                    asyncio.run(send_notification(
                        "🚨 Waktu Deadline Tiba!",
                        f"Tugas '{title}' sudah melewati batas waktu. Segera selesaikan atau tandai selesai.",
                        is_urgent=True
                    ))
                    play_alarm()

        except Exception as e:
            write_log(f"[Daemon Error] {e}")

        time.sleep(30)

if __name__ == "__main__":
    check_deadlines()
