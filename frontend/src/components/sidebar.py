import flet as ft

BG_COLOR = "#2D8C64"
ACTIVE_BG = "#FFFFFF"
ACTIVE_TEXT = "#2D8C64"
INACTIVE_TEXT = "#FFFFFF"

class NavItem(ft.Container):
    def __init__(self, icon, text, index, on_click, is_active=False):
        super().__init__()
        self.index = index
        self.on_click = on_click
        self.border_radius = 9
        self.padding = ft.Padding.symmetric(horizontal=10, vertical=10) 
        self.bgcolor = ACTIVE_BG if is_active else ft.Colors.TRANSPARENT
        self.animate = ft.Animation(300, ft.AnimationCurve.EASE_OUT)
        
        text_color = ACTIVE_TEXT if is_active else INACTIVE_TEXT
        
        self.icon_control = ft.Icon(icon, color=text_color, size=30)
        
        # Gunakan Outfit-SemiBold, bukan weight=W_600
        self.text_control = ft.Text(text, color=text_color, font_family="Outfit-SemiBold", size=18)
        
        self.content = ft.Row(
            [self.icon_control, self.text_control],
            spacing=10,
            alignment=ft.MainAxisAlignment.START
        )
        self.on_hover = self.hover_effect

    def hover_effect(self, e):
        if self.bgcolor == ft.Colors.TRANSPARENT:
            self.bgcolor = "#FFFFFF20" if e.data == "true" else ft.Colors.TRANSPARENT
            self.update()

class ModernSidebar(ft.Container):
    def __init__(self, on_change_page):
        super().__init__()
        self.bgcolor = BG_COLOR
        self.padding = 20
        self.width = 300
        
        self.on_change_page = on_change_page
        self.menu_data = [(ft.Icons.DASHBOARD_OUTLINED, "Overview"), (ft.Icons.LIST_ALT, "Tasks")]
        
        self.nav_items = []
        for i, (icon, text) in enumerate(self.menu_data):
            item = NavItem(icon=icon, text=text, index=i, on_click=self.change_page, is_active=(i == 0))
            self.nav_items.append(item)

        # Hapus double self.content. Cukup satu ini saja.
        self.content = ft.Column(
            self.nav_items,
            spacing=10,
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

    # FIX: Fungsi ini sekarang sejajar dengan change_page, bukan di dalamnya
    def set_responsive(self, is_expanded):
        self.width = 300 if is_expanded else 80
        
        for item in self.nav_items:
            item.text_control.visible = is_expanded
            item.update()