import flet as ft
import os
import subprocess
import sys
import time
import atexit
from src.utils.theme import APP_THEME, APP_DARK_THEME, ThemeManager
from src.utils.localization import L10n
from src.components.sidebar import ModernSidebar
from src.views.dashboard_view import DashboardView
from src.views.task_view import TaskView
from src.views.settings_view import SettingsView

backend_process = None

def stop_backend():
    global backend_process
    if backend_process and backend_process.poll() is None:
        try:
            backend_process.terminate()
            backend_process.wait(timeout=3)
        except Exception:
            backend_process.kill()
        backend_process = None

atexit.register(stop_backend)

def is_pid_running(pid: int) -> bool:
    try:
        os.kill(pid, 0)
        return True
    except Exception:
        return False

def start_backend():
    global backend_process
    if backend_process and backend_process.poll() is None:
        return

    app_data_dir = os.path.join(os.path.expanduser("~"), ".todoin-app")
    os.makedirs(app_data_dir, exist_ok=True)
    log_file_path = os.path.join(app_data_dir, "backend.log")

    exe_name = "todon-backend.exe" if os.name == "nt" else "todon-backend"
    exec_dir = os.path.dirname(os.path.abspath(sys.executable))
    script_dir = os.path.dirname(os.path.abspath(__file__))

    possible_paths = [
        os.path.join(script_dir, "assets", exe_name),
        os.path.abspath(os.path.join("assets", exe_name)),
        os.path.join(exec_dir, "data", "flutter_assets", exe_name),
        os.path.join(exec_dir, "assets", exe_name),
        os.path.join(exec_dir, exe_name),
        os.path.abspath(os.path.join(exec_dir, "..", "Frameworks", "App.framework", "Resources", "flutter_assets", exe_name)),
        os.path.abspath(os.path.join(exec_dir, "..", "Resources", "flutter_assets", exe_name)),
    ]

    backend_path = next((p for p in possible_paths if os.path.exists(p)), None)

    with open(log_file_path, "a", encoding="utf-8") as log_file:
        log_file.write(f"\n--- Startup {time.strftime('%Y-%m-%d %H:%M:%S')} ---\n")
        if not backend_path:
            msg = f"ERROR: '{exe_name}' tidak ditemukan.\n"
            print(msg)
            log_file.write(msg)
            return

        if os.name != "nt":
            try:
                os.chmod(backend_path, 0o755)
            except Exception as e:
                log_file.write(f"Warning chmod: {e}\n")

        try:
            startupinfo = None
            if os.name == "nt":
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

            backend_process = subprocess.Popen(
                [backend_path],
                startupinfo=startupinfo,
                cwd=app_data_dir,
                stdout=log_file,
                stderr=log_file,
            )
            time.sleep(1.5)
            log_file.write(f"Backend berjalan dengan PID: {backend_process.pid}\n")
        except Exception as e:
            err = f"Gagal menjalankan backend: {e}\n"
            print(err)
            log_file.write(err)

def start_alarm_daemon():
    app_data_dir = os.path.join(os.path.expanduser("~"), ".todoin-app")
    os.makedirs(app_data_dir, exist_ok=True)
    pid_file = os.path.join(app_data_dir, "alarm.pid")

    # Cek apakah alarm_daemon sudah berjalan di latar belakang
    if os.path.exists(pid_file):
        try:
            with open(pid_file, "r", encoding="utf-8") as f:
                old_pid = int(f.read().strip())
            if is_pid_running(old_pid):
                print(f"Alarm daemon sudah aktif (PID: {old_pid})")
                return
        except Exception:
            pass

    exe_name = "alarm_daemon.exe" if os.name == "nt" else "alarm_daemon"
    exec_dir = os.path.dirname(os.path.abspath(sys.executable))
    script_dir = os.path.dirname(os.path.abspath(__file__))

    possible_paths = [
        os.path.join(script_dir, "assets", exe_name),
        os.path.abspath(os.path.join("assets", exe_name)),
        os.path.join(exec_dir, "data", "flutter_assets", exe_name),
        os.path.join(exec_dir, "assets", exe_name),
        os.path.join(exec_dir, exe_name),
        os.path.abspath(os.path.join(exec_dir, "..", "Frameworks", "App.framework", "Resources", "flutter_assets", exe_name)),
        os.path.abspath(os.path.join(exec_dir, "..", "Resources", "flutter_assets", exe_name)),
    ]

    daemon_path = next((p for p in possible_paths if os.path.exists(p)), None)
    if daemon_path:
        if os.name != "nt":
            try:
                os.chmod(daemon_path, 0o755)
            except Exception:
                pass

        try:
            kwargs = {"cwd": app_data_dir}
            if os.name == "nt":
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                kwargs["startupinfo"] = startupinfo
                kwargs["creationflags"] = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
            else:
                # Memisahkan sesi proses agar alarm tetap hidup meski jendela aplikasi ditutup
                kwargs["start_new_session"] = True

            subprocess.Popen([daemon_path], **kwargs)
            print(f"Alarm daemon dijalankan dari: {daemon_path}")
        except Exception as e:
            print(f"Gagal memulai alarm daemon: {e}")

def main(page: ft.Page):
    # 1. Jalankan Backend & Alarm Daemon otomatis saat aplikasi dibuka
    start_backend()
    start_alarm_daemon()

    # 2. Setup Window
    page.title = "Todoin App"
    page.window.icon = "icon.png"
    page.window.width = 1000
    page.window.height = 700
    page.padding = 0

    # 3. Setup Fonts
    page.fonts = {
        "Outfit": "fonts/Outfit-Regular.ttf",
        "Outfit-Black": "fonts/Outfit-Black.ttf",
        "Outfit-Bold": "fonts/Outfit-Bold.ttf",
        "Outfit-ExtraBold": "fonts/Outfit-ExtraBold.ttf",
        "Outfit-ExtraLight": "fonts/Outfit-ExtraLight.ttf",
        "Outfit-Light": "fonts/Outfit-Light.ttf",
        "Outfit-Medium": "fonts/Outfit-Medium.ttf",
        "Outfit-SemiBold": "fonts/Outfit-SemiBold.ttf",
        "Outfit-Thin": "fonts/Outfit-Thin.ttf",
    }

    page.theme = APP_THEME
    page.dark_theme = APP_DARK_THEME
    page.theme_mode = ft.ThemeMode.LIGHT

    # 4. Setup State & Layout Utama
    content_area = ft.Container(expand=True, padding=20)
    current_page_index = 0
    sidebar = None

    def change_language(lang_code):
        L10n.set_lang(lang_code)
        page.pubsub.send_all("lang_changed")

    def change_theme(is_dark):
        page.theme_mode = ft.ThemeMode.DARK if is_dark else ft.ThemeMode.LIGHT
        page.pubsub.send_all("theme_changed")

    def on_menu_click(index):
        nonlocal current_page_index
        current_page_index = index

        if index == 0:
            content_area.content = DashboardView()
        elif index == 1:
            content_area.content = TaskView()
        elif index == 2:
            content_area.content = SettingsView(
                on_language_change=change_language, on_theme_change=change_theme
            )

        page.update()

    async def on_exit_click():
        # Hanya matikan backend, biarkan alarm_daemon tetap aktif di latar belakang
        stop_backend()
        await page.window.close()

    def on_window_event(e):
        if e.data == "close":
            stop_backend()

    page.window.on_event = on_window_event

    def build_layout():
        nonlocal sidebar

        is_dark = page.theme_mode == ft.ThemeMode.DARK
        ThemeManager.set_mode(is_dark)
        page.bgcolor = ThemeManager.get_color("bg_primary")

        sidebar = ModernSidebar(on_change_page=on_menu_click, on_exit_app=on_exit_click)

        if current_page_index == 0:
            content_area.content = DashboardView()
        elif current_page_index == 1:
            content_area.content = TaskView()
        elif current_page_index == 2:
            content_area.content = SettingsView(
                on_language_change=change_language, on_theme_change=change_theme
            )

        layout = ft.Row(controls=[sidebar, content_area], expand=True)

        page.controls.clear()
        page.add(layout)
        page.update()

    def handle_pubsub_message(msg):
        if msg in ["lang_changed", "theme_changed"]:
            build_layout()

    page.pubsub.subscribe(handle_pubsub_message)

    # Render UI pertama kali
    build_layout()

    def on_window_resize(e):
        if sidebar:
            sidebar.set_responsive(is_expanded=(page.window.width >= 850))
            page.update()

    page.on_resize = on_window_resize
    on_window_resize(None)

if __name__ == "__main__":
    ft.run(main, assets_dir="assets")
