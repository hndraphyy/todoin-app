import os 
import flet as ft
from src.utils.theme import APP_THEME, APP_DARK_THEME, ThemeManager
from src.utils.localization import L10n 
from src.components.sidebar import ModernSidebar
from src.views.dashboard_view import DashboardView
from src.views.task_view import TaskView
from src.views.settings_view import SettingsView 

def main(page: ft.Page):
    page.title = "Todoin App"
    icon_path = os.path.abspath("assets/icon.png")
    page.window.icon = icon_path
    page.window.width = 1000
    page.window.height = 700
    page.padding = 0
    page.update()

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
    page.dark_theme = APP_DARK_THEME
    page.theme_mode = ft.ThemeMode.LIGHT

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
        
        # 1. Update State Global Tema sebelum render UI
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
    build_layout()

    def on_window_resize(e):
        if sidebar:
            sidebar.set_responsive(is_expanded=(page.window.width >= 850))
            page.update()

    page.on_resize = on_window_resize
    on_window_resize(None)

ft.run(main, assets_dir="assets")