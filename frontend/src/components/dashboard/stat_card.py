import flet as ft
from src.utils.constants import COLOR_WHITE


class StatCard(ft.Container):
    def __init__(self, title, value, icon, color):
        super().__init__()
        self.expand = True
        self.bgcolor = COLOR_WHITE
        self.border_radius = 12
        self.clip_behavior = ft.ClipBehavior.HARD_EDGE
        self.shadow = ft.BoxShadow(
            blur_radius=10,
            color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )

        self.content = ft.Stack(
            controls=[
                # 1. Layer Bawah: Watermark icon
                ft.Container(
                    right=-30,
                    bottom=-30,
                    rotate=ft.Rotate(angle=-0.35),
                    content=ft.Icon(
                        icon,
                        size=110,
                        color=ft.Colors.with_opacity(0.10, "#2D8C64"),
                    ),
                ),
                # 2. Layer Atas: Konten utama card
                ft.Container(
                    padding=20,
                    content=ft.Row(
                        spacing=15,
                        controls=[
                            ft.Container(
                                content=ft.Icon(icon, color=color, size=30),
                                bgcolor=ft.Colors.with_opacity(0.1, color),
                                padding=15,
                                border_radius=10,
                            ),
                            ft.Column(
                                controls=[
                                    ft.Text(
                                        title,
                                        size=14,
                                        color=ft.Colors.GREY_600,
                                        font_family="Outfit",
                                    ),
                                    ft.Text(
                                        str(value),
                                        size=24,
                                        font_family="Outfit-Bold",
                                    ),
                                ],
                                spacing=2,
                            ),
                        ],
                    ),
                ),
            ]
        )
