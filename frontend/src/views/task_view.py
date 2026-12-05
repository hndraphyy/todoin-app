import flet as ft
from src.utils.constants import HEIGHT_INPUT, COLOR_PRIMARY, COLOR_RED
from src.components.task_filter import TaskFilterBar
from src.components.task_list import TaskListArea
from src.components.task_modal import TaskModal
from src.services.api_client import create_task, update_task, delete_task

class TaskView(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = True
        self.padding = 20
        
        self.header = ft.Row([
            ft.Text("Tasks List", size=30, font_family="Outfit-Bold"),
            ft.Button("Add Task", icon=ft.Icons.ADD, bgcolor=COLOR_PRIMARY, color="white", height=HEIGHT_INPUT, on_click=self.open_add_modal)
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        self.header.margin = ft.Margin.only(bottom=30)

        self.filter_bar = TaskFilterBar()
        # Kirim fungsi edit dan delete ke list area
        self.list_area = TaskListArea(on_edit=self.open_edit_modal, on_delete=self.open_delete_modal)

        self.content = ft.Column(
            controls=[self.header, self.filter_bar, ft.Divider(height=2, color="transparent"), self.list_area],
            expand=True
        )

    # --- LOGIKA TAMBAH & EDIT ---
    def open_add_modal(self, e):
        modal = TaskModal(on_save=self.handle_save_task)
        e.control.page.overlay.append(modal)
        modal.open = True
        e.control.page.update()

    def open_edit_modal(self, task_data):
        # Buka modal dengan membawa data task
        modal = TaskModal(on_save=self.handle_save_task, task_data=task_data)
        self.page.overlay.append(modal)
        modal.open = True
        self.page.update()

    def handle_save_task(self, task_id, data):
        if task_id:
            # Jika ada ID, berarti Edit
            success = update_task(task_id, data)
            print("Update Berhasil" if success else "Update Gagal")
        else:
            # Jika tidak ada ID, berarti Add
            success = create_task(data)
            print("Create Berhasil" if success else "Create Gagal")

        if success:
            self.list_area.load_data()

    # --- LOGIKA HAPUS ---
    def open_delete_modal(self, task_data):
        def confirm_delete(e):
            if delete_task(task_data["id"]):
                self.list_area.load_data()
            dialog.open = False
            self.page.update()

        # Membuat modal konfirmasi
        dialog = ft.AlertDialog(
            title=ft.Text("Delete Task", font_family="Outfit-Bold"),
            content=ft.Text(f"Are you sure you want to delete '{task_data['title']}'?", font_family="Outfit"),
            actions=[
                ft.TextButton("Cancel", on_click=lambda e: setattr(dialog, 'open', False) or self.page.update()),
                ft.Button("Delete", bgcolor=COLOR_RED, color="white", on_click=confirm_delete)
            ]
        )
        self.page.overlay.append(dialog)
        dialog.open = True
        self.page.update()