import time
import datetime
import sqlite3
import os
import sys
import asyncio
from desktop_notifier import DesktopNotifier, Urgency
from playsound3 import playsound

# --- DETEKSI PATH CERDAS ---
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Cari Database
possible_db_paths = [
    os.path.join(BASE_DIR, "app", "assets", "todo_app.db"),
    os.path.join(BASE_DIR, "app", "todo_app.db"),
    os.path.join(BASE_DIR, "todo_app.db")
]
DB_PATH = next((path for path in possible_db_paths if os.path.exists(path)), None)

# Cari Suara Alarm
possible_sound_paths = [
    os.path.join(BASE_DIR, "app", "assets", "sounds", "alarm.mp3"),
    os.path.join(BASE_DIR, "sounds", "alarm.mp3")
]
SOUND_PATH = next((path for path in possible_sound_paths if os.path.exists(path)), None)

LOG_FILE = os.path.join(BASE_DIR, "alarm.log")

def write_log(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(LOG_FILE, "a") as f:
            f.write(f"[{timestamp}] {message}\n")
    except Exception:
        pass # Abaikan jika gagal menulis log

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
    if SOUND_PATH:
        try:
            # block=False agar program tidak nunggu suara selesai
            playsound(SOUND_PATH, block=False) 
            write_log("Suara alarm diputar.")
        except Exception as e:
            write_log(f"Gagal memutar suara: {e}")
    else:
        write_log("File suara tidak ditemukan.")

def check_deadlines():
    notified_1h = set()
    notified_due = set()

    write_log("=== ALARM DAEMON MENYALA ===")
    if DB_PATH:
        write_log(f"Database ditemukan di: {DB_PATH}")
    else:
        write_log("⚠️ DATABASE TIDAK DITEMUKAN! Alarm tidak bisa berjalan.")

    while True:
        try:
            if not DB_PATH or not os.path.exists(DB_PATH):
                time.sleep(10)
                continue

            conn = sqlite3.connect(DB_PATH)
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
                except ValueError:
                    continue

                # Konversi jam deadline ke waktu lokal laptop user (WIB/WITA/WIT)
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