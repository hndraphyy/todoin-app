import datetime
import flet as ft
from src.utils.constants import COLOR_WHITE, COLOR_PRIMARY


class TodayTasks(ft.Container):
    def __init__(self, tasks_data):
        super().__init__()
        self.expand = 1
        self.height = 350
        self.bgcolor = COLOR_WHITE
        self.border_radius = 12
        self.clip_behavior = ft.ClipBehavior.HARD_EDGE
        self.shadow = ft.BoxShadow(
            blur_radius=10,
            color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )

        now = datetime.datetime.now()
        current_date_str = now.strftime("%A, %d %b %Y")

        self.task_list = ft.ListView(spacing=10, expand=True)

        if not tasks_data:
            self.task_list.controls.append(
                ft.Text(
                    "No tasks due today. Enjoy your day!",
                    font_family="Outfit",
                    color="gray",
                    size=14,
                )
            )
        else:
            for task in tasks_data:
                self.task_list.controls.append(
                    ft.Row(
                        [
                            ft.Icon(
                                ft.Icons.RADIO_BUTTON_UNCHECKED,
                                size=16,
                                color=ft.Colors.ORANGE_400,
                            ),
                            ft.Text(
                                task.get("title", ""),
                                font_family="Outfit-SemiBold",
                                size=14,
                                expand=True,
                            ),
                        ]
                    )
                )

        self.content = ft.Stack(
            controls=[
                # Watermark ikon target 
                ft.Container(
                    right=-100,
                    bottom=-120,
                    rotate=ft.Rotate(angle=-0.95),
                    content=ft.Icon(
                        ft.Icons.TRACK_CHANGES,
                        size=350,
                        color=ft.Colors.with_opacity(0.10, "#2D8C64"),
                    ),
                ),
                # Konten utama card
                ft.Container(
                    padding=20,
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            ft.Row(
                                spacing=6,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(
                                        ft.Icons.CALENDAR_MONTH_ROUNDED,
                                        size=16,
                                        color=COLOR_PRIMARY,
                                    ),
                                    ft.Text(
                                        current_date_str,
                                        font_family="Outfit-SemiBold",
                                        size=13,
                                        color=ft.Colors.GREY_600,
                                    ),
                                ],
                            ),
                            ft.Row(
                                spacing=8,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    # ft.Icon(
                                    #     ft.Icons.TRACK_CHANGES,
                                    #     size=20,
                                    #     color=COLOR_PRIMARY,
                                    # ),
                                    ft.Text(
                                        "Today's Focus",
                                        font_family="Outfit-Bold",
                                        size=18,
                                    ),
                                ],
                            ),
                            ft.Divider(color="transparent", height=6),
                            self.task_list,
                        ],
                    ),
                ),
            ]
        )

