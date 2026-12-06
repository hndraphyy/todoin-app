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
            success = update_task(task_id, data)
            # print("Update Berhasil" if success else "Update Gagal")
        else:
            # Jika tidak ada ID, berarti Add
            success = create_task(data)
            # print("Create Berhasil" if success else "Create Gagal")

        if success:
            self.list_area.load_data()

       # --- LOGIKA HAPUS ---
    def open_delete_modal(self, task_data):
        def confirm_delete(e):
            if delete_task(task_data["id"]):
                self.list_area.load_data()
            dialog.open = False
            self.page.update()

        def cancel_delete(e):
            dialog.open = False
            self.page.update()

        # 1. Tombol Kiri: Delete (Solid)
        delete_btn = ft.Button(
            content=ft.Text("Delete", font_family="Outfit-SemiBold"),
            bgcolor=COLOR_PRIMARY, 
            color=ft.Colors.WHITE,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
            height=45, expand=True, on_click=confirm_delete
        )

        # 2. Tombol Kanan: Cancel (Outlined)
        cancel_btn = ft.Button(
            content=ft.Text("Cancel", font_family="Outfit-SemiBold"),
            bgcolor=ft.Colors.WHITE, color=COLOR_PRIMARY,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=8), 
                side=ft.BorderSide(1, COLOR_PRIMARY)
            ),
            height=45, expand=True, on_click=cancel_delete
        )

        # 3. modal delete
        dialog = ft.AlertDialog(
            modal=True,
            bgcolor=ft.Colors.WHITE,
            content=ft.Container(
                width=450, # Lebar modal
                content=ft.Column(
                    controls=[
                        ft.Container(height=10), # Spasi atas
                        # Ikon X Besar di Tengah
                        ft.Container(
                            content=ft.Icon(ft.Icons.CLOSE, size=60, color=ft.Colors.WHITE),
                            width=100, height=100,
                            bgcolor=COLOR_PRIMARY,
                            border_radius=50,
                            alignment=ft.Alignment.CENTER,
                        ),
                        # Teks Konfirmasi
                        ft.Text(
                            f"Are you sure you want to delete\n'{task_data['title']}'?",
                            font_family="Outfit",
                            size=18,
                            text_align=ft.TextAlign.CENTER,
                            color="black"
                        ),
                        ft.Container(height=10),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    tight=True,
                    spacing=20
                )
            ),
            # Tombol di bagian bawah
            actions=[
                ft.Row(controls=[delete_btn, cancel_btn], spacing=20, width=450)
            ]
        )
        
        self.page.overlay.append(dialog)
        dialog.open = True
        self.page.update()