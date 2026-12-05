import flet as ft
import datetime
from src.utils.constants import HEIGHT_INPUT, INPUT_BORDER, COLOR_BORDER, COLOR_TEXT_GRAY

class TaskFilterBar(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = False
        
        # 1. Input Pencarian
        self.search_input = ft.TextField(
            hint_text="Search by task...", 
            hint_style=ft.TextStyle(color=COLOR_TEXT_GRAY),
            prefix_icon=ft.Icons.SEARCH,
            expand=True, height=HEIGHT_INPUT,
            border=INPUT_BORDER,
            content_padding=ft.Padding.symmetric(horizontal=15),
        )

        # 2. Dropdown Prioritas
        self.priority_filter = ft.Dropdown(
            hint_text="Prioritas",
            options=[
                ft.DropdownOption("Semua Prioritas"), 
                ft.DropdownOption("High"),            
                ft.DropdownOption("Medium"),          
                ft.DropdownOption("Low"),             
            ],
            width=160, height=HEIGHT_INPUT,
            border=INPUT_BORDER,
            content_padding=ft.Padding.symmetric(horizontal=15),
        )

        # 3. Filter Tanggal
        self.date_text = ft.Text("mm/dd/yyyy", color=COLOR_TEXT_GRAY, font_family="Outfit")
        self.date_picker = ft.DatePicker(
            first_date=datetime.datetime(2023, 1, 1),
            last_date=datetime.datetime(2030, 12, 31),
            on_change=self.handle_date_change,
        )
        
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

        # Susun layout Filter
        self.content = ft.Row([self.search_input, self.priority_filter, self.date_btn])

    def open_date_picker(self, e):
        e.control.page.dialog = self.date_picker
        self.date_picker.open = True
        e.control.page.update()

    def handle_date_change(self, e):
        if self.date_picker.value:
            self.date_text.value = self.date_picker.value.strftime("%m/%d/%Y")
            self.date_text.color = "black"
            self.date_text.update()