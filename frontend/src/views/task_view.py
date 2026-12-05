import flet as ft
from src.components.task_item import TaskItem
from src.services.mock_data import MOCK_TASKS

class TaskView(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = True
        self.padding = 20
        
        # 1. HEADER
        header = ft.Row([
            ft.Text("Tasks List", size=30, font_family="Outfit-Bold"),
            ft.Button(
                "Tambah Task", 
                icon=ft.Icons.ADD, 
                bgcolor="#2D8C64", 
                color="white",
            )
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        # 2. FILTER & SEARCH
        filters = ft.Row([
            ft.TextField(
                hint_text="Cari tugas...", 
                prefix_icon=ft.Icons.SEARCH,
                expand=True,
                border_radius=10,
            ),
            ft.Dropdown(
                options=[
                    ft.DropdownOption("Semua Prioritas"), 
                    ft.DropdownOption("High"),            
                    ft.DropdownOption("Medium"),          
                    ft.DropdownOption("Low"),             
                ],
                value="Semua Prioritas",
                width=250,
                border_radius=10,
            ),
            ft.DatePicker(
                
            )
        ])

        # 3. LIST TASK
        task_list = ft.ListView(expand=True, spacing=10, padding=ft.Padding.only(top=10))
        for task in MOCK_TASKS:
            if task["status"] == "active":
                task_list.controls.append(TaskItem(task)) 

        # Tabs
        tabs = ft.Tabs(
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
                    ft.TabBarView(
                        expand=True,
                        controls=[
                            task_list
                        ]
                    )
                ]
            )
        )

        # Susun layout utama
        self.content = ft.Column(
            controls=[
                header,
                ft.Divider(height=20, color="transparent"),
                filters,
                ft.Divider(height=20, color="transparent"),
                tabs, 
            ],
            expand=True
        )