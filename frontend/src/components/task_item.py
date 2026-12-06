import flet as ft
import datetime
from src.utils.constants import COLOR_WHITE
from src.utils.helpers import format_iso_to_local_date
from src.utils.localization import L10n

class TaskItem(ft.Container):
    def __init__(self, task_data, on_edit, on_delete, on_detail):
        super().__init__()
        self.task_data = task_data
        self.padding = 15
        self.border_radius = 10
        self.bgcolor = COLOR_WHITE 
        self.shadow = ft.BoxShadow(
            spread_radius=0, blur_radius=10,
            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )
        self.margin = ft.Margin.only(bottom=10)
        
        # --- 1. LOGIKA WARNA BADGE (SOFT COLOR) ---
        priority = task_data.get("priority", "low").lower()
        
        if priority == "high":
            text_color = ft.Colors.RED_700
            bg_color = ft.Colors.with_opacity(0.15, ft.Colors.RED)
        elif priority == "medium":
            text_color = ft.Colors.ORANGE_800
            bg_color = ft.Colors.with_opacity(0.15, ft.Colors.ORANGE)
        elif priority == "low":
            text_color = ft.Colors.GREEN_800
            bg_color = ft.Colors.with_opacity(0.15, ft.Colors.GREEN)
        else:
            text_color = ft.Colors.GREY_700
            bg_color = ft.Colors.with_opacity(0.15, ft.Colors.GREY)

        # --- 2. LOGIKA WARNA DEADLINE ---
        formatted_deadline, deadline_date_obj, _ = format_iso_to_local_date(task_data.get("deadline_at", ""))
        
        if deadline_date_obj:
            today = datetime.date.today()
            if deadline_date_obj <= today:
                deadline_color = ft.Colors.RED_600
            else:
                deadline_color = ft.Colors.GREEN_600
        else:
            deadline_color = ft.Colors.GREY_600

        self.content = ft.Row(
            controls=[
                # Label Prioritas
                ft.Container(
                    content=ft.Text(
                        task_data.get("priority", "").upper(), 
                        color=text_color, 
                        size=10, 
                        font_family="Outfit-Bold"
                    ),
                    bgcolor=bg_color, 
                    padding=ft.Padding.symmetric(horizontal=10, vertical=5), 
                    border_radius=20, 
                    margin=ft.Margin.symmetric(horizontal=20)
                ),
                
                # Judul & Deadline
                ft.Column([
                    ft.Text(
                        task_data.get("title", ""), 
                        font_family="Outfit-SemiBold", 
                        size=16
                    ),
                    # ft.Text(task_data.get("description", ""), font_family="Outfit", size=12, color="gray"),
                    ft.Row([
                        ft.Icon(
                            ft.Icons.ACCESS_TIME, 
                            color=deadline_color, 
                            size=18 
                        ),
                        ft.Text(
                            formatted_deadline, 
                            font_family="Outfit-SemiBold", 
                            size=16, 
                            color=deadline_color
                        ),
                    ], spacing=5),
                ], expand=True, spacing=2),
                
                # Aksi
                ft.Checkbox(label="", value=(task_data.get("status") == "completed")),
                ft.IconButton(
                    icon=ft.Icons.PAUSE_CIRCLE_OUTLINE, icon_color=ft.Colors.ORANGE_400, icon_size=24,
                    tooltip=L10n.get("task_item", "hold"), on_click=lambda e: print(f"Task {task_data['id']} di-hold")
                ),
                ft.PopupMenuButton(
                    icon=ft.Icons.MORE_VERT, icon_color=ft.Colors.GREY_700, bgcolor=ft.Colors.WHITE,
                    items=[
                        ft.PopupMenuItem(
                            content=ft.Row([ft.Icon(ft.Icons.INFO_OUTLINE, color=ft.Colors.BLACK_87), ft.Text(L10n.get("task_item", "detail"))]),
                            on_click=lambda e: on_detail(task_data)
                        ),
                        ft.PopupMenuItem(
                            content=ft.Row([ft.Icon(ft.Icons.EDIT_SQUARE, color=ft.Colors.BLACK_87), ft.Text(L10n.get("task_item", "edit"))]),
                            on_click=lambda e: on_edit(task_data)
                        ),
                        ft.PopupMenuItem(
                            content=ft.Row([ft.Icon(ft.Icons.DELETE_FOREVER_OUTLINED, color=ft.Colors.RED), ft.Text(L10n.get("task_item", "delete"), color=ft.Colors.RED)]),
                            on_click=lambda e: on_delete(task_data)
                        ),
                    ]
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )