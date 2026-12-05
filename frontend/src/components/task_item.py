import flet as ft
from datetime import datetime

class TaskItem(ft.Container):
    def __init__(self, task_data):
        super().__init__()
        self.padding = 15
        self.border_radius = 10
        self.bgcolor = "white"
        self.border = ft.Border.all(1, "#E0E0E0")
        self.margin = ft.Margin.only(bottom=10)
        
        priority_color = {
            "high": ft.Colors.RED_400,
            "medium": ft.Colors.ORANGE_400,
            "low": ft.Colors.GREEN_400
        }.get(task_data.get("priority", "low").lower(), ft.Colors.GREY_400)

        raw_deadline = task_data.get("deadline_at", "")
        formatted_deadline = raw_deadline
        if raw_deadline:
            try:
                dt = datetime.fromisoformat(raw_deadline.replace("Z", "+00:00"))
                formatted_deadline = dt.strftime("%d %b %Y, %H:%M")
            except ValueError:
                pass 

        self.content = ft.Row(
            controls=[
                ft.Checkbox(label="", value=(task_data.get("status") == "completed")),
                
                # Judul & Deskripsi
                ft.Column([
                    ft.Text(task_data.get("title", ""), font_family="Outfit-SemiBold", size=16),
                    ft.Text(task_data.get("description", ""), font_family="Outfit", size=12, color="gray"),
                    ft.Text(f"Deadline: {formatted_deadline}", font_family="Outfit", size=12, color="blue"),
                ], expand=True, spacing=2),
                
                # Label Prioritas
                ft.Container(
                    content=ft.Text(task_data.get("priority", "").upper(), color="white", size=10, font_family="Outfit-Bold"),
                    bgcolor=priority_color,
                    padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                    border_radius=20
                ),
                
                # Tombol Aksi
                ft.IconButton(icon=ft.Icons.EDIT_OUTLINED, icon_color="blue"),
                ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_color="red"),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )