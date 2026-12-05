import flet as ft
from src.components.task_item import TaskItem
from src.services.api_client import get_tasks

class TaskListArea(ft.Container):
    def __init__(self, on_edit, on_delete): # Terima callback
        super().__init__()
        self.expand = True
        self.on_edit = on_edit
        self.on_delete = on_delete
        
        self.list_views = [ft.ListView(expand=True, spacing=10, padding=ft.Padding.only(top=10)) for _ in range(4)]
        self.tabs = ft.Tabs(
            selected_index=0, animation_duration=300, length=4, expand=True,
            content=ft.Column(expand=True, controls=[
                ft.TabBar(tabs=[ft.Tab(label="Active"), ft.Tab(label="Completed"), ft.Tab(label="Pending"), ft.Tab(label="Overdue")]),
                ft.TabBarView(expand=True, controls=self.list_views)
            ])
        )
        self.content = self.tabs
        self.load_data(update_ui=False)

    def load_data(self, update_ui=True):
        tasks = get_tasks()
        for lv in self.list_views: lv.controls.clear()
            
        for task in tasks:
            status = task.get("status", "active").lower()
            # Masukkan callback on_edit dan on_delete ke dalam TaskItem
            item = TaskItem(task, self.on_edit, self.on_delete) 
            
            if status == "active": self.list_views[0].controls.append(item)
            elif status == "completed": self.list_views[1].controls.append(item)
            elif status == "pending": self.list_views[2].controls.append(item)
            elif status == "overdue": self.list_views[3].controls.append(item)
            else: self.list_views[0].controls.append(item)
                
        if update_ui:
            for lv in self.list_views: lv.update()