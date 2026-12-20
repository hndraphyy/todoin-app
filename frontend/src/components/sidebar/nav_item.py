import flet as ft
from src.utils.constants import COLOR_RED, COLOR_WHITE
from src.utils.theme import ThemeManager


class NavItem(ft.Container):
    def __init__(self, icon, text, index, on_click, is_active=False, exit_style=False):
        super().__init__()
        self.index = index
        self.on_click = on_click
        self.border_radius = 9
        self.padding = ft.Padding.symmetric(horizontal=10, vertical=10)
        self.animate = ft.Animation(300, ft.AnimationCurve.EASE_OUT)

        if exit_style:
            self.bgcolor = ft.Colors.TRANSPARENT
            self.border = None
            text_color = COLOR_RED
        else:
            self.bgcolor = COLOR_WHITE if is_active else ft.Colors.TRANSPARENT
            text_color = (
                ThemeManager.get_color("primary") if is_active else COLOR_WHITE
            )
            self.on_hover = self.hover_effect

        self.icon_control = ft.Icon(icon, color=text_color, size=30)
        self.text_control = ft.Text(
            text, color=text_color, font_family="Outfit-SemiBold", size=18
        )

        self.content = ft.Row(
            [self.icon_control, self.text_control],
            spacing=10,
            alignment=ft.MainAxisAlignment.START,
        )

    def hover_effect(self, e):
        if self.bgcolor == ft.Colors.TRANSPARENT:
            self.bgcolor = (
                ft.Colors.with_opacity(0.1, COLOR_WHITE)
                if e.data == "true"
                else ft.Colors.TRANSPARENT
            )
            self.update()