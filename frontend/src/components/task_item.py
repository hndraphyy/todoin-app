import datetime
import flet as ft
from src.utils.theme import ThemeManager
from src.utils.helpers import format_iso_to_local_date
from src.utils.localization import L10n


class TaskItem(ft.Container):
    def __init__(self, task_data, on_edit, on_delete, on_detail, on_status_change):
        super().__init__()
        self.task_data = task_data
        self.padding = 15
        self.border_radius = 10

        self.bgcolor = ThemeManager.get_color("card_bg")
        self.border = ft.Border.all(1, ThemeManager.get_color("border"))

        self.shadow = ft.BoxShadow(
            spread_radius=0,
            blur_radius=10,
            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )
        self.margin = ft.Margin.only(bottom=10)

        priority = task_data.get("priority", "low").lower()
        status = task_data.get("status", "active").lower()
        is_dark = ThemeManager.is_dark()
        accent = ThemeManager.get_color("primary")

        if priority == "high":
            text_color = ft.Colors.RED_300 if is_dark else ft.Colors.RED_700
            bg_color = ft.Colors.with_opacity(0.15, ft.Colors.RED)
        elif priority == "medium":
            text_color = ft.Colors.ORANGE_300 if is_dark else ft.Colors.ORANGE_800
            bg_color = ft.Colors.with_opacity(0.15, ft.Colors.ORANGE)
        elif priority == "low":
            text_color = accent
            bg_color = ft.Colors.with_opacity(0.15, accent)
        else:
            text_color = ft.Colors.GREY_400 if is_dark else ft.Colors.GREY_700
            bg_color = ft.Colors.with_opacity(0.15, ft.Colors.GREY)

        formatted_deadline, deadline_date_obj, _ = format_iso_to_local_date(
            task_data.get("deadline_at", "")
        )

        if deadline_date_obj:
            today = datetime.date.today()
            deadline_color = (
                ft.Colors.RED_400 if deadline_date_obj <= today else accent
            )
        else:
            deadline_color = (
                ft.Colors.GREY_500 if is_dark else ft.Colors.GREY_600
            )

        if status in ["completed", "overdue"]:
            status_btn = ft.Container(width=0, height=0)
        elif status == "pending":
            status_btn = ft.IconButton(
                icon=ft.Icons.PLAY_CIRCLE_OUTLINE,
                icon_color=accent,
                icon_size=24,
                tooltip=L10n.get("task_item", "mark_active"),
                on_click=lambda e: on_status_change(task_data, "active"),
            )
        else:
            status_btn = ft.IconButton(
                icon=ft.Icons.PAUSE_CIRCLE_OUTLINE,
                icon_color=ft.Colors.ORANGE_400,
                icon_size=24,
                tooltip=L10n.get("task_item", "hold"),
                on_click=lambda e: on_status_change(task_data, "pending"),
            )

        self.content = ft.Row(
            controls=[
                ft.Container(
                    content=ft.Text(
                        task_data.get("priority", "").upper(),
                        color=text_color,
                        size=10,
                        font_family="Outfit-Bold",
                    ),
                    bgcolor=bg_color,
                    padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                    border_radius=20,
                    margin=ft.Margin.symmetric(horizontal=20),
                ),
                ft.Column(
                    [
                        ft.Text(
                            task_data.get("title", ""),
                            font_family="Outfit-SemiBold",
                            size=16,
                            color=ThemeManager.get_color("text_main"),
                        ),
                        ft.Row(
                            [
                                ft.Icon(
                                    ft.Icons.ACCESS_TIME,
                                    color=deadline_color,
                                    size=18,
                                ),
                                ft.Text(
                                    formatted_deadline,
                                    font_family="Outfit-SemiBold",
                                    size=16,
                                    color=deadline_color,
                                ),
                            ],
                            spacing=5,
                        ),
                    ],
                    expand=True,
                    spacing=2,
                ),
                ft.Checkbox(
                    label="",
                    value=(status == "completed"),
                    active_color=accent,
                    on_change=lambda e: on_status_change(
                        task_data, "completed" if e.control.value else "active"
                    ),
                ),
                status_btn,
                ft.PopupMenuButton(
                    icon=ft.Icons.MORE_VERT,
                    icon_color=ThemeManager.get_color("text_gray"),
                    bgcolor=ThemeManager.get_color("card_bg"),
                    items=[
                        ft.PopupMenuItem(
                            content=ft.Row(
                                [
                                    ft.Icon(
                                        ft.Icons.INFO_OUTLINE,
                                        color=ThemeManager.get_color("text_main"),
                                    ),
                                    ft.Text(
                                        L10n.get("task_item", "detail"),
                                        color=ThemeManager.get_color("text_main"),
                                    ),
                                ]
                            ),
                            on_click=lambda e: on_detail(task_data),
                        ),
                        ft.PopupMenuItem(
                            content=ft.Row(
                                [
                                    ft.Icon(
                                        ft.Icons.EDIT_SQUARE,
                                        color=ThemeManager.get_color("text_main"),
                                    ),
                                    ft.Text(
                                        L10n.get("task_item", "edit"),
                                        color=ThemeManager.get_color("text_main"),
                                    ),
                                ]
                            ),
                            on_click=lambda e: on_edit(task_data),
                        ),
                        ft.PopupMenuItem(
                            content=ft.Row(
                                [
                                    ft.Icon(
                                        ft.Icons.DELETE_FOREVER_OUTLINED,
                                        color=ft.Colors.RED,
                                    ),
                                    ft.Text(
                                        L10n.get("task_item", "delete"),
                                        color=ft.Colors.RED,
                                    ),
                                ]
                            ),
                            on_click=lambda e: on_delete(task_data),
                        ),
                    ],
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        )