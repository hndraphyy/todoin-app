import flet as ft
from src.utils.theme import ThemeManager
from src.utils.localization import L10n


class PriorityBreakdownCard(ft.Container):
    def __init__(self, priority_data, col=None):
        super().__init__(col=col)
        self.bgcolor = ThemeManager.get_color("card_bg")
        self.padding = 20
        self.border_radius = 12
        self.height = 350
        self.shadow = ft.BoxShadow(
            blur_radius=10,
            color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )

        text_main = ThemeManager.get_color("text_main")
        accent = ThemeManager.get_color("primary")
        total = sum(priority_data.values()) or 1

        def make_bar(label, count, color):
            percent = count / total
            return ft.Column(
                [
                    ft.Row(
                        [
                            ft.Text(
                                label,
                                font_family="Outfit-SemiBold",
                                size=14,
                                color=text_main,
                            ),
                            ft.Text(
                                str(count),
                                font_family="Outfit-Bold",
                                size=14,
                                color=color,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.ProgressBar(
                        value=percent,
                        color=color,
                        bgcolor=ft.Colors.with_opacity(0.12, color),
                        height=8,
                        border_radius=4,
                    ),
                ],
                spacing=5,
            )

        self.content = ft.Column(
            spacing=15,
            controls=[
                ft.Text(
                    L10n.get("dashboard", "priority_title"),
                    font_family="Outfit-Bold",
                    size=18,
                    color=text_main,
                ),
                make_bar(
                    L10n.get("dashboard", "high_priority"),
                    priority_data.get("high", 0),
                    ft.Colors.RED_700,
                ),
                make_bar(
                    L10n.get("dashboard", "medium_priority"),
                    priority_data.get("medium", 0),
                    ft.Colors.ORANGE_700,
                ),
                make_bar(
                    L10n.get("dashboard", "low_priority"),
                    priority_data.get("low", 0),
                    accent,
                ),
            ],
        )