import flet as ft

class Sidebar(ft.NavigationRail):
    def __init__(self, on_change_page):
        super().__init__()
        self.selected_index = 0
        self.label_type = ft.NavigationRailLabelType.ALL
        self.min_width = 100
        self.min_extended_width = 200
        
        self.destinations = [
            ft.NavigationRailDestination(
                icon=ft.Icons.HOME_OUTLINED,
                selected_icon=ft.Icons.HOME,
                label="Home",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.LIST_ALT_OUTLINED,
                selected_icon=ft.Icons.LIST_ALT,
                label="Tasks",
            ),
        ]
        
        self.on_change = on_change_page