import flet as ft
from src.utils.theme import APP_THEME
from src.utils.constants import COLOR_BG_PRIMARY
from src.utils.localization import L10n 
from src.components.sidebar import ModernSidebar
from src.views.dashboard_view import DashboardView
from src.views.task_view import TaskView
from src.views.settings_view import SettingsView 

def main(page: ft.Page):
    page.title = "Todoin App"
    page.window.width = 1200
    page.window.height = 700
    page.window.min_width = 600
    page.window.min_height = 400
    page.padding = 0
    page.bgcolor = COLOR_BG_PRIMARY

    page.fonts = {
        "Outfit": "assets/fonts/Outfit-Regular.ttf",
        "Outfit-Black": "assets/fonts/Outfit-Black.ttf",
        "Outfit-Bold": "assets/fonts/Outfit-Bold.ttf",
        "Outfit-ExtraBold": "assets/fonts/Outfit-ExtraBold.ttf",
        "Outfit-ExtraLight": "assets/fonts/Outfit-ExtraLight.ttf",
        "Outfit-Light": "assets/fonts/Outfit-Light.ttf",
        "Outfit-Medium": "assets/fonts/Outfit-Medium.ttf",
        "Outfit-SemiBold": "assets/fonts/Outfit-SemiBold.ttf",
        "Outfit-Thin": "assets/fonts/Outfit-Thin.ttf",
    }
    page.theme = APP_THEME

    content_area = ft.Container(expand=True, padding=20)
    
    current_page_index = 0 
    sidebar = None 

    # FUNGSI GANTI BAHASA ---
    def change_language(lang_code):
        L10n.set_lang(lang_code) 
        page.pubsub.send_all("lang_changed")

    # FUNGSI ROUTING HALAMAN ---
    def on_menu_click(index):
        nonlocal current_page_index
        current_page_index = index
        
        if index == 0:
            content_area.content = DashboardView()
        elif index == 1:
            content_area.content = TaskView()
        elif index == 2:
            content_area.content = SettingsView(on_language_change=change_language)
        
        page.update()

    async def on_exit_click():
        await page.window.close()

    # FUNGSI RENDER ULANG SAAT BAHASA BERUBAH ---
    def build_layout():
        nonlocal sidebar 
        sidebar = ModernSidebar(on_change_page=on_menu_click, on_exit_app=on_exit_click)
        
        if current_page_index == 0:
            content_area.content = DashboardView()
        elif current_page_index == 1:
            content_area.content = TaskView()
        elif current_page_index == 2:
            content_area.content = SettingsView(on_language_change=change_language)

        layout = ft.Row(controls=[sidebar, content_area], expand=True)
        
        page.controls.clear()
        page.add(layout) 
        page.update()

    def handle_pubsub_message(msg):
        if msg == "lang_changed":
            build_layout()

    page.pubsub.subscribe(handle_pubsub_message)

    build_layout()

    def on_window_resize(e):
        if sidebar:
            if page.window.width < 850:
                sidebar.set_responsive(is_expanded=False)
            else:
                sidebar.set_responsive(is_expanded=True)
            page.update()

    page.on_resize = on_window_resize
    on_window_resize(None)

ft.run(main)