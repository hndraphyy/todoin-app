import flet as ft

class HomeView(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = True
        self.padding = 20
        self.content = ft.Column([
            ft.Text("Halaman Dashboard", size=30, font_family="Outfit-Bold"),
            ft.Text("Nanti di sini ada Chart 1 Tahun, Streak, dll.", color="gray", font_family="Outfit")
        ], scroll=ft.ScrollMode.AUTO)