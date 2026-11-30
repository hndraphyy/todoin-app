import flet as ft

class TaskItem(ft.Container):
    def __init__(self, task_data):
        super().__init__()
        self.padding = 15
        self.border_radius = 10
        self.bgcolor = "white"
        self.border = ft.Border.all(1, "#E0E0E0")
        self.margin = ft.Margin.only(bottom=10)
        
        # Tentukan warna berdasarkan prioritas
        priority_color = {
            "high": ft.Colors.RED_400,
            "medium": ft.Colors.ORANGE_400,
            "low": ft.Colors.GREEN_400
        }.get(task_data["priority"].lower(), ft.Colors.GREY_400)

        self.content = ft.Row(
            controls=[
                ft.Checkbox(label="", value=(task_data["status"] == "completed")),
                ft.Column([
                    ft.Text(task_data["title"], font_family="Outfit-SemiBold", size=16),
                    ft.Text(f"Deadline: {task_data['deadline']}", font_family="Outfit", size=12, color="gray"),
                ], expand=True, spacing=2),
                ft.Container(
                    content=ft.Text(task_data["priority"].upper(), color="white", size=10, font_family="Outfit-Bold"),
                    bgcolor=priority_color,
                    padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                    border_radius=20
                ),
                ft.IconButton(icon=ft.Icons.EDIT_OUTLINED, icon_color="blue"),
                ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_color="red"),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )