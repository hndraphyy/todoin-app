import asyncio
import datetime
import flet as ft
from src.utils.constants import HEIGHT_INPUT
from src.utils.theme import ThemeManager
from src.utils.localization import L10n


class TaskFilterBar(ft.Container):
    def __init__(self, on_filter_change):
        super().__init__()
        self.expand = False
        self.on_filter_change = on_filter_change
        self.selected_date = None
        self.debounce_task = None

        text_gray = ThemeManager.get_color("text_gray")
        text_main = ThemeManager.get_color("text_main")
        border_color = ThemeManager.get_color("border")
        input_bg = ThemeManager.get_color("bg_primary")
        accent = ThemeManager.get_color("primary")

        input_borders = {
            ft.ControlState.DEFAULT: ft.OutlineInputBorder(
                border_radius=8,
                side=ft.BorderSide(width=1.2, color=border_color),
            ),
            ft.ControlState.FOCUSED: ft.OutlineInputBorder(
                border_radius=8,
                side=ft.BorderSide(width=2, color=accent),
            ),
        }

        self.search_input = ft.TextField(
            hint_text=L10n.get("filter", "search"),
            hint_style=ft.TextStyle(color=text_gray),
            text_style=ft.TextStyle(color=text_main),
            prefix_icon=ft.Icons.SEARCH,
            expand=True,
            height=HEIGHT_INPUT,
            border=input_borders,
            cursor_color=accent,
            content_padding=ft.Padding.symmetric(horizontal=15),
            bgcolor=input_bg,
            on_change=self.on_search_change,
        )

        self.priority_filter = ft.Dropdown(
            hint_text=L10n.get("filter", "priority"),
            options=[
                ft.DropdownOption(
                    key="All Priorities", text=L10n.get("filter", "priority")
                ),
                ft.DropdownOption(key="High", text=L10n.get("form", "prio_high")),
                ft.DropdownOption(key="Medium", text=L10n.get("form", "prio_med")),
                ft.DropdownOption(key="Low", text=L10n.get("form", "prio_low")),
            ],
            width=160,
            height=HEIGHT_INPUT,
            color=text_main,
            border=input_borders,
            content_padding=ft.Padding.symmetric(horizontal=15),
            bgcolor=input_bg,
            on_select=self.trigger_filter,
        )

        self.date_text = ft.Text(
            L10n.get("filter", "date"),
            color=text_gray,
            font_family="Outfit",
        )

        self.date_btn = ft.Container(
            content=ft.Row(
                [
                    self.date_text,
                    ft.Icon(
                        ft.Icons.CALENDAR_MONTH_OUTLINED,
                        color=text_gray,
                        size=20,
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            width=160,
            height=HEIGHT_INPUT,
            padding=ft.Padding.symmetric(horizontal=15),
            border=ft.Border.all(1.2, border_color),
            border_radius=8,
            bgcolor=input_bg,
            on_click=self.open_date_picker,
        )

        self.content = ft.Row(
            [self.search_input, self.priority_filter, self.date_btn]
        )

    def on_search_change(self, e):
        if self.debounce_task and not self.debounce_task.done():
            self.debounce_task.cancel()
        self.debounce_task = asyncio.create_task(self._debounced_search())

    async def _debounced_search(self):
        try:
            await asyncio.sleep(0.5)
            self.trigger_filter(None)
        except asyncio.CancelledError:
            pass

    def trigger_filter(self, e):
        search_val = self.search_input.value
        priority_val = self.priority_filter.value

        if priority_val and priority_val != "All Priorities":
            priority_val = priority_val.lower()
        else:
            priority_val = None

        date_val = None
        if self.selected_date:
            date_val = self.selected_date.strftime("%Y-%m-%d")

        self.on_filter_change(search_val, priority_val, date_val)

    def open_date_picker(self, e):
        date_picker = ft.DatePicker(
            first_date=datetime.datetime(2023, 1, 1),
            last_date=datetime.datetime(2030, 12, 31),
            on_change=self.handle_date_change,
        )
        self.page.overlay.append(date_picker)
        date_picker.open = True
        self.page.update()

    def handle_date_change(self, e):
        if e.control.value:
            self.selected_date = e.control.value
            self.date_text.value = e.control.value.strftime("%m/%d/%Y")
            self.date_text.color = ThemeManager.get_color("text_main")
            self.date_text.update()
            self.trigger_filter(None)