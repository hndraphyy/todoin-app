import atexit
import os
import subprocess
import sys
import time
import flet as ft
from src.components.sidebar import ModernSidebar
from src.utils.user_prefs import DEFAULT_ACCENT_COLOR, load_prefs, save_prefs
from src.utils.localization import L10n
from src.utils.theme import APP_DARK_THEME, APP_THEME, ThemeManager, build_app_theme
from src.views.dashboard_view import DashboardView
from src.views.settings_view import SettingsView
from src.views.task_view import TaskView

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


def find_bundled_binary(exe_name: str):
    exec_dir = os.path.dirname(os.path.abspath(sys.executable))
    script_dir = os.path.dirname(os.path.abspath(__file__))
    possible_paths = [
        os.path.join(script_dir, "assets", exe_name),
        os.path.join(exec_dir, "app", "assets", exe_name),
        os.path.join(exec_dir, "data", "flutter_assets", exe_name),
        os.path.join(exec_dir, "assets", exe_name),
        os.path.join(exec_dir, exe_name),
        # Khusus bundle macOS (.app/Contents/MacOS -> Frameworks/App.framework/Resources/flutter_assets)
        os.path.join(
            exec_dir,
            "..",
            "Frameworks",
            "App.framework",
            "Resources",
            "flutter_assets",
            exe_name,
        ),
    ]
    found = next((p for p in possible_paths if os.path.exists(p)), None)
    if found and os.name != "nt":
        try:
            os.chmod(found, 0o755)
        except Exception:
            pass
    return found


def start_backend():
    global backend_process
    if backend_process and backend_process.poll() is None:
        return

    app_data_dir = os.path.join(os.path.expanduser("~"), ".todoin-app")
    os.makedirs(app_data_dir, exist_ok=True)
    log_file_path = os.path.join(app_data_dir, "backend.log")

    exe_name = "todon-backend.exe" if os.name == "nt" else "todon-backend"
    backend_path = find_bundled_binary(exe_name)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    backend_dir = os.path.join(script_dir, "..", "backend")

    with open(log_file_path, "a", encoding="utf-8") as log_file:
        try:
            startupinfo = None
            creationflags = 0
            if os.name == "nt":
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                creationflags = subprocess.CREATE_NO_WINDOW

            if backend_path:
                cmd = [backend_path]
                cwd = app_data_dir
            elif os.path.exists(os.path.join(backend_dir, "main.go")):
                cmd = ["go", "run", "main.go"]
                cwd = backend_dir
            else:
                return

            backend_process = subprocess.Popen(
                cmd,
                startupinfo=startupinfo,
                creationflags=creationflags,
                cwd=cwd,
                stdout=log_file,
                stderr=log_file,
            )
            time.sleep(1.5)
        except Exception:
            pass


def start_alarm_daemon():
    app_data_dir = os.path.join(os.path.expanduser("~"), ".todoin-app")
    os.makedirs(app_data_dir, exist_ok=True)

    exe_name = "todoin-alarm.exe" if os.name == "nt" else "todoin-alarm"
    daemon_path = find_bundled_binary(exe_name)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    backend_dir = os.path.join(script_dir, "..", "backend")

    if daemon_path or os.path.exists(os.path.join(backend_dir, "alarm.go")):
        try:
            kwargs = {"cwd": app_data_dir, "env": os.environ.copy()}
            if os.name == "nt":
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                kwargs["startupinfo"] = startupinfo
                kwargs["creationflags"] = (
                    subprocess.DETACHED_PROCESS
                    | subprocess.CREATE_NEW_PROCESS_GROUP
                    | subprocess.CREATE_NO_WINDOW
                )
            else:
                kwargs["start_new_session"] = True

            if daemon_path:
                subprocess.Popen([daemon_path], **kwargs)
            else:
                kwargs["cwd"] = backend_dir
                subprocess.Popen(["go", "run", "alarm.go"], **kwargs)
        except Exception:
            pass


def main(page: ft.Page):
    start_backend()
    start_alarm_daemon()
    prefs = load_prefs()
    L10n.set_lang(prefs["lang"])
    ThemeManager.set_accent_color(prefs["accent_color"])

    page.title = "Todoin App"
    page.window.icon = "icon.png"
    page.window.width = 1000
    page.window.height = 700
    page.padding = 0

    page.fonts = {
        "Outfit": "fonts/Outfit-Regular.ttf",
        "Outfit-Bold": "fonts/Outfit-Bold.ttf",
        "Outfit-SemiBold": "fonts/Outfit-SemiBold.ttf",
    }

    page.theme = APP_THEME
    page.dark_theme = APP_DARK_THEME
    page.theme_mode = ft.ThemeMode.DARK if prefs["dark_mode"] else ft.ThemeMode.LIGHT

    content_area = ft.Container(expand=True, padding=20)
    current_page_index = 0
    sidebar = None

    def change_language(lang_code):
        L10n.set_lang(lang_code)
        save_prefs(lang=lang_code)
        page.pubsub.send_all("lang_changed")

    def change_theme(is_dark):
        page.theme_mode = ft.ThemeMode.DARK if is_dark else ft.ThemeMode.LIGHT
        save_prefs(dark_mode=is_dark)
        page.pubsub.send_all("theme_changed")

    def change_accent_color(hex_color):
        ThemeManager.set_accent_color(hex_color)
        save_prefs(accent_color=hex_color)
        page.pubsub.send_all("theme_changed")

    def reset_accent_color():
        change_accent_color(DEFAULT_ACCENT_COLOR)

    def create_page_content(index):
        if index == 0:
            return DashboardView()
        if index == 1:
            return TaskView()
        if index == 2:
            return SettingsView(
                on_language_change=change_language,
                on_theme_change=change_theme,
                on_accent_change=change_accent_color,
                on_reset_accent=reset_accent_color,
            )
        return DashboardView()

    def on_menu_click(index):
        nonlocal current_page_index
        current_page_index = index
        content_area.content = create_page_content(current_page_index)
        page.update()

    async def on_exit_click():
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
        page.theme = build_app_theme(False)
        page.dark_theme = build_app_theme(True)
        page.bgcolor = ThemeManager.get_color("bg_primary")
        sidebar = ModernSidebar(
            on_change_page=on_menu_click,
            on_exit_app=on_exit_click,
            active_index=current_page_index,
        )
        content_area.content = create_page_content(current_page_index)

        layout = ft.Row(controls=[sidebar, content_area], expand=True)
        page.controls.clear()
        page.add(layout)
        page.update()

    def handle_pubsub_message(msg):
        if msg in ["lang_changed", "theme_changed"]:
            build_layout()

    page.pubsub.subscribe(handle_pubsub_message)
    build_layout()

    def on_window_resize(e):
        if sidebar:
            sidebar.set_responsive(is_expanded=(page.window.width >= 850))
            page.update()

    page.on_resize = on_window_resize
    on_window_resize(None)


if __name__ == "__main__":
    ft.run(main, assets_dir="assets")