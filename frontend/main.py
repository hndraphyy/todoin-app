import flet as ft
import os 
import subprocess
import sys
import time
from src.utils.theme import APP_THEME, APP_DARK_THEME, ThemeManager
from src.utils.localization import L10n 
from src.components.sidebar import ModernSidebar
from src.views.dashboard_view import DashboardView
from src.views.task_view import TaskView
from src.views.settings_view import SettingsView 

# --- FUNGSI MENYALAKAN BACKEND GOLANG ---
def start_backend():
    # Dapatkan path folder tempat aplikasi berjalan (saat dev maupun saat build)
    if getattr(sys, 'frozen', False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    
    # Cek OS, karena Windows pakai .exe
    exe_name = "todon-backend.exe" if os.name == "nt" else "todon-backend"
    
    # Cari lokasi backend (bisa di dalam folder assets atau sejajar)
    possible_paths = [
        os.path.join(base_path, "assets", exe_name),
        os.path.join(base_path, exe_name),
        os.path.abspath(os.path.join("assets", exe_name)) # Fallback untuk dev
    ]
    
    backend_path = None
    for p in possible_paths:
        if os.path.exists(p):
            backend_path = p
            break
            
    if backend_path:
        print(f"Menjalankan Backend dari: {backend_path}")
        try:
            # Sembunyikan jendela terminal di Windows saat backend jalan
            startupinfo = None
            if os.name == 'nt':
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                
            # Jalankan backend di latar belakang
            subprocess.Popen(
                [backend_path], 
                startupinfo=startupinfo, 
                cwd=os.path.dirname(backend_path) # Jalankan di folder tempat backend berada
            )
            time.sleep(1.5) # Beri waktu 1.5 detik agar database SQLite siap
        except Exception as e:
            print(f"Gagal menjalankan backend: {e}")
    else:
        print(f"Backend tidak ditemukan. Pastikan file '{exe_name}' ada di folder assets.")

def main(page: ft.Page):
    # 1. Jalankan backend otomatis
    start_backend()

    # 2. Setup Window
    page.title = "Todoin App"
    page.window.icon = "icon.png" # Cukup nama filenya karena assets_dir sudah diset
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
            content_area.content = SettingsView(on_language_change=change_language, on_theme_change=change_theme)
        
        page.update()

    async def on_exit_click():
        await page.window.close()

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
            content_area.content = SettingsView(on_language_change=change_language, on_theme_change=change_theme)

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

# Jalankan aplikasi
if __name__ == "__main__":
    ft.run(main, assets_dir="assets")