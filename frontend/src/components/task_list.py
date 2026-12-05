import flet as ft
from src.components.task_item import TaskItem
from src.services.mock_data import MOCK_TASKS

class TaskListArea(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = True
        
        # List Task
        self.task_list = ft.ListView(expand=True, spacing=10, padding=ft.Padding.only(top=10))
        self.load_data()

        # Tabs UI
        self.tabs = ft.Tabs(
            selected_index=0,
            animation_duration=300,
            length=4,
            expand=True,
            content=ft.Column(
                expand=True,
                controls=[
                    ft.TabBar(
                        tabs=[
                            ft.Tab(label="Active"),
                            ft.Tab(label="Completed"),
                            ft.Tab(label="Pending"),
                            ft.Tab(label="Overdue"),
                        ]
                    ),
                    ft.TabBarView(expand=True, controls=[self.task_list])
                ]
            )
        )
        self.content = self.tabs

    def load_data(self):
        """Fungsi terpisah untuk memuat data (nanti diganti API)"""
        self.task_list.controls.clear()
        for task in MOCK_TASKS:
            if task["status"] == "active":
                self.task_list.controls.append(TaskItem(task))