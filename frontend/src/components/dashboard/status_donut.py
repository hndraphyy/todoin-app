import flet as ft
import flet_charts as fch
from src.utils.constants import COLOR_WHITE

class StatusDonutChart(ft.Container):
    def __init__(self, status_data, col=None):
        super().__init__(col=col)
        self.bgcolor = COLOR_WHITE
        self.padding = 20
        self.border_radius = 12
        self.height = 350
        self.shadow = ft.BoxShadow(blur_radius=10, color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK), offset=ft.Offset(0, 4))

        colors = {"completed": ft.Colors.GREEN_500, "active": ft.Colors.BLUE_500, "pending": ft.Colors.ORANGE_500, "overdue": ft.Colors.RED_500}
        sections, legend_items = [], []
        total_tasks = sum(status_data.values())

        if total_tasks == 0:
            sections.append(fch.PieChartSection(value=1, color=ft.Colors.GREY_200, radius=35, title="0%"))
            legend_items.append(ft.Text("No tasks yet", font_family="Outfit", color="gray"))
        else:
            for status, count in status_data.items():
                if count > 0:
                    color = colors.get(status, ft.Colors.GREY_500)
                    sections.append(fch.PieChartSection(value=count, color=color, radius=35, title=f"{int((count/total_tasks)*100)}%", title_style=ft.TextStyle(color="white", weight=ft.FontWeight.BOLD, size=11)))
                    legend_items.append(ft.Row([ft.Container(width=10, height=10, bgcolor=color, border_radius=2), ft.Text(status.capitalize(), font_family="Outfit", size=12), ft.Text(str(count), font_family="Outfit-Bold", size=12, color="gray")], spacing=8))

        self.content = ft.Column(spacing=10, controls=[
            ft.Text("Status Distribution", font_family="Outfit-Bold", size=18),
            ft.Row(expand=True, vertical_alignment=ft.CrossAxisAlignment.CENTER, controls=[
                fch.PieChart(sections=sections, sections_space=2, center_space_radius=45, width=160, height=160),
                ft.Column(controls=legend_items, alignment=ft.MainAxisAlignment.CENTER, spacing=8, expand=True)
            ])
        ])