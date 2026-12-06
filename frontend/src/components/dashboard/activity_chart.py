import flet as ft
import flet_charts as fch
from src.utils.constants import COLOR_WHITE, COLOR_PRIMARY


class ActivityChart(ft.Container):
    def __init__(self, chart_data):
        super().__init__()
        self.expand = 2
        self.height = 350
        self.bgcolor = COLOR_WHITE
        self.padding = 20
        self.border_radius = 12
        self.shadow = ft.BoxShadow(
            blur_radius=10,
            color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
            offset=ft.Offset(0, 4),
        )

        points = []
        x_labels = []
        max_val = 5

        for i, item in enumerate(chart_data):
            count = item.get("completed", 0)
            if count > max_val:
                max_val = count

            points.append(
                fch.LineChartDataPoint(
                    x=i,
                    y=count,
                    tooltip=fch.LineChartDataPointTooltip(
                        text=f"{count} Completed",
                        text_style=ft.TextStyle(
                            color=ft.Colors.WHITE,
                            weight=ft.FontWeight.BOLD,
                            size=12,
                        ),
                    ),
                    selected_point=fch.ChartCirclePoint(
                        color=COLOR_PRIMARY,
                        radius=6,
                        stroke_color=ft.Colors.WHITE,
                        stroke_width=2,
                    ),
                )
            )

            month_str = item.get("month", "")[:3]
            x_labels.append(
                fch.ChartAxisLabel(
                    value=i,
                    label=ft.Container(
                        padding=ft.Padding.only(top=10),
                        content=ft.Text(
                            month_str,
                            size=12,
                            font_family="Outfit",
                            color=ft.Colors.GREY_700,
                        ),
                    ),
                )
            )

        if not points:
            points = [fch.LineChartDataPoint(x=0, y=0, tooltip="0 Completed")]
            x_labels = [fch.ChartAxisLabel(value=0, label=ft.Text("-"))]

        step_y = max(1, int(max_val / 4))
        y_labels = [
            fch.ChartAxisLabel(
                value=val,
                label=ft.Container(
                    padding=ft.Padding.only(right=10),
                    alignment=ft.Alignment.CENTER_RIGHT,
                    content=ft.Text(
                        str(val),
                        size=12,
                        font_family="Outfit",
                        color=ft.Colors.GREY_700,
                    ),
                ),
            )
            for val in range(0, max_val + 2, step_y)
        ]

        self.content = ft.Column(
            spacing=16,
            controls=[
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(
                            ft.Icons.SHOW_CHART,
                            color=COLOR_PRIMARY,
                            size=22,
                        ),
                        ft.Text(
                            "1 Year Activity (Completed Tasks)",
                            font_family="Outfit-Bold",
                            size=18,
                        ),
                    ],
                ),
                fch.LineChart(
                    expand=True,
                    interactive=True,
                    min_y=0,
                    max_y=max_val + 1,
                    point_line_start=0,
                    point_line_end=max_val + 1,
                    tooltip=fch.LineChartTooltip(
                        bgcolor=ft.Colors.BLUE_GREY_900,
                        border_radius=8,
                        padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                        fit_inside_horizontally=True,
                        fit_inside_vertically=True,
                    ),
                    data_series=[
                        fch.LineChartData(
                            points=points,
                            curved=True,
                            curve_smoothness=0.25,
                            prevent_curve_over_shooting=True,
                            stroke_width=2,
                            rounded_stroke_cap=True,
                            color=COLOR_PRIMARY,
                            point=fch.ChartCirclePoint(
                                color=ft.Colors.WHITE,
                                radius=4.5,
                                stroke_color=COLOR_PRIMARY,
                                stroke_width=1.5,
                            ),
                            selected_below_line=fch.ChartPointLine(
                                color=ft.Colors.with_opacity(0.6, COLOR_PRIMARY),
                                width=2,
                            ),
                            below_line_gradient=ft.LinearGradient(
                                begin=ft.Alignment.TOP_CENTER,
                                end=ft.Alignment.BOTTOM_CENTER,
                                colors=[
                                    ft.Colors.with_opacity(0.35, COLOR_PRIMARY),
                                    ft.Colors.with_opacity(0.02, COLOR_PRIMARY),
                                ],
                            ),
                        )
                    ],
                    vertical_grid_lines=fch.ChartGridLines(
                        interval=1,
                        color=ft.Colors.TRANSPARENT,
                    ),
                    horizontal_grid_lines=fch.ChartGridLines(
                        interval=step_y,
                        color=ft.Colors.TRANSPARENT,
                    ),
                    bottom_axis=fch.ChartAxis(labels=x_labels, label_size=32),
                    left_axis=fch.ChartAxis(labels=y_labels, label_size=34),
                    border=ft.Border.all(0, ft.Colors.TRANSPARENT),
                ),
            ],
        )
