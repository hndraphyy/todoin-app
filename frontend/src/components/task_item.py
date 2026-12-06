import flet as ft
from datetime import datetime
from src.utils.constants import COLOR_WHITE, COLOR_PRIMARY

class TaskItem(ft.Container):
    def __init__(self, task_data, on_edit, on_delete): 
        super().__init__()
        self.task_data = task_data
        self.padding = 15
        self.border_radius = 10
        self.bgcolor = COLOR_WHITE 
        self.shadow = ft.BoxShadow(
            spread_radius=0,
            blur_radius=10,
            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )
        self.margin = ft.Margin.only(bottom=10)
        
        # --- FORMAT DATA ---
        priority_color = {
            "high": ft.Colors.RED_400,
            "medium": ft.Colors.ORANGE_400,
            "low": ft.Colors.GREEN_400
        }.get(task_data.get("priority", "low").lower(), ft.Colors.GREY_400)

        raw_deadline = task_data.get("deadline_at", "")
        formatted_deadline = "No Deadline"
        bulan_indo = {
            "Jan": "Jan", "Feb": "Feb", "Mar": "Mar", "Apr": "Apr", 
            "May": "Mei", "Jun": "Jun", "Jul": "Jul", "Aug": "Agu", 
            "Sep": "Sep", "Oct": "Okt", "Nov": "Nov", "Dec": "Des"
        }

        if raw_deadline and not raw_deadline.startswith("0001"):
            try:
                if raw_deadline.endswith("Z"): 
                    raw_deadline = raw_deadline[:-1] + "+00:00"
                dt = datetime.fromisoformat(raw_deadline).astimezone()
                day = dt.strftime("%d")
                month_en = dt.strftime("%b")
                year = dt.strftime("%Y")
                time = dt.strftime("%H:%M")
                month_id = bulan_indo.get(month_en, month_en)
                formatted_deadline = f"{day} {month_id} {year}, {time}"
            except Exception:
                pass

        # --- SUSUNAN UI ---
        self.content = ft.Row(
            controls=[
                # Label Prioritas
                ft.Container(
                    content=ft.Text(task_data.get("priority", "").upper(), color="white", size=10, font_family="Outfit-Bold"),
                    bgcolor=priority_color, 
                    padding=ft.Padding.symmetric(horizontal=10, vertical=5), 
                    border_radius=20
                ),
                # Judul & Deskripsi
                ft.Column([
                    ft.Text(task_data.get("title", ""), font_family="Outfit-SemiBold", size=16),
                    ft.Text(task_data.get("description", ""), font_family="Outfit", size=12, color="gray"),
                    ft.Text(f"Deadline: {formatted_deadline}", font_family="Outfit", size=12, color="blue"),
                ], expand=True, spacing=2),
                # Checkbox
                ft.Checkbox(label="", value=(task_data.get("status") == "completed")),
                # Hold
                ft.IconButton(
                    icon=ft.Icons.PAUSE_CIRCLE_OUTLINE,
                    icon_color=ft.Colors.ORANGE_400,
                    icon_size=24,
                    tooltip="Hold Task",
                    on_click=lambda e: print(f"Task {task_data['id']} di-hold")
                ),
                
                # TOMBOL TITIK TIGA (POPUP MENU)
                ft.PopupMenuButton(
                    icon=ft.Icons.MORE_VERT,
                    icon_color=ft.Colors.GREY_700,
                    bgcolor=ft.Colors.WHITE,
                    items=[
                        ft.PopupMenuItem(
                            content=ft.Row([ft.Icon(ft.Icons.INFO_OUTLINE, color=ft.Colors.BLACK_87), ft.Text("Detail")]),
                            on_click=lambda e: self.show_detail(e)
                        ),
                        ft.PopupMenuItem(
                            content=ft.Row([ft.Icon(ft.Icons.EDIT_SQUARE, color=ft.Colors.BLACK_87), ft.Text("Edit")]),
                            on_click=lambda e: on_edit(task_data)
                        ),
                        ft.PopupMenuItem(
                            content=ft.Row([ft.Icon(ft.Icons.DELETE_FOREVER_OUTLINED, color=ft.Colors.BLACK_87), ft.Text("Hapus")]),
                            on_click=lambda e: on_delete(task_data)
                        ),
                    ]
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )

    # --- FUNGSI UNTUK MENAMPILKAN DETAIL ---
    def show_detail(self, e):
        # Ambil data mentah
        title = self.task_data.get("title", "")
        desc = self.task_data.get("description", "-")
        priority = self.task_data.get("priority", "").upper()
        status = self.task_data.get("status", "").capitalize()
        
        # Format deadline (gunakan format yang sama seperti di atas)
        raw_deadline = self.task_data.get("deadline_at", "")
        deadline_str = "No Deadline"
        if raw_deadline and not raw_deadline.startswith("0001"):
            try:
                if raw_deadline.endswith("Z"): raw_deadline = raw_deadline[:-1] + "+00:00"
                dt = datetime.fromisoformat(raw_deadline).astimezone()
                deadline_str = dt.strftime("%d %B %Y, %H:%M")
            except: pass

        # Buat Modal Detail
        detail_dialog = ft.AlertDialog(
            title=ft.Text("Task Details", font_family="Outfit-Bold"),
            content=ft.Container(
                width=400,
                content=ft.Column([
                    ft.Text("Title", size=12, color="gray"),
                    ft.Text(title, font_family="Outfit-SemiBold", size=16),
                    ft.Divider(height=10, color="transparent"),
                    
                    ft.Text("Description", size=12, color="gray"),
                    ft.Text(desc, font_family="Outfit", size=14),
                    ft.Divider(height=10, color="transparent"),
                    
                    ft.Row([
                        ft.Column([
                            ft.Text("Priority", size=12, color="gray"),
                            ft.Text(priority, font_family="Outfit-Bold", color=COLOR_PRIMARY),
                        ]),
                        ft.Column([
                            ft.Text("Status", size=12, color="gray"),
                            ft.Text(status, font_family="Outfit-Bold"),
                        ]),
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Divider(height=10, color="transparent"),

                    ft.Text("Deadline", size=12, color="gray"),
                    ft.Text(deadline_str, font_family="Outfit", color="blue"),
                ], tight=True)
            ),
            actions=[
                ft.TextButton("Close", on_click=lambda e: self.close_dialog(e))
            ]
        )
        
        # Tampilkan dialog
        e.control.page.overlay.append(detail_dialog)
        detail_dialog.open = True
        e.control.page.update()

    def close_dialog(self, e):
        # Menutup dialog dengan menghapus dari overlay (mencegah bug menumpuk)
        for control in e.control.page.overlay:
            if isinstance(control, ft.AlertDialog):
                control.open = False
        e.control.page.update()