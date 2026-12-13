import flet as ft
from src.utils.theme import ThemeManager
from src.utils.localization import L10n


class StatCard(ft.Container):
    def __init__(self, title, value, icon, color, col=None):
        super().__init__(col=col)
        self.bgcolor = ThemeManager.get_color("card_bg")
        self.border_radius = 12
        self.clip_behavior = ft.ClipBehavior.HARD_EDGE
        self.shadow = ft.BoxShadow(
            blur_radius=10,
            color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )

        text_main = ThemeManager.get_color("text_main")
        text_gray = ThemeManager.get_color("text_gray")
        accent = color or ThemeManager.get_color("primary")

        self.content = ft.Stack(
            controls=[
                ft.Container(
                    right=-30,
                    bottom=-30,
                    rotate=ft.Rotate(angle=-0.35),
                    content=ft.Icon(
                        icon,
                        size=110,
                        color=ft.Colors.with_opacity(0.10, accent),
                    ),
                ),
                ft.Container(
                    padding=20,
                    content=ft.Row(
                        spacing=15,
                        controls=[
                            ft.Container(
                                content=ft.Icon(icon, color=accent, size=30),
                                bgcolor=ft.Colors.with_opacity(0.12, accent),
                                padding=15,
                                border_radius=10,
                            ),
                            ft.Column(
                                controls=[
                                    ft.Text(
                                        title,
                                        size=14,
                                        color=text_gray,
                                        font_family="Outfit",
                                    ),
                                    ft.Text(
                                        str(value),
                                        size=24,
                                        font_family="Outfit-Bold",
                                        color=text_main,
                                    ),
                                ],
                                spacing=2,
                            ),
                        ],
                    ),
                ),
            ]
        )


class StatCardsRow(ft.ResponsiveRow):
    def __init__(self, streak, rate, total, overdue):
        super().__init__()
        self.spacing = 20
        self.run_spacing = 20
        col_setting = {"sm": 6, "md": 6, "lg": 6, "xl": 3}
        accent = ThemeManager.get_color("primary")

        self.controls = [
            StatCard(
                L10n.get("dashboard", "streak"),
                f"{streak} {L10n.get('dashboard', 'days')}",
                ft.Icons.LOCAL_FIRE_DEPARTMENT,
                accent,
                col=col_setting,
            ),
            StatCard(
                L10n.get("dashboard", "completion"),
                f"{rate}%",
                ft.Icons.CHECK_CIRCLE,
                accent,
                col=col_setting,
            ),
            StatCard(
                L10n.get("dashboard", "total"),
                total,
                ft.Icons.LIST_ALT,
                accent,
                col=col_setting,
            ),
            StatCard(
                L10n.get("dashboard", "overdue_tasks"),
                overdue,
                ft.Icons.WARNING_ROUNDED,
                accent,
                col=col_setting,
            ),
        ]