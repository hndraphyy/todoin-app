import flet as ft
from src.components.sidebar import Sidebar
from src.views.home_view import HomeView
from src.views.task_view import TaskView

def main(page: ft.Page):
    page.title = "Todoin App - Desktop"
    page.window.width = 1000
    page.window.height = 700
    page.padding = 0

    content_area = ft.Container(expand=True)

    def on_sidebar_change(e):
        index = e.control.selected_index
        if index == 0:
            content_area.content = HomeView()
        elif index == 1:
            content_area.content = TaskView()
        page.update()

    sidebar = Sidebar(on_change_page=on_sidebar_change)

    content_area.content = HomeView()

    layout = ft.Row(
        controls=[
            sidebar,
            ft.VerticalDivider(width=1),
            content_area
        ],
        expand=True,
    )

    page.add(layout)

ft.run(main)