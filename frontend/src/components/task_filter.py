import flet as ft
import datetime
from src.utils.constants import HEIGHT_INPUT, INPUT_BORDER, COLOR_BORDER, COLOR_TEXT_GRAY
from src.utils.localization import L10n

class TaskFilterBar(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = False 
        
        self.search_input = ft.TextField(
            hint_text=L10n.get("filter", "search"), 
            hint_style=ft.TextStyle(color=COLOR_TEXT_GRAY),
            prefix_icon=ft.Icons.SEARCH,
            expand=True, height=HEIGHT_INPUT,
            border=INPUT_BORDER,
            content_padding=ft.Padding.symmetric(horizontal=15),
        )

        self.priority_filter = ft.Dropdown(
            hint_text=L10n.get("filter", "priority"),
            options=[
                ft.DropdownOption(key="All Priorities", text=L10n.get("filter", "priority")), 
                ft.DropdownOption(key="High", text=L10n.get("form", "prio_high")),            
                ft.DropdownOption(key="Medium", text=L10n.get("form", "prio_med")),          
                ft.DropdownOption(key="Low", text=L10n.get("form", "prio_low")),             
            ],
            width=160, height=HEIGHT_INPUT,
            border=INPUT_BORDER,
            content_padding=ft.Padding.symmetric(horizontal=15),
        )

        self.date_text = ft.Text(L10n.get("filter", "date"), color=COLOR_TEXT_GRAY, font_family="Outfit")
        
        self.date_btn = ft.Container(
            content=ft.Row(
                [self.date_text, ft.Icon(ft.Icons.CALENDAR_MONTH_OUTLINED, color=COLOR_TEXT_GRAY, size=20)],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            ),
            width=160, height=HEIGHT_INPUT,
            padding=ft.Padding.symmetric(horizontal=15),
            border=ft.Border.all(1, COLOR_BORDER),
            border_radius=8, bgcolor="white",
            on_click=self.open_date_picker, 
        )

        self.content = ft.Row([self.search_input, self.priority_filter, self.date_btn])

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
            self.date_text.value = e.control.value.strftime("%m/%d/%Y")
            self.date_text.color = "black"
            self.date_text.update()