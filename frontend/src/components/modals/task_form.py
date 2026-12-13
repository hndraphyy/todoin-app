import flet as ft
import datetime
from src.utils.theme import ThemeManager
from src.utils.localization import L10n


class TaskModal(ft.AlertDialog):
    def __init__(self, on_save, task_data=None):
        super().__init__()
        self.on_save = on_save
        self.task_data = task_data
        self.task_id = task_data.get("id") if task_data else None

        self.modal = True
        card_bg = ThemeManager.get_color("card_bg")
        self.bgcolor = card_bg

        text_main = ThemeManager.get_color("text_main")
        text_gray = ThemeManager.get_color("text_gray")
        border_color = ThemeManager.get_color("border")
        accent = ThemeManager.get_color("primary")

        self.default_input_borders = {
            ft.ControlState.DEFAULT: ft.OutlineInputBorder(
                border_radius=8,
                side=ft.BorderSide(width=1.2, color=border_color),
            ),
            ft.ControlState.FOCUSED: ft.OutlineInputBorder(
                border_radius=8,
                side=ft.BorderSide(width=2, color=accent),
            ),
        }
        self.error_input_borders = {
            ft.ControlState.DEFAULT: ft.OutlineInputBorder(
                border_radius=8,
                side=ft.BorderSide(width=1.5, color=ft.Colors.RED),
            ),
            ft.ControlState.FOCUSED: ft.OutlineInputBorder(
                border_radius=8,
                side=ft.BorderSide(width=2, color=ft.Colors.RED),
            ),
        }

        title_key = "title_edit" if task_data else "title_add"
        self.title = ft.Text(
            L10n.get("form", title_key),
            font_family="Outfit-Bold",
            size=22,
            color=text_main,
        )

        HALF_WIDTH = 260
        self.selected_date = None
        self.selected_time = None

        self.title_input = ft.TextField(
            label=L10n.get("form", "input_title"),
            label_style=ft.TextStyle(color=text_gray),
            autofocus=True,
            text_style=ft.TextStyle(font_family="Outfit", color=text_main),
            border=self.default_input_borders,
            cursor_color=accent,
            bgcolor=card_bg,
            value=task_data.get("title", "") if task_data else "",
        )
        self.desc_input = ft.TextField(
            label=L10n.get("form", "input_desc"),
            label_style=ft.TextStyle(color=text_gray),
            multiline=True,
            min_lines=3,
            max_lines=5,
            text_style=ft.TextStyle(font_family="Outfit", color=text_main),
            border=self.default_input_borders,
            cursor_color=accent,
            bgcolor=card_bg,
            value=task_data.get("description", "") if task_data else "",
        )
        self.priority_dropdown = ft.Dropdown(
            label=L10n.get("form", "input_prio"),
            label_style=ft.TextStyle(color=text_gray),
            options=[
                ft.DropdownOption(key="High", text=L10n.get("form", "prio_high")),
                ft.DropdownOption(key="Medium", text=L10n.get("form", "prio_med")),
                ft.DropdownOption(key="Low", text=L10n.get("form", "prio_low")),
            ],
            color=text_main,
            text_style=ft.TextStyle(font_family="Outfit", color=text_main),
            border=self.default_input_borders,
            bgcolor=card_bg,
            value=task_data.get("priority", "").capitalize() if task_data else None,
        )

        date_display = L10n.get("form", "btn_date")
        time_display = L10n.get("form", "btn_time")

        if (
            task_data
            and task_data.get("deadline_at")
            and not task_data["deadline_at"].startswith("0001")
        ):
            try:
                raw_dt = task_data["deadline_at"].replace("Z", "+00:00")
                dt = datetime.datetime.fromisoformat(raw_dt).astimezone()
                self.selected_date = dt.date()
                self.selected_time = dt.time()
                date_display = dt.strftime("%d %b %Y")
                time_display = dt.strftime("%H:%M")
            except Exception:
                pass

        self.date_text = ft.Text(
            date_display,
            color=text_main if self.selected_date else text_gray,
            font_family="Outfit",
            size=14,
        )
        self.date_btn = ft.Container(
            content=ft.Row(
                [
                    self.date_text,
                    ft.Icon(
                        ft.Icons.CALENDAR_MONTH, color=text_gray, size=18
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            padding=15,
            border=ft.Border.all(1.2, border_color),
            border_radius=8,
            bgcolor=card_bg,
            on_click=self.open_date_picker,
            width=HALF_WIDTH,
        )

        self.time_text = ft.Text(
            time_display,
            color=text_main if self.selected_time else text_gray,
            font_family="Outfit",
            size=14,
        )
        self.time_btn = ft.Container(
            content=ft.Row(
                [
                    self.time_text,
                    ft.Icon(ft.Icons.ACCESS_TIME, color=text_gray, size=18),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            padding=15,
            border=ft.Border.all(1.2, border_color),
            border_radius=8,
            bgcolor=card_bg,
            on_click=self.open_time_picker,
            width=HALF_WIDTH,
        )
        datetime_row = ft.Row([self.date_btn, self.time_btn], spacing=20)

        cancel_btn = ft.Button(
            content=ft.Text(
                L10n.get("form", "btn_cancel"), font_family="Outfit-SemiBold"
            ),
            bgcolor=card_bg,
            color=accent,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=8),
                side=ft.BorderSide(1, accent),
            ),
            height=45,
            expand=True,
            on_click=self.close_modal,
        )
        save_btn = ft.Button(
            content=ft.Text(
                L10n.get("form", "btn_save"), font_family="Outfit-SemiBold"
            ),
            bgcolor=accent,
            color=ft.Colors.WHITE,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
            height=45,
            expand=True,
            on_click=self.save_data,
        )

        self.content = ft.Container(
            width=550,
            content=ft.Column(
                controls=[
                    self.title_input,
                    self.desc_input,
                    self.priority_dropdown,
                    datetime_row,
                ],
                tight=True,
                spacing=20,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            ),
        )
        self.actions = [
            ft.Row(controls=[cancel_btn, save_btn], spacing=20, width=550)
        ]

    def _dismiss(self, page: ft.Page | None):
        target_page = page or self.page
        if target_page and hasattr(target_page, "pop_dialog"):
            target_page.pop_dialog()
        else:
            self.open = False
            if target_page:
                target_page.update()

    def open_date_picker(self, e):
        date_picker = ft.DatePicker(
            first_date=datetime.datetime(2023, 1, 1),
            value=self.selected_date,
            on_change=self.handle_date_change,
        )
        page = e.control.page
        if hasattr(page, "show_dialog"):
            page.show_dialog(date_picker)
        else:
            page.overlay.append(date_picker)
            date_picker.open = True
            page.update()

    def open_time_picker(self, e):
        time_picker = ft.TimePicker(
            value=self.selected_time, on_change=self.handle_time_change
        )
        page = e.control.page
        if hasattr(page, "show_dialog"):
            page.show_dialog(time_picker)
        else:
            page.overlay.append(time_picker)
            time_picker.open = True
            page.update()

    def handle_date_change(self, e):
        if e.control.value:
            self.selected_date = e.control.value.astimezone().date()
            self.date_text.value = self.selected_date.strftime("%d %b %Y")
            self.date_text.color = ThemeManager.get_color("text_main")
            self.date_btn.border = ft.Border.all(
                1.2, ThemeManager.get_color("border")
            )
            self.date_btn.update()
            self.date_text.update()

    def handle_time_change(self, e):
        if e.control.value:
            self.selected_time = e.control.value
            self.time_text.value = self.selected_time.strftime("%H:%M")
            self.time_text.color = ThemeManager.get_color("text_main")
            self.time_btn.border = ft.Border.all(
                1.2, ThemeManager.get_color("border")
            )
            self.time_btn.update()
            self.time_text.update()

    def close_modal(self, e):
        self._dismiss(e.control.page)

    def save_data(self, e):
        is_valid = True

        if not self.title_input.value or not self.title_input.value.strip():
            self.title_input.error = L10n.get("form", "err_title")
            self.title_input.border = self.error_input_borders
            is_valid = False
        else:
            self.title_input.error = None
            self.title_input.border = self.default_input_borders

        if not self.priority_dropdown.value:
            self.priority_dropdown.error = L10n.get("form", "err_prio")
            self.priority_dropdown.border = self.error_input_borders
            is_valid = False
        else:
            self.priority_dropdown.error = None
            self.priority_dropdown.border = self.default_input_borders

        if not self.selected_date:
            self.date_btn.border = ft.Border.all(1.5, ft.Colors.RED)
            self.date_text.color = ft.Colors.RED
            self.date_text.value = L10n.get("form", "err_date")
            is_valid = False

        if not self.selected_time:
            self.time_btn.border = ft.Border.all(1.5, ft.Colors.RED)
            self.time_text.color = ft.Colors.RED
            self.time_text.value = L10n.get("form", "err_time")
            is_valid = False

        self.update()
        if not is_valid:
            return

        combined_datetime = datetime.datetime.combine(
            self.selected_date, self.selected_time
        )
        local_tz_offset = datetime.datetime.now().astimezone().strftime("%z")
        tz_string = (
            f"{local_tz_offset[:3]}:{local_tz_offset[3:]}"
            if local_tz_offset
            else "+00:00"
        )
        deadline_at = combined_datetime.strftime("%Y-%m-%dT%H:%M:%S") + tz_string

        data = {
            "title": self.title_input.value,
            "description": self.desc_input.value,
            "priority": self.priority_dropdown.value.lower(),
            "deadline_at": deadline_at,
        }

        self._dismiss(e.control.page)
        self.on_save(self.task_id, data)