import flet as ft
from src.utils.localization import L10n

class HomeView(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = True
        self.padding = 20
        self.content = ft.Column([
            ft.Text(L10n.get("home", "title"), size=30, font_family="Outfit-Bold"),
            ft.Text(L10n.get("home", "desc"), font_family="Outfit", color="gray")
        ])