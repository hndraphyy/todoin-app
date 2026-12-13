import flet as ft
from src.components.task_item import TaskItem
from src.utils.theme import ThemeManager
from src.services.api_client import get_tasks
from src.utils.localization import L10n


class TaskListArea(ft.Container):
    def __init__(self, on_edit, on_delete, on_detail, on_status_change):
        super().__init__()
        self.expand = True
        self.on_edit = on_edit
        self.on_delete = on_delete
        self.on_detail = on_detail
        self.on_status_change = on_status_change

        accent = ThemeManager.get_color("primary")

        self.list_views = [
            ft.ListView(expand=True, spacing=10, padding=ft.Padding.only(top=10))
            for _ in range(4)
        ]

        self.tab_colors = [
            ft.Colors.BLUE,
            accent,
            ft.Colors.AMBER_700,
            ft.Colors.RED,
        ]
        self.tab_bar = ft.TabBar(
            indicator_color=self.tab_colors[0],
            tabs=[
                ft.Tab(
                    label=ft.Text(
                        L10n.get("task_list", "active"),
                        color=ft.Colors.BLUE_400,
                        weight=ft.FontWeight.BOLD,
                    )
                ),
                ft.Tab(
                    label=ft.Text(
                        L10n.get("task_list", "completed"),
                        color=accent,
                        weight=ft.FontWeight.BOLD,
                    )
                ),
                ft.Tab(
                    label=ft.Text(
                        L10n.get("task_list", "pending"),
                        color=ft.Colors.AMBER_400,
                        weight=ft.FontWeight.BOLD,
                    )
                ),
                ft.Tab(
                    label=ft.Text(
                        L10n.get("task_list", "overdue"),
                        color=ft.Colors.RED_400,
                        weight=ft.FontWeight.BOLD,
                    )
                ),
            ],
        )

        self.tabs = ft.Tabs(
            selected_index=0,
            animation_duration=300,
            length=4,
            expand=True,
            on_change=self.on_tab_change,
            content=ft.Column(
                expand=True,
                controls=[
                    self.tab_bar,
                    ft.TabBarView(expand=True, controls=self.list_views),
                ],
            ),
        )
        self.content = self.tabs
        self.load_data(update_ui=False)

    def on_tab_change(self, e):
        self.tab_bar.indicator_color = self.tab_colors[e.control.selected_index]
        self.tab_bar.update()

    def load_data(self, update_ui=True, search=None, priority=None, date=None):
        tasks = get_tasks(search=search, priority=priority, date=date)
        for lv in self.list_views:
            lv.controls.clear()

        for task in tasks:
            status = task.get("status", "active").lower()

            item = TaskItem(
                task, self.on_edit, self.on_delete, self.on_detail, self.on_status_change
            )

            if status == "active":
                self.list_views[0].controls.append(item)
            elif status == "completed":
                self.list_views[1].controls.append(item)
            elif status == "pending":
                self.list_views[2].controls.append(item)
            elif status == "overdue":
                self.list_views[3].controls.append(item)
            else:
                self.list_views[0].controls.append(item)

        if update_ui:
            for lv in self.list_views:
                lv.update()