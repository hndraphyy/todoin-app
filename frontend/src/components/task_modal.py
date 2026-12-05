import flet as ft
import datetime
from src.utils.constants import COLOR_BORDER, COLOR_PRIMARY, INPUT_BORDER

class TaskModal(ft.AlertDialog):
    def __init__(self, on_save):
        super().__init__()
        self.on_save = on_save
        self.modal = True
        self.title = ft.Text("Tambah Task Baru", font_family="Outfit-Bold")

        # Input fields
        self.title_input = ft.TextField(label="Judul Task", border=INPUT_BORDER, autofocus=True, text_style=ft.TextStyle(font_family="Outfit"))
        self.desc_input = ft.TextField(label="Deskripsi", multiline=True, min_lines=2, border=INPUT_BORDER, text_style=ft.TextStyle(font_family="Outfit"))
        self.priority_dropdown = ft.Dropdown(
            label="Prioritas",
            options=[ft.DropdownOption("High"), ft.DropdownOption("Medium"), ft.DropdownOption("Low")],
            value="Medium", border=INPUT_BORDER, text_style=ft.TextStyle(font_family="Outfit")
        )
        
        # Datepicker
        self.date_text = ft.Text("Pilih Tanggal", color="gray", font_family="Outfit")
        self.date_picker = ft.DatePicker(first_date=datetime.datetime(2023, 1, 1), on_change=self.handle_date_change)
        self.date_btn = ft.Container(
            content=ft.Row([self.date_text, ft.Icon(ft.Icons.CALENDAR_MONTH, color="gray")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            padding=15, border=ft.Border.all(1, COLOR_BORDER), border_radius=8, on_click=self.open_date_picker
        )

        self.content = ft.Column(controls=[self.title_input, self.desc_input, self.priority_dropdown, self.date_btn], tight=True, spacing=15)

        self.actions = [
            ft.TextButton("Batal", on_click=self.close_modal),
            ft.Button("Simpan", bgcolor=COLOR_PRIMARY, color="white", on_click=self.save_data)
        ]

    def open_date_picker(self, e):
        e.control.page.dialog = self.date_picker
        self.date_picker.open = True
        e.control.page.update()

    def handle_date_change(self, e):
        if self.date_picker.value:
            self.date_text.value = self.date_picker.value.strftime("%d %b %Y")
            self.date_text.color = "black"
            self.date_text.update()

    def close_modal(self, e):
        self.open = False
        e.control.page.update()

    def save_data(self, e):
        data = {
            "title": self.title_input.value,
            "description": self.desc_input.value,
            "priority": self.priority_dropdown.value,
            "deadline_at": self.date_picker.value.strftime("%Y-%m-%dT%H:%M:%SZ") if self.date_picker.value else None
        }
        self.on_save(data)
        self.open = False
        e.control.page.update()