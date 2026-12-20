import flet as ft
from src.utils.theme import ThemeManager
from src.utils.helpers import format_iso_to_local_date
from src.utils.localization import L10n


class TaskDetailModal(ft.AlertDialog):
    def __init__(self, task_data):
        super().__init__()
        self.modal = True
        self.bgcolor = ThemeManager.get_color("card_bg")

        text_main = ThemeManager.get_color("text_main")
        text_gray = ThemeManager.get_color("text_gray")
        accent = ThemeManager.get_color("primary")

        self.title = ft.Text(
            L10n.get("detail", "title"), font_family="Outfit-Bold", color=text_main
        )

        deadline_str, _, _ = format_iso_to_local_date(
            task_data.get("deadline_at", "")
        )

        self.content = ft.Container(
            width=400,
            content=ft.Column(
                [
                    ft.Text(
                        L10n.get("detail", "lbl_title"), size=12, color=text_gray
                    ),
                    ft.Text(
                        task_data.get("title", ""),
                        font_family="Outfit-SemiBold",
                        size=16,
                        color=text_main,
                    ),
                    ft.Divider(height=10, color="transparent"),
                    ft.Text(
                        L10n.get("detail", "lbl_desc"), size=12, color=text_gray
                    ),
                    ft.Text(
                        task_data.get("description", "-") or "-",
                        font_family="Outfit",
                        size=14,
                        color=text_main,
                    ),
                    ft.Divider(height=10, color="transparent"),
                    ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text(
                                        L10n.get("detail", "lbl_prio"),
                                        size=12,
                                        color=text_gray,
                                    ),
                                    ft.Text(
                                        task_data.get("priority", "").upper(),
                                        font_family="Outfit-Bold",
                                        color=accent,
                                    ),
                                ]
                            ),
                            ft.Column(
                                [
                                    ft.Text(
                                        L10n.get("detail", "lbl_status"),
                                        size=12,
                                        color=text_gray,
                                    ),
                                    ft.Text(
                                        task_data.get("status", "").capitalize(),
                                        font_family="Outfit-Bold",
                                        color=text_main,
                                    ),
                                ]
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Divider(height=10, color="transparent"),
                    ft.Text(
                        L10n.get("detail", "lbl_deadline"),
                        size=12,
                        color=text_gray,
                    ),
                    ft.Text(
                        deadline_str,
                        font_family="Outfit",
                        color=accent,
                    ),
                ],
                tight=True,
            ),
        )
        self.actions = [
            ft.TextButton(
                content=ft.Text(
                    L10n.get("detail", "btn_close"),
                    font_family="Outfit-SemiBold",
                    color=accent,
                ),
                on_click=self.close_modal,
            )
        ]

    def close_modal(self, e):
        page = e.control.page or self.page
        if page and hasattr(page, "pop_dialog"):
            page.pop_dialog()
        else:
            self.open = False
            if page:
                page.update()