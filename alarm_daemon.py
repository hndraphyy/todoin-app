import time
import datetime
import sqlite3
import os
import asyncio
from desktop_notifier import DesktopNotifier, Urgency
from playsound3 import playsound

# Konfigurasi Path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "backend", "todo_app.db")
SOUND_PATH = os.path.join(BASE_DIR, "frontend", "assets", "sounds", "alarm.mp3")

async def send_notification(title, message, is_urgent=False):
    notifier = DesktopNotifier(app_name="Todoin Alarm")
    await notifier.send(
        title=title,
        message=message,
        urgency=Urgency.Critical if is_urgent else Urgency.Normal,
    )

def play_alarm():
    if os.path.exists(SOUND_PATH):
        try:
            playsound(SOUND_PATH)
        except Exception as e:
            print(f"[Audio Error] Gagal memutar suara: {e}")
    else:
        print(f"[Audio Warning] File suara tidak ditemukan di {SOUND_PATH}")

def check_deadlines():
    # Set untuk mencegah alarm berbunyi berulang-ulang
    notified_1h = set()
    notified_due = set()

    print("Todoin Alarm Daemon aktif di latar belakang...")

    while True:
        try:
            # Buka database SQLite langsung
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

            # Gunakan UTC untuk perbandingan yang adil
            now = datetime.datetime.now(datetime.timezone.utc)

            for task in tasks:
                task_id, title, deadline_str = task
                
                try:
                    # Parsing format waktu dari backend (ISO 8601)
                    deadline_dt = datetime.datetime.fromisoformat(deadline_str.replace("Z", "+00:00"))
                except ValueError:
                    continue

                diff_seconds = (deadline_dt - now).total_seconds()

                # 1. ALARM PERTAMA: 1 Jam Sebelum Deadline (Jendela 55-60 menit)
                if 3300 <= diff_seconds <= 3600 and task_id not in notified_1h:
                    notified_1h.add(task_id)
                    print(f"[ALARM 1 JAM] Tugas: {title}")
                    asyncio.run(send_notification(
                        "Deadline Kurang 1 Jam!", 
                        f"Tugas '{title}' akan jatuh tempo pada {deadline_dt.astimezone().strftime('%H:%M')}.",
                        is_urgent=False
                    ))
                    play_alarm()

                # 2. ALARM KEDUA: Tepat Saat Deadline (Toleransi -30 s/d 30 detik)
                elif -30 <= diff_seconds <= 30 and task_id not in notified_due:
                    notified_due.add(task_id)
                    print(f"[ALARM DEADLINE] Tugas: {title}")
                    asyncio.run(send_notification(
                        "Waktu Deadline Telah Tiba!", 
                        f"Tugas '{title}' sudah melewati batas waktu.",
                        is_urgent=True
                    ))
                    play_alarm()

        except Exception as e:
            print(f"[Daemon Error] {e}")
        
        # Cek setiap 30 detik (Sangat ringan, CPU ~0%)
        time.sleep(30)

if __name__ == "__main__":
    check_deadlines()