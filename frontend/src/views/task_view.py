import flet as ft
from src.utils.constants import HEIGHT_INPUT, COLOR_PRIMARY
from src.components.task_filter import TaskFilterBar
from src.components.task_list import TaskListArea
from src.components.task_modal import TaskModal

from src.services.api_client import create_task

class TaskView(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = True
        self.padding = 20
        
        self.header = ft.Row([
            ft.Text("Tasks List", size=30, font_family="Outfit-Bold", ),
            ft.Button(
                "Tambah Task", icon=ft.Icons.ADD, bgcolor=COLOR_PRIMARY, color="white",
                height=HEIGHT_INPUT, on_click=self.open_add_modal
            )
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        self.header.margin = ft.Margin.only(bottom=30)

        self.filter_bar = TaskFilterBar()
        self.list_area = TaskListArea()

        self.content = ft.Column(
            controls=[
                self.header,
                ft.Divider(height=2, color="transparent"),
                self.filter_bar,
                ft.Divider(height=2, color="transparent"),
                self.list_area, 
            ],
            expand=True
        )

    def open_add_modal(self, e):
        modal = TaskModal(on_save=self.handle_save_task)
        e.control.page.dialog = modal
        modal.open = True
        e.control.page.update()

    def handle_save_task(self, data):
        print("Data tertangkap:", data)

        success = create_task(data)

        if success:
            print("berhasil")
            self.list_area.load_data()
        else:
            print("gagal")