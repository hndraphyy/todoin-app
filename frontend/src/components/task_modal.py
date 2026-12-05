import flet as ft
import datetime
from src.utils.constants import COLOR_PRIMARY, INPUT_BORDER, COLOR_BORDER

class TaskModal(ft.AlertDialog):
    def __init__(self, on_save):
        super().__init__()
        self.on_save = on_save
        self.modal = True
        self.bgcolor = ft.Colors.WHITE 
        self.surface_tint_color = ft.Colors.WHITE
        self.title = ft.Text("Add New Task", font_family="Outfit-Bold", size=22)

        HALF_WIDTH = 260 
        self.selected_date = None
        self.selected_time = None

        # Form Input
        self.title_input = ft.TextField(label="Task Title *", border=INPUT_BORDER, autofocus=True, text_style=ft.TextStyle(font_family="Outfit"))
        self.desc_input = ft.TextField(label="Description (Optional)", multiline=True, min_lines=3, max_lines=5, border=INPUT_BORDER, text_style=ft.TextStyle(font_family="Outfit"))
        self.priority_dropdown = ft.Dropdown(
            label="Priority *", options=[ft.DropdownOption("High"), ft.DropdownOption("Medium"), ft.DropdownOption("Low")],
            border=INPUT_BORDER, text_style=ft.TextStyle(font_family="Outfit")
        )
        
        # Date & Time Buttons
        self.date_text = ft.Text("Select Date *", color="gray", font_family="Outfit", size=14)
        self.date_btn = ft.Container(
            content=ft.Row([self.date_text, ft.Icon(ft.Icons.CALENDAR_MONTH, color="gray", size=18)]),
            padding=15, border=ft.Border.all(1, COLOR_BORDER), border_radius=8, on_click=self.open_date_picker, width=HALF_WIDTH 
        )
        self.time_text = ft.Text("Select Time *", color="gray", font_family="Outfit", size=14)
        self.time_btn = ft.Container(
            content=ft.Row([self.time_text, ft.Icon(ft.Icons.ACCESS_TIME, color="gray", size=18)]),
            padding=15, border=ft.Border.all(1, COLOR_BORDER), border_radius=8, on_click=self.open_time_picker, width=HALF_WIDTH 
        )
        datetime_row = ft.Row([self.date_btn, self.time_btn], spacing=20)
        
        # Tombol Aksi
        cancel_btn = ft.Button(
            content=ft.Text("Cancel", font_family="Outfit-SemiBold"), bgcolor=ft.Colors.WHITE, color=COLOR_PRIMARY,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8), side=ft.BorderSide(1, COLOR_PRIMARY)),
            height=45, expand=True, on_click=self.close_modal
        )
        save_btn = ft.Button(
            content=ft.Text("Save", font_family="Outfit-SemiBold"), bgcolor=COLOR_PRIMARY, color=ft.Colors.WHITE,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
            height=45, expand=True, on_click=self.save_data
        )

        self.content = ft.Container(
            width=550, 
            content=ft.Column(
                controls=[self.title_input, self.desc_input, self.priority_dropdown, datetime_row], 
                tight=True, spacing=20, horizontal_alignment=ft.CrossAxisAlignment.STRETCH 
            )
        )
        self.actions = [ft.Row(controls=[cancel_btn, save_btn], spacing=20, width=550)]

    def open_date_picker(self, e):
        date_picker = ft.DatePicker(first_date=datetime.datetime(2023, 1, 1), value=self.selected_date, on_change=self.handle_date_change)
        e.control.page.overlay.append(date_picker)
        date_picker.open = True
        e.control.page.update()

    def open_time_picker(self, e):
        time_picker = ft.TimePicker(value=self.selected_time, on_change=self.handle_time_change)
        e.control.page.overlay.append(time_picker)
        time_picker.open = True
        e.control.page.update()

    def handle_date_change(self, e):
        if e.control.value:
            # KUNCI 1: Paksa konversi ke waktu lokal laptop segera setelah dipilih
            self.selected_date = e.control.value.astimezone()
            self.date_text.value = self.selected_date.strftime("%d %b %Y")
            self.date_text.color = "black"
            self.date_btn.border = ft.Border.all(1, COLOR_BORDER) 
            self.date_btn.update()
            self.date_text.update()

    def handle_time_change(self, e):
        if e.control.value:
            self.selected_time = e.control.value
            self.time_text.value = self.selected_time.strftime("%H:%M")
            self.time_text.color = "black"
            self.time_btn.border = ft.Border.all(1, COLOR_BORDER)
            self.time_btn.update()
            self.time_text.update()

    def close_modal(self, e):
        self.open = False
        e.control.page.update()

    def save_data(self, e):
        is_valid = True
        if not self.title_input.value or not self.title_input.value.strip():
            self.title_input.error_text = "Title is required!"; self.title_input.border_color = ft.Colors.RED; is_valid = False
        else:
            self.title_input.error_text = None; self.title_input.border_color = COLOR_BORDER
        if not self.priority_dropdown.value:
            self.priority_dropdown.error_text = "Priority is required!"; self.priority_dropdown.border_color = ft.Colors.RED; is_valid = False
        else:
            self.priority_dropdown.error_text = None; self.priority_dropdown.border_color = COLOR_BORDER
        if not self.selected_date:
            self.date_btn.border = ft.Border.all(1, ft.Colors.RED); self.date_text.color = ft.Colors.RED; self.date_text.value = "Date is required!"; is_valid = False
        if not self.selected_time:
            self.time_btn.border = ft.Border.all(1, ft.Colors.RED); self.time_text.color = ft.Colors.RED; self.time_text.value = "Time is required!"; is_valid = False
        
        self.update()
        if not is_valid: return

        # KUNCI 2: Ambil tanggal (date) saja, jangan pakai astimezone() di time
        combined_datetime = datetime.datetime.combine(self.selected_date.date(), self.selected_time)
        
        # Tambahkan timezone lokal (misal +07:00) agar diterima Golang
        local_tz_offset = datetime.datetime.now().astimezone().strftime('%z') 
        tz_string = f"{local_tz_offset[:3]}:{local_tz_offset[3:]}" if local_tz_offset else "+00:00"
        
        deadline_at = combined_datetime.strftime("%Y-%m-%dT%H:%M:%S") + tz_string
        print(f"MENGIRIM KE BACKEND: {deadline_at}") 

        data = {
            "title": self.title_input.value,
            "description": self.desc_input.value,
            "priority": self.priority_dropdown.value.lower(),
            "deadline_at": deadline_at
        }
        
        self.open = False
        e.control.page.update()
        self.on_save(data)