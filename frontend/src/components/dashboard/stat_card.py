import flet as ft
from src.utils.constants import COLOR_WHITE, COLOR_PRIMARY, COLOR_RED
from src.utils.localization import L10n

class StatCard(ft.Container):
    def __init__(self, title, value, icon, color, col=None):
        super().__init__(col=col) # Kirim col ke Container induk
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


# KOMPONEN BARU: Responsive Grid untuk Kartu
class StatCardsRow(ft.ResponsiveRow):
    def __init__(self, streak, rate, total, overdue):
        super().__init__()
        self.spacing = 20
        self.run_spacing = 20 
        
        col_setting = {"sm": 6, "md": 6, "lg": 6, "xl": 3}
        
        self.controls = [
            StatCard(
                L10n.get("dashboard", "streak"), 
                f"{streak} {L10n.get('dashboard', 'days')}", 
                ft.Icons.LOCAL_FIRE_DEPARTMENT, 
                COLOR_RED,
                col=col_setting 
            ),
            StatCard(
                L10n.get("dashboard", "completion"), 
                f"{rate}%", 
                ft.Icons.CHECK_CIRCLE, 
                ft.Colors.GREEN_500,
                col=col_setting
            ),
            StatCard(
                L10n.get("dashboard", "total"), 
                total, 
                ft.Icons.LIST_ALT, 
                COLOR_PRIMARY,
                col=col_setting
            ),
            StatCard(
                "Overdue Tasks",
                overdue, 
                ft.Icons.WARNING_ROUNDED, 
                ft.Colors.ORANGE_600,
                col=col_setting
            ),
        ]