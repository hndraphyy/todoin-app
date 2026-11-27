import flet as ft

class TaskView(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = True
        self.padding = 20
        self.content = ft.Column([
            ft.Text("Halaman Daftar Task", size=30, weight=ft.FontWeight.BOLD),
            ft.Text("Nanti di sini ada Tab (Active, Completed, dll) dan Filter.", color="gray")
        ])