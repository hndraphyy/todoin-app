import flet as ft
from src.utils.theme import APP_THEME
from src.utils.constants import COLOR_BG_PRIMARY
from src.components.sidebar import ModernSidebar
from src.views.dashboard_view import DashboardView
from src.views.task_view import TaskView


def main(page: ft.Page):
    page.title = "Todoin App"
    page.window.width = 1100
    page.window.height = 700
    #page.window.width = 1600
    #page.window.height = 900
    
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

    def on_menu_click(index):
        if index == 0:
            content_area.content = DashboardView()
        elif index == 1:
            content_area.content = TaskView()
        page.update()

    async def on_exit_click():
        await page.window.close()

    sidebar = ModernSidebar(on_change_page=on_menu_click, on_exit_app=on_exit_click)
    
    # Set halaman awal
    content_area.content = DashboardView()

    layout = ft.Row(controls=[sidebar, content_area], expand=True)
    page.add(layout)

    def on_window_resize(e):
        if page.window.width < 1002:
            sidebar.set_responsive(is_expanded=False)
        else:
            sidebar.set_responsive(is_expanded=True)
        page.update()

    page.on_resize = on_window_resize
    on_window_resize(None)

ft.run(main)