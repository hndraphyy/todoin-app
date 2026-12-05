import flet as ft
from datetime import datetime
from src.utils.constants import COLOR_BORDER

class TaskItem(ft.Container):
    def __init__(self, task_data, on_edit, on_delete): 
        super().__init__()
        self.padding = 15
        self.border_radius = 10
        self.bgcolor = "white"
        self.border = ft.Border.all(1, COLOR_BORDER)
        self.margin = ft.Margin.only(bottom=10)
        
        priority_color = {
            "high": ft.Colors.RED_400,
            "medium": ft.Colors.ORANGE_400,
            "low": ft.Colors.GREEN_400
        }.get(task_data.get("priority", "low").lower(), ft.Colors.GREY_400)

        raw_deadline = task_data.get("deadline_at", "")
        formatted_deadline = "No Deadline"
        bulan_indo = {
            "Jan": "Jan", "Feb": "Feb", "Mar": "Mar", "Apr": "Apr", 
            "May": "Mei", "Jun": "Jun", "Jul": "Jul", "Aug": "Agu", 
            "Sep": "Sep", "Oct": "Okt", "Nov": "Nov", "Dec": "Des"
        }

        if raw_deadline and not raw_deadline.startswith("0001"):
            try:
                if raw_deadline.endswith("Z"): 
                    raw_deadline = raw_deadline[:-1] + "+00:00"
                dt = datetime.fromisoformat(raw_deadline).astimezone()
                day = dt.strftime("%d")
                month_en = dt.strftime("%b")
                year = dt.strftime("%Y")
                time = dt.strftime("%H:%M")
                month_id = bulan_indo.get(month_en, month_en)
                formatted_deadline = f"{day} {month_id} {year}, {time}"
            except Exception:
                pass

        self.content = ft.Row(
            controls=[
                ft.Checkbox(label="", value=(task_data.get("status") == "completed")),
                ft.Column([
                    ft.Text(task_data.get("title", ""), font_family="Outfit-SemiBold", size=16),
                    ft.Text(task_data.get("description", ""), font_family="Outfit", size=12, color="gray"),
                    ft.Text(f"Deadline: {formatted_deadline}", font_family="Outfit", size=12, color="blue"),
                ], expand=True, spacing=2),
                ft.Container(
                    content=ft.Text(task_data.get("priority", "").upper(), color="white", size=10, font_family="Outfit-Bold"),
                    bgcolor=priority_color, 
                    padding=ft.Padding.symmetric(horizontal=10, vertical=5), 
                    border_radius=20
                ),
                ft.IconButton(
                    icon=ft.Icons.EDIT_OUTLINED, 
                    icon_color="blue", 
                    on_click=lambda e: on_edit(task_data)
                ),
                ft.IconButton(
                    icon=ft.Icons.DELETE_OUTLINE, 
                    icon_color="red", 
                    on_click=lambda e: on_delete(task_data)
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )