
import pygame
from physics import HorizontalMotion


SURFACE_COLORS = {
    "mud": (190, 130, 90),
    "dirt": (100, 190, 130),
    "snow": (120, 190, 255)
}


def calculate_surface_comparison(
    config, ground_resistance, fps, duration=15
):
    """Simulasikan gerak pada setiap permukaan."""

    dt = 1.0 / fps
    comparison_data = {}

    for surface, resistance in ground_resistance.items():

        simulation = HorizontalMotion(
            mass=config["mass"],
            force=config["force"],
            cr=resistance,
            rho=config["air_density"],
            cd=config["drag_coefficient"],
            area=config["frontal_area"]
        )

        samples = [(simulation.time, simulation.velocity)]

        while simulation.time < duration:
            simulation.update(dt)

            samples.append((
                simulation.time,
                simulation.velocity
            ))

        comparison_data[surface] = {
            "samples": samples,
            "resistance": resistance,
            "final_position": simulation.position,
            "final_velocity": simulation.velocity,
            "final_acceleration": simulation.acceleration
        }

    return comparison_data


def draw_surface_comparison(screen, comparison_data):
    """Gambar grafik dan tabel analisis permukaan."""

    width, height = screen.get_size()

    # Opaque background
    screen.fill((10, 17, 30))

    title_font = pygame.font.SysFont(
        "Arial", 29, bold=True
    )
    font = pygame.font.SysFont("Arial", 17)
    small_font = pygame.font.SysFont("Arial", 14)

    white = (240, 245, 255)
    muted = (165, 180, 200)
    grid_color = (55, 70, 90)

    def draw_text(text, x, y, color=white, selected_font=font):
        rendered = selected_font.render(
            str(text), True, color
        )
        screen.blit(rendered, (x, y))

    draw_text(
        "SURFACE COMPARISON",
        35, 25, white, title_font
    )

    draw_text(
        "Velocity versus time under different surface resistance",
        37, 65, muted
    )

    if not comparison_data:
        draw_text(
            "No comparison data available.",
            width // 2 - 120,
            height // 2
        )
        return

    # ======================================
    # GRAPH DATA
    # ======================================

    all_times = [
        t
        for result in comparison_data.values()
        for t, v in result["samples"]
    ]

    all_velocities = [
        v
        for result in comparison_data.values()
        for t, v in result["samples"]
    ]

    t_min = min(all_times)
    t_max = max(all_times)

    v_min = min(0.0, min(all_velocities))
    v_max = max(all_velocities)

    if t_max == t_min:
        t_max = t_min + 1

    if v_max == v_min:
        v_max = v_min + 1

    v_max *= 1.1

    plot = pygame.Rect(
        105, 145,
        width - 170,
        height - 390
    )

    # ======================================
    # GRID
    # ======================================

    for i in range(5):

        y = plot.bottom - int(
            i * plot.height / 4
        )

        pygame.draw.line(
            screen, grid_color,
            (plot.left, y),
            (plot.right, y), 1
        )

        value = v_min + (
            (v_max - v_min) * i / 4
        )

        draw_text(
            f"{value:.2f}",
            45, y - 8, muted, small_font
        )

        x = plot.left + int(
            i * plot.width / 4
        )

        time_value = t_min + (
            (t_max - t_min) * i / 4
        )

        pygame.draw.line(
            screen, grid_color,
            (x, plot.top),
            (x, plot.bottom), 1
        )

        draw_text(
            f"{time_value:.1f}",
            x - 12,
            plot.bottom + 10,
            muted,
            small_font
        )

    pygame.draw.rect(
        screen, white, plot, 2
    )

    # ======================================
    # DRAW CURVES AND LEGEND
    # ======================================

    legend_x = 120

    for surface, result in comparison_data.items():

        samples = result["samples"]

        color = SURFACE_COLORS.get(
            surface, (230, 230, 230)
        )

        points = []

        for t, velocity in samples:

            x = plot.left + int(
                (t - t_min) /
                (t_max - t_min) *
                plot.width
            )

            y = plot.bottom - int(
                (velocity - v_min) /
                (v_max - v_min) *
                plot.height
            )

            points.append((x, y))

        if len(points) >= 2:
            pygame.draw.lines(
                screen, color,
                False, points, 3
            )

        pygame.draw.line(
            screen, color,
            (legend_x, 112),
            (legend_x + 25, 112), 4
        )

        draw_text(
            surface.capitalize(),
            legend_x + 33, 101
        )

        legend_x += 180

    draw_text(
        "Velocity (m/s)",
        35, 125, white, small_font
    )

    draw_text(
        "Time (s)",
        plot.centerx - 30,
        plot.bottom + 35,
        white, small_font
    )

    # ======================================
    # QUANTITATIVE ANALYSIS
    # ======================================

    fastest_velocity = max(
        result["final_velocity"]
        for result in comparison_data.values()
    )

    # Table background
    table_rect = pygame.Rect(
        35, height - 165,
        width - 70, 125
    )

    pygame.draw.rect(
        screen, (23, 34, 51),
        table_rect, border_radius=10
    )

    draw_text(
        "QUANTITATIVE ANALYSIS",
        55, height - 153,
        white, font
    )

    headers = [
        ("Surface", 60),
        ("Resistance", 250),
        ("Final Position (m)", 420),
        ("Final Velocity (m/s)", 630),
        ("Final Acceleration (m/s²)", 850),
        ("Velocity Difference (%)", 1100)
    ]

    for label, x in headers:
        draw_text(
            label, x, height - 123,
            muted, small_font
        )

    pygame.draw.line(
        screen, grid_color,
        (55, height - 100),
        (width - 55, height - 100), 1
    )

    # Results
    row_y = height - 92

    for surface, result in comparison_data.items():

        color = SURFACE_COLORS.get(
            surface, white
        )

        velocity = result["final_velocity"]

        if fastest_velocity > 0:
            difference = (
                (fastest_velocity - velocity)
                / fastest_velocity
                * 100
            )
        else:
            difference = 0.0

        draw_text(
            surface.capitalize(),
            60, row_y, color, small_font
        )

        draw_text(
            f'{result["resistance"]:.3f}',
            250, row_y, white, small_font
        )

        draw_text(
            f'{result["final_position"]:.3f}',
            420, row_y, white, small_font
        )

        draw_text(
            f'{velocity:.3f}',
            630, row_y, white, small_font
        )

        draw_text(
            f'{result["final_acceleration"]:.3f}',
            850, row_y, white, small_font
        )

        draw_text(
            f"{difference:.2f}%",
            1100, row_y, white, small_font
        )

        row_y += 22

    footer = "Press C to return to simulation"

    footer_surface = font.render(
        footer, True, muted
    )

    screen.blit(
        footer_surface,
        (
            width // 2 - footer_surface.get_width() // 2,
            height - 28
        )
    )
