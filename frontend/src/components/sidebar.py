import flet as ft

BG_TOP = "#2D8C64"      # linear bg (atas)
BG_BOTTOM = "#1B4D3E"   # linear bg (bawah)
ACTIVE_BG = "#FFFFFF"
ACTIVE_TEXT = "#2D8C64"
INACTIVE_TEXT = "#FFFFFF"
RED_COLOR = "#FF4B4B" 

class NavItem(ft.Container):
    def __init__(self, icon, text, index, on_click, is_active=False, exit_style=False):
        super().__init__()
        self.index = index
        self.on_click = on_click
        self.border_radius = 9
        self.padding = ft.Padding.symmetric(horizontal=10, vertical=10) 
        self.animate = ft.Animation(300, ft.AnimationCurve.EASE_OUT)
        
        if exit_style:
            self.bgcolor = RED_COLOR
            self.border = ft.Border.all(1, RED_COLOR)
            text_color = INACTIVE_TEXT
        else:
            self.bgcolor = ACTIVE_BG if is_active else ft.Colors.TRANSPARENT
            text_color = ACTIVE_TEXT if is_active else INACTIVE_TEXT
            self.on_hover = self.hover_effect
        
        self.icon_control = ft.Icon(icon, color=text_color, size=30)
        self.text_control = ft.Text(text, color=text_color, font_family="Outfit-SemiBold", size=18)
        
        self.content = ft.Row(
            [self.icon_control, self.text_control],
            spacing=10,
            alignment=ft.MainAxisAlignment.START
        )

    def hover_effect(self, e):
        if self.bgcolor == ft.Colors.TRANSPARENT:
            self.bgcolor = "#FFFFFF20" if e.data == "true" else ft.Colors.TRANSPARENT
            self.update()

class ModernSidebar(ft.Container):
    def __init__(self, on_change_page, on_exit_app):
        super().__init__()

        self.gradient = ft.LinearGradient(
            begin=ft.Alignment.TOP_CENTER,
            end=ft.Alignment.BOTTOM_CENTER,
            colors=[BG_TOP, BG_BOTTOM]
        )

        self.padding = ft.Padding.symmetric(horizontal=20 ,vertical=40)
        self.width = 300
        
        self.on_change_page = on_change_page
        self.on_exit_app = on_exit_app

        self.brand_logo = ft.Image(
            src="assets/images/logoBrand.png",
            width=190,
            height=130,
            fit=ft.BoxFit.CONTAIN
        )
        
        self.brand_section = ft.Container(
            content=ft.Row(
                [self.brand_logo],
                spacing=1,
                alignment=ft.MainAxisAlignment.START
            ),
            margin=ft.Margin.only(bottom=20)
        )
        
        self.menu_data = [(ft.Icons.DASHBOARD_OUTLINED, "Dashboard"), (ft.Icons.LIST, "Tasks List")]
        self.nav_items = []
        
        for i, (icon, text) in enumerate(self.menu_data):
            item = NavItem(icon=icon, text=text, index=i, on_click=self.change_page, is_active=(i == 0))
            self.nav_items.append(item)

        self.btn_exit = NavItem(
            icon=ft.Icons.EXIT_TO_APP, 
            text="Exit App", 
            index=99,
            on_click=lambda e: self.on_exit_app(), 
            exit_style=True
        )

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
            item.icon_control.color = INACTIVE_TEXT
            item.text_control.color = INACTIVE_TEXT
            item.update()
        
        e.control.bgcolor = ACTIVE_BG
        e.control.icon_control.color = ACTIVE_TEXT
        e.control.text_control.color = ACTIVE_TEXT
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