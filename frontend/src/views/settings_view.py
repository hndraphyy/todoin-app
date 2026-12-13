import flet as ft
from src.utils.constants import COLOR_PRIMARY
from src.utils.theme import ThemeManager
from src.utils.localization import L10n

class SettingsView(ft.Container):
    def __init__(self, on_language_change, on_theme_change):
        super().__init__()
        self.expand = True
        self.padding = 20
        self.on_language_change = on_language_change
        self.on_theme_change = on_theme_change
        
        card_bg = ThemeManager.get_color("card_bg")
        text_main = ThemeManager.get_color("text_main")

        header = ft.Column([
            ft.Text(L10n.get("settings", "title"), size=30, font_family="Outfit-Bold", color=text_main),
            ft.Text(L10n.get("settings", "desc"), font_family="Outfit", color=ThemeManager.get_color("text_gray")),
        ])
        
        self.lang_dropdown = ft.Dropdown(
            label=L10n.get("settings", "language"),
            options=[
                ft.DropdownOption(key="en", text="English (EN)"),
                ft.DropdownOption(key="id", text="Bahasa Indonesia (ID)"),
            ],
            value=L10n._current_lang,
            width=300,
            border_radius=8,
            border_color=ThemeManager.get_color("border"),
            # on_change=lambda e: self.on_language_change(e.control.value),
        )

        # Toggle Switch Tema
        self.theme_switch = ft.Switch(
            label="Dark Mode",
            value=ThemeManager.is_dark(),
            active_color=COLOR_PRIMARY,
            on_change=lambda e: self.on_theme_change(e.control.value)
        )
        
        save_btn = ft.Button(
            content=ft.Text(L10n.get("settings", "save_btn"), font_family="Outfit-SemiBold"),
            bgcolor=COLOR_PRIMARY, color=ft.Colors.WHITE, height=45,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
            on_click=self.save_settings
        )
        
        settings_card = ft.Container(
            bgcolor=card_bg, padding=30, border_radius=12,
            shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK), offset=ft.Offset(0, 4)),
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.LANGUAGE, color=COLOR_PRIMARY, size=28),
                    ft.Text(L10n.get("settings", "general"), size=18, font_family="Outfit-Bold", color=text_main)
                ]),
                ft.Divider(height=20, color="transparent"),
                ft.Text(L10n.get("settings", "lang_desc"), font_family="Outfit", color=ThemeManager.get_color("text_gray"), size=14),
                self.lang_dropdown,
                ft.Divider(height=10, color="transparent"),
                self.theme_switch,
                ft.Divider(height=10, color="transparent"),
                save_btn
            ], spacing=10)
        )

        self.content = ft.Column(controls=[header, ft.Divider(height=30, color="transparent"), settings_card], expand=True, scroll=ft.ScrollMode.AUTO)

    def save_settings(self, e):
        self.on_language_change(self.lang_dropdown.value)