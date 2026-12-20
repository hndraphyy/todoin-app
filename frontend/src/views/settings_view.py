import flet as ft
from src.utils.localization import L10n
from src.utils.theme import ThemeManager
from src.utils.user_prefs import DEFAULT_ACCENT_COLOR

COLOR_PALETTE = [
    ("#2D8C64", "Emerald"),
    ("#2563EB", "Blue"),
    ("#7C3AED", "Violet"),
    ("#DB2777", "Rose"),
    ("#D97706", "Amber"),
    ("#0D9488", "Teal"),
]


class SettingsView(ft.Container):
    def __init__(
        self,
        on_language_change,
        on_theme_change,
        on_accent_change=None,
        on_reset_accent=None,
    ):
        super().__init__()
        self.expand = True
        self.padding = 10

        self.on_language_change = on_language_change
        self.on_theme_change = on_theme_change
        self.on_accent_change = on_accent_change
        self.on_reset_accent = on_reset_accent

        self.draft_accent = ThemeManager.get_accent_color()
        self.swatch_controls: dict[str, ft.Container] = {}

        self.card_bg = ThemeManager.get_color("card_bg")
        self.text_main = ThemeManager.get_color("text_main")
        self.text_gray = ThemeManager.get_color("text_gray")
        self.border_color = ThemeManager.get_color("border")
        self.primary_color = ThemeManager.get_color("primary")

        self.content = ft.Column(
            controls=[
                self._build_header(),
                ft.Divider(height=24, color="transparent"),
                self._build_settings_card(),
            ],
            expand=True,
            scroll=ft.ScrollMode.AUTO,
        )

    def _build_header(self) -> ft.Control:
        return ft.Column(
            controls=[
                ft.Text(
                    L10n.get("settings", "title"),
                    size=30,
                    font_family="Outfit-Bold",
                    color=self.text_main,
                ),
                ft.Text(
                    L10n.get("settings", "desc"),
                    font_family="Outfit",
                    color=self.text_gray,
                ),
            ]
        )

    def _build_language_section(self) -> ft.Control:
        border_color = ThemeManager.get_color("border")
        accent = ThemeManager.get_color("primary")

        self.lang_dropdown = ft.Dropdown(
            # label=L10n.get("settings", "language"),
            options=[
                ft.DropdownOption(key="en", text="English (EN)"),
                ft.DropdownOption(key="id", text="Bahasa Indonesia (ID)"),
            ],
            value=L10n.get_lang(),
            width=300,
            color=self.text_main,
            bgcolor=self.card_bg,
            border={
                ft.ControlState.DEFAULT: ft.OutlineInputBorder(
                    border_radius=8,
                    side=ft.BorderSide(width=1.2, color=border_color),
                ),
                ft.ControlState.FOCUSED: ft.OutlineInputBorder(
                    border_radius=8,
                    side=ft.BorderSide(width=2, color=accent),
                ),
            },
        )

        return ft.Column(
            controls=[
                ft.Text(
                    L10n.get("settings", "lang_desc"),
                    font_family="Outfit",
                    color=self.text_gray,
                    size=14,
                ),
                self.lang_dropdown,
            ],
            spacing=8,
        )

    def _build_theme_section(self) -> ft.Control:
        self.theme_switch = ft.Switch(
            label="Dark Mode",
            value=ThemeManager.is_dark(),
            active_color=self.primary_color,
            on_change=lambda e: self.on_theme_change(e.control.value),
        )
        return self.theme_switch

    def _build_color_swatch(self, hex_color: str, label: str) -> ft.Container:
        is_selected = hex_color.upper() == self.draft_accent.upper()
        swatch = ft.Container(
            width=36,
            height=36,
            border_radius=18,
            bgcolor=hex_color,
            tooltip=label,
            border=ft.Border.all(
                width=3 if is_selected else 1,
                color=self.text_main if is_selected else self.border_color,
            ),
            on_click=lambda e, c=hex_color: self._select_draft_accent(c),
        )
        self.swatch_controls[hex_color.upper()] = swatch
        return swatch

    def _refresh_swatches_ui(self):
        for hex_key, swatch in self.swatch_controls.items():
            is_selected = hex_key == self.draft_accent.upper()
            swatch.border = ft.Border.all(
                width=3 if is_selected else 1,
                color=self.text_main if is_selected else self.border_color,
            )
            swatch.update()

    def _select_draft_accent(self, hex_color: str):
        self.draft_accent = hex_color.upper()
        self._refresh_swatches_ui()

    def _reset_draft_accent(self):
        self.draft_accent = DEFAULT_ACCENT_COLOR.upper()
        self._refresh_swatches_ui()

    def _build_palette_section(self) -> ft.Control:
        self.swatch_controls.clear()
        swatches = [
            self._build_color_swatch(hex_color, label)
            for hex_color, label in COLOR_PALETTE
        ]

        reset_btn = ft.OutlinedButton(
            content=ft.Text(
                L10n.get("settings", "reset_color"),
                font_family="Outfit-SemiBold",
                color=self.text_main,
            ),
            on_click=lambda e: self._reset_draft_accent(),
        )

        return ft.Column(
            controls=[
                ft.Text(
                    L10n.get("settings", "accent_color"),
                    font_family="Outfit-SemiBold",
                    color=self.text_main,
                    size=14,
                ),
                ft.Row(controls=swatches, wrap=True, spacing=10, run_spacing=10),
                ft.Container(content=reset_btn, padding=ft.Padding.only(top=4)),
            ],
            spacing=8,
        )

    def _build_actions_section(self) -> ft.Control:
        save_btn = ft.Button(
            content=ft.Text(
                L10n.get("settings", "save_btn"),
                font_family="Outfit-SemiBold",
            ),
            bgcolor=self.primary_color,
            color=ft.Colors.WHITE,
            height=45,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
            on_click=self.save_settings,
        )
        return ft.Container(content=save_btn, padding=ft.Padding.only(top=30))

    def _build_settings_card(self) -> ft.Control:
        return ft.Container(
            bgcolor=self.card_bg,
            padding=30,
            border_radius=12,
            shadow=ft.BoxShadow(
                blur_radius=10,
                color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
                offset=ft.Offset(0, 4),
            ),
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Icon(
                                ft.Icons.PALETTE_OUTLINED,
                                color=self.primary_color,
                                size=28,
                            ),
                            ft.Text(
                                L10n.get("settings", "general"),
                                size=18,
                                font_family="Outfit-Bold",
                                color=self.text_main,
                            ),
                        ]
                    ),
                    ft.Divider(height=16, color="transparent"),
                    self._build_language_section(),
                    ft.Divider(height=10, color="transparent"),
                    self._build_theme_section(),
                    ft.Divider(height=12, color="transparent"),
                    self._build_palette_section(),
                    self._build_actions_section(),
                ],
                spacing=10,
            ),
        )

    def save_settings(self, e):
        lang_changed = (
            self.on_language_change
            and self.lang_dropdown.value
            and self.lang_dropdown.value != L10n.get_lang()
        )
        accent_changed = (
            self.draft_accent.upper() != ThemeManager.get_accent_color().upper()
        )

        if accent_changed and self.on_accent_change:
            self.on_accent_change(self.draft_accent)

        if lang_changed and self.on_language_change:
            self.on_language_change(self.lang_dropdown.value)