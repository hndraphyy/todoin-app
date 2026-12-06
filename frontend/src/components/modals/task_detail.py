import flet as ft
from src.utils.constants import COLOR_PRIMARY
from src.utils.helpers import format_iso_to_local_date
from src.utils.localization import L10n

class TaskDetailModal(ft.AlertDialog):
    def __init__(self, task_data):
        super().__init__()
        self.modal = True
        self.bgcolor = ft.Colors.WHITE
        self.title = ft.Text(L10n.get("detail", "title"), font_family="Outfit-Bold")
        
        deadline_str, _, _ = format_iso_to_local_date(task_data.get("deadline_at", ""))
        
        self.content = ft.Container(
            width=400,
            content=ft.Column([
                ft.Text(L10n.get("detail", "lbl_title"), size=12, color="gray"),
                ft.Text(task_data.get("title", ""), font_family="Outfit-SemiBold", size=16),
                ft.Divider(height=10, color="transparent"),
                
                ft.Text(L10n.get("detail", "lbl_desc"), size=12, color="gray"),
                ft.Text(task_data.get("description", "-") or "-", font_family="Outfit", size=14),
                ft.Divider(height=10, color="transparent"),
                
                ft.Row([
                    ft.Column([
                        ft.Text(L10n.get("detail", "lbl_prio"), size=12, color="gray"),
                        ft.Text(task_data.get("priority", "").upper(), font_family="Outfit-Bold", color=COLOR_PRIMARY),
                    ]),
                    ft.Column([
                        ft.Text(L10n.get("detail", "lbl_status"), size=12, color="gray"),
                        ft.Text(task_data.get("status", "").capitalize(), font_family="Outfit-Bold"),
                    ]),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(height=10, color="transparent"),

                ft.Text(L10n.get("detail", "lbl_deadline"), size=12, color="gray"),
                ft.Text(deadline_str, font_family="Outfit", color="blue"),
            ], tight=True)
        )
        self.actions = [ft.TextButton(L10n.get("detail", "btn_close"), on_click=self.close_modal)]

    def close_modal(self, e):
        self.open = False
        e.control.page.update()