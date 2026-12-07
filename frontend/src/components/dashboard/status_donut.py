import flet as ft
import flet_charts as fch
from src.utils.constants import COLOR_WHITE, COLOR_PRIMARY

class StatusDonutChart(ft.Container):
    def __init__(self, status_data, col=None):
        super().__init__(col=col)
        self.bgcolor = COLOR_WHITE
        self.padding = 20
        self.border_radius = 12
        self.height = 350
        self.shadow = ft.BoxShadow(
            blur_radius=10,
            color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )

        colors = {
            "completed": COLOR_PRIMARY,
            "active": ft.Colors.BLUE_700,
            "pending": ft.Colors.ORANGE_700,
            "overdue": ft.Colors.RED_700,
        }

        self.sections = []
        self.section_meta = []
        legend_items = []
        self.total_tasks = sum(status_data.values())
        self.hovered_index = -1

        self.center_title = ft.Text(
            str(self.total_tasks),
            font_family="Outfit-Bold",
            size=22,
            color=ft.Colors.BLACK_87,
        )
        self.center_subtitle = ft.Text(
            "Total Tasks",
            font_family="Outfit",
            size=11,
            color=ft.Colors.GREY_600,
        )

        if self.total_tasks == 0:
            self.sections.append(
                fch.PieChartSection(
                    value=1,
                    color=ft.Colors.GREY_200,
                    radius=35,
                    title="0%",
                )
            )
            legend_items.append(
                ft.Text("No tasks yet", font_family="Outfit", color="gray")
            )
        else:
            for status, count in status_data.items():
                if count > 0:
                    color = colors.get(status, ft.Colors.GREY_500)
                    percent = int((count / self.total_tasks) * 100)

                    self.section_meta.append(
                        {
                            "label": status.capitalize(),
                            "count": count,
                            "percent": percent,
                            "color": color,
                        }
                    )

                    self.sections.append(
                        fch.PieChartSection(
                            value=count,
                            color=color,
                            radius=35,
                            title=f"{percent}%",
                            title_style=ft.TextStyle(
                                color="white",
                                weight=ft.FontWeight.BOLD,
                                size=11,
                            ),
                        )
                    )
                    legend_items.append(
                        ft.Row(
                            [
                                ft.Container(
                                    width=10,
                                    height=10,
                                    bgcolor=color,
                                    border_radius=2,
                                ),
                                ft.Text(
                                    status.capitalize(),
                                    font_family="Outfit",
                                    size=12,
                                ),
                                ft.Text(
                                    str(count),
                                    font_family="Outfit-Bold",
                                    size=12,
                                    color="gray",
                                ),
                            ],
                            spacing=8,
                        )
                    )

        self.pie_chart = fch.PieChart(
            sections=self.sections,
            sections_space=2,
            center_space_radius=48,
            width=190,
            height=190,
            on_event=self.on_donut_hover,  # Nama parameter resmi di flet_charts
        )

        donut_with_center_label = ft.Stack(
            width=190,
            height=190,
            alignment=ft.Alignment.CENTER,
            controls=[
                self.pie_chart,
                ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=0,
                    controls=[
                        self.center_title,
                        self.center_subtitle,
                    ],
                ),
            ],
        )

        self.content = ft.Column(
            spacing=10,
            controls=[
                ft.Text("Status Distribution", font_family="Outfit-Bold", size=18),
                ft.Row(
                    expand=True,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        donut_with_center_label,
                        ft.Column(
                            controls=legend_items,
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=8,
                            expand=True,
                        ),
                    ],
                ),
            ],
        )

    def on_donut_hover(self, e: fch.PieChartEvent):
        if self.total_tasks == 0 or not self.section_meta:
            return

        idx = e.section_index  # Bernilai -1 jika tidak ada irisan yang disorot

        if idx == self.hovered_index:
            return

        self.hovered_index = idx

        if 0 <= idx < len(self.sections):
            meta = self.section_meta[idx]
            for i, sec in enumerate(self.sections):
                sec.radius = 42 if i == idx else 35

            self.center_title.value = f"{meta['count']} ({meta['percent']}%)"
            self.center_title.size = 17
            self.center_title.color = meta["color"]
            self.center_subtitle.value = meta["label"]
        else:
            for sec in self.sections:
                sec.radius = 35

            self.center_title.value = str(self.total_tasks)
            self.center_title.size = 22
            self.center_title.color = ft.Colors.BLACK_87
            self.center_subtitle.value = "Total Tasks"

        self.pie_chart.update()
        self.center_title.update()
        self.center_subtitle.update()
