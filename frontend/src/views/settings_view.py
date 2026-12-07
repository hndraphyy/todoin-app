import flet as ft
from src.utils.constants import COLOR_WHITE, COLOR_PRIMARY
from src.utils.localization import L10n

class SettingsView(ft.Container):
    def __init__(self, on_language_change):
        super().__init__()
        self.expand = True
        self.padding = 20
        self.on_language_change = on_language_change
        
        # 1. Header
        header = ft.Column([
            ft.Text(L10n.get("settings", "title"), size=30, font_family="Outfit-Bold"),
            ft.Text(L10n.get("settings", "desc"), font_family="Outfit", color="gray"),
        ])
        
        # 2. Dropdown Bahasa
        self.lang_dropdown = ft.Dropdown(
            label=L10n.get("settings", "language"),
            options=[
                ft.DropdownOption(key="en", text="English (EN)"),
                ft.DropdownOption(key="id", text="Bahasa Indonesia (ID)"),
            ],
            value=L10n._current_lang,
            width=300,
            border_radius=8,
            border_color=ft.Colors.GREY_300,
        )
        
        # 3. Tombol Simpan
        save_btn = ft.Button(
            content=ft.Text(L10n.get("settings", "save_btn"), font_family="Outfit-SemiBold"),
            bgcolor=COLOR_PRIMARY,
            color=ft.Colors.WHITE,
            height=45,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
            on_click=self.save_settings
        )
        
        # 4. Card Pembungkus
        settings_card = ft.Container(
            bgcolor=COLOR_WHITE,
            padding=30,
            border_radius=12,
            shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK), offset=ft.Offset(0, 4)),
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.LANGUAGE, color=COLOR_PRIMARY, size=28),
                    ft.Text(L10n.get("settings", "general"), size=18, font_family="Outfit-Bold")
                ]),
                ft.Divider(height=20, color="transparent"),
                ft.Text(L10n.get("settings", "lang_desc"), font_family="Outfit", color="gray", size=14),
                self.lang_dropdown,
                ft.Divider(height=10, color="transparent"),
                save_btn
            ], spacing=10)
        )

        self.content = ft.Column(
            controls=[
                header,
                ft.Divider(height=30, color="transparent"),
                settings_card
            ],
            expand=True,
            scroll=ft.ScrollMode.AUTO
        )

    def save_settings(self, e):
        selected_lang = self.lang_dropdown.value
        
        self.on_language_change(selected_lang)