import flet as ft
from src.utils.constants import COLOR_RED
from src.utils.theme import ThemeManager
from src.services.api_client import delete_task
from src.utils.localization import L10n


class DeleteConfirmModal(ft.AlertDialog):
    def __init__(self, task_data, on_success_delete):
        super().__init__()
        self.task_data = task_data
        self.on_success_delete = on_success_delete

        self.modal = True
        card_bg = ThemeManager.get_color("card_bg")
        text_main = ThemeManager.get_color("text_main")
        accent = ThemeManager.get_color("primary")

        self.bgcolor = card_bg

        delete_btn = ft.Button(
            content=ft.Text(
                L10n.get("delete", "btn_delete"), font_family="Outfit-SemiBold"
            ),
            bgcolor=COLOR_RED,
            color=ft.Colors.WHITE,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
            height=45,
            expand=True,
            on_click=self.confirm_delete,
        )

        cancel_btn = ft.Button(
            content=ft.Text(
                L10n.get("delete", "btn_cancel"), font_family="Outfit-SemiBold"
            ),
            bgcolor=card_bg,
            color=accent,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=8),
                side=ft.BorderSide(1, accent),
            ),
            height=45,
            expand=True,
            on_click=self.close_modal,
        )

        ask_text = L10n.get("delete", "ask")

        self.content = ft.Container(
            width=450,
            content=ft.Column(
                controls=[
                    ft.Container(height=10),
                    ft.Container(
                        content=ft.Icon(
                            ft.Icons.CLOSE, size=60, color=ft.Colors.WHITE
                        ),
                        width=100,
                        height=100,
                        bgcolor=COLOR_RED,
                        border_radius=50,
                        alignment=ft.Alignment.CENTER,
                    ),
                    ft.Text(
                        f"{ask_text}\n'{task_data['title']}'?",
                        font_family="Outfit",
                        size=18,
                        text_align=ft.TextAlign.CENTER,
                        color=text_main,
                    ),
                    ft.Container(height=10),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                tight=True,
                spacing=20,
            ),
        )
        self.actions = [
            ft.Row(controls=[delete_btn, cancel_btn], spacing=20, width=450)
        ]

    def confirm_delete(self, e):
        if delete_task(self.task_data["id"]):
            self.on_success_delete()
        self.open = False
        e.control.page.update()

    def close_modal(self, e):
        self.open = False
        e.control.page.update()