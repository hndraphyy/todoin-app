import flet as ft
from src.utils.constants import HEIGHT_INPUT
from src.utils.theme import ThemeManager
from src.utils.localization import L10n
from src.components.task_filter import TaskFilterBar
from src.components.task_list import TaskListArea
from src.services.api_client import create_task, update_task

from src.components.modals.task_form import TaskModal
from src.components.modals.task_detail import TaskDetailModal
from src.components.modals.delete_confirm import DeleteConfirmModal


class TaskView(ft.Container):
    def __init__(self):
        super().__init__()
        self.expand = True
        self.padding = 10

        accent = ThemeManager.get_color("primary")

        self.header = ft.Row(
            [
                ft.Text(
                    L10n.get("task_view", "title"),
                    size=30,
                    font_family="Outfit-Bold",
                    color=ThemeManager.get_color("text_main"),
                ),
                ft.Button(
                    L10n.get("task_view", "add_btn"),
                    icon=ft.Icons.ADD,
                    bgcolor=accent,
                    color="white",
                    height=HEIGHT_INPUT,
                    on_click=self.open_add_modal,
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=9),
                        side=ft.BorderSide(width=0, color="transparent"),
                        elevation=2,
                        shadow_color=ft.Colors.BLACK_26,
                    ),
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        )
        self.header.margin = ft.Margin.only(bottom=30)

        self.filter_bar = TaskFilterBar(on_filter_change=self.handle_filter)

        self.list_area = TaskListArea(
            on_edit=self.open_edit_modal,
            on_delete=self.open_delete_modal,
            on_detail=self.open_detail_modal,
            on_status_change=self.handle_status_change,
        )

        self.content = ft.Column(
            controls=[
                self.header,
                self.filter_bar,
                ft.Divider(height=2, color="transparent"),
                self.list_area,
            ],
            expand=True,
        )

    def _open_dialog(self, page: ft.Page | None, dialog: ft.AlertDialog):
        target_page = page or self.page
        if not target_page:
            return
        if hasattr(target_page, "show_dialog"):
            target_page.show_dialog(dialog)
        else:
            target_page.overlay.append(dialog)
            dialog.open = True
            target_page.update()

    def handle_filter(self, search, priority, date):
        self.list_area.load_data(search=search, priority=priority, date=date)

    def handle_status_change(self, task_data, new_status):
        data = {"status": new_status}
        success = update_task(task_data["id"], data)
        if success:
            self.list_area.load_data()

    def open_add_modal(self, e):
        modal = TaskModal(on_save=self.handle_save_task)
        self._open_dialog(e.control.page, modal)

    def open_edit_modal(self, task_data):
        modal = TaskModal(on_save=self.handle_save_task, task_data=task_data)
        self._open_dialog(self.page, modal)

    def open_detail_modal(self, task_data):
        modal = TaskDetailModal(task_data=task_data)
        self._open_dialog(self.page, modal)

    def open_delete_modal(self, task_data):
        modal = DeleteConfirmModal(
            task_data=task_data, on_success_delete=self.list_area.load_data
        )
        self._open_dialog(self.page, modal)

    def handle_save_task(self, task_id, data):
        if task_id:
            success = update_task(task_id, data)
        else:
            success = create_task(data)

        if success:
            self.list_area.load_data()