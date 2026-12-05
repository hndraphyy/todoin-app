import flet as ft
from src.utils.constants import COLOR_BG_TOP, COLOR_BG_BOTTOM, COLOR_PRIMARY, COLOR_WHITE
from src.components.sidebar.nav_item import NavItem

class ModernSidebar(ft.Container):
    def __init__(self, on_change_page, on_exit_app):
        super().__init__()

        self.gradient = ft.LinearGradient(
            begin=ft.Alignment.TOP_CENTER,
            end=ft.Alignment.BOTTOM_CENTER,
            colors=[COLOR_BG_TOP, COLOR_BG_BOTTOM]
        )

        self.padding = ft.Padding.symmetric(horizontal=20, vertical=40)
        self.width = 300
        
        self.on_change_page = on_change_page
        self.on_exit_app = on_exit_app

        # Brand Logo
        self.brand_logo = ft.Image(
            src="assets/images/logoBrand.png",
            width=190,
            height=130,
            fit=ft.BoxFit.CONTAIN
        )
        self.brand_section = ft.Container(
            content=ft.Row([self.brand_logo], spacing=1, alignment=ft.MainAxisAlignment.START),
            margin=ft.Margin.only(bottom=20)
        )
        
        # Menu Navigasi
        self.menu_data = [(ft.Icons.DASHBOARD_OUTLINED, "Dashboard"), (ft.Icons.LIST, "Tasks List")]
        self.nav_items = []
        
        for i, (icon, text) in enumerate(self.menu_data):
            item = NavItem(icon=icon, text=text, index=i, on_click=self.change_page, is_active=(i == 0))
            self.nav_items.append(item)

        # Tombol Exit
        self.btn_exit = NavItem(
            icon=ft.Icons.EXIT_TO_APP, 
            text="Exit App", 
            index=99,
            on_click=lambda e: self.on_exit_app(), 
            exit_style=True
        )

        # Susun Layout Sidebar
        self.content = ft.Column(
            controls=[
                self.brand_section,
                ft.Column(self.nav_items, spacing=10),
                ft.Container(expand=True), 
                self.btn_exit
            ],
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH
        )

    def change_page(self, e):
        for item in self.nav_items:
            item.bgcolor = ft.Colors.TRANSPARENT
            item.icon_control.color = COLOR_WHITE
            item.text_control.color = COLOR_WHITE
            item.update()
        
        # Warnai item yang diklik
        e.control.bgcolor = COLOR_WHITE
        e.control.icon_control.color = COLOR_PRIMARY
        e.control.text_control.color = COLOR_PRIMARY
        e.control.update()
        
        self.on_change_page(e.control.index)

    def set_responsive(self, is_expanded):
        self.width = 300 if is_expanded else 80
        
        for item in self.nav_items:
            item.text_control.visible = is_expanded
            item.update()
        
        self.btn_exit.text_control.visible = is_expanded
        self.btn_exit.update()

        self.brand_section.content.alignment = ft.MainAxisAlignment.CENTER
        self.brand_section.update()