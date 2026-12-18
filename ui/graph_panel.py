
import pygame


def draw_graphs(screen, data):
    """Menampilkan grafik posisi, kecepatan, dan percepatan terhadap waktu."""

    WIDTH, HEIGHT = screen.get_size()

    # Background overlay
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((10, 17, 30, 245))
    screen.blit(overlay, (0, 0))

    title_font = pygame.font.SysFont("Arial", 30, bold=True)
    font = pygame.font.SysFont("Arial", 17)
    small_font = pygame.font.SysFont("Arial", 13)

    white = (240, 245, 255)
    muted = (160, 175, 195)
    grid_color = (55, 70, 90)

    title = title_font.render("PHYSICS DATA ANALYSIS", True, white)
    screen.blit(title, (35, 25))

    subtitle = font.render(
        "Motion variables as a function of time",
        True, muted
    )
    screen.blit(subtitle, (37, 65))

    if len(data) < 2:
        message = font.render(
            "Run the simulation to generate graph data.",
            True, muted
        )
        screen.blit(message, (WIDTH // 2 - 180, HEIGHT // 2))
        return

    times = [row[0] for row in data]
    values = [
        [row[1] for row in data],
        [row[2] for row in data],
        [row[3] for row in data]
    ]

    graph_info = [
        ("POSITION - TIME", "Position (m)", values[0], (90, 180, 255)),
        ("VELOCITY - TIME", "Velocity (m/s)", values[1], (100, 230, 170)),
        ("ACCELERATION - TIME", "Acceleration (m/s²)", values[2], (255, 180, 90))
    ]

    margin = 30
    gap = 20
    panel_width = (WIDTH - 2 * margin - 2 * gap) // 3
    panel_y = 120
    panel_height = HEIGHT - 190

    for index, (graph_title, y_label, series, color) in enumerate(graph_info):

        panel_x = margin + index * (panel_width + gap)

        panel = pygame.Rect(
            panel_x, panel_y, panel_width, panel_height
        )

        pygame.draw.rect(
            screen, (23, 34, 51), panel, border_radius=12
        )

        heading = font.render(graph_title, True, color)
        screen.blit(heading, (panel_x + 18, panel_y + 15))

        # Plot area
        plot = pygame.Rect(
            panel_x + 55,
            panel_y + 65,
            panel_width - 80,
            panel_height - 125
        )

        # Determine graph limits
        y_min = min(series)
        y_max = max(series)

        if y_max == y_min:
            y_min -= 1
            y_max += 1
        else:
            padding = (y_max - y_min) * 0.1
            y_min -= padding
            y_max += padding

        t_min = times[0]
        t_max = times[-1]

        if t_max == t_min:
            t_max = t_min + 1

        # Grid and Y-axis labels
        for i in range(5):
            y = plot.bottom - int(i * plot.height / 4)

            pygame.draw.line(
                screen, grid_color,
                (plot.left, y), (plot.right, y), 1
            )

            value = y_min + (y_max - y_min) * i / 4

            label = small_font.render(
                f"{value:.2f}", True, muted
            )
            screen.blit(label, (panel_x + 5, y - 8))

        # X-axis
        pygame.draw.line(
            screen, white,
            (plot.left, plot.bottom),
            (plot.right, plot.bottom), 2
        )

        # X-axis labels
        for i in range(3):
            value = t_min + (t_max - t_min) * i / 2

            x = plot.left + int(i * plot.width / 2)

            label = small_font.render(
                f"{value:.1f}", True, muted
            )
            screen.blit(label, (x - 12, plot.bottom + 10))

        # Plot data
        points = []

        for t, value in zip(times, series):
            x = plot.left + int(
                (t - t_min) / (t_max - t_min) * plot.width
            )

            y = plot.bottom - int(
                (value - y_min) / (y_max - y_min) * plot.height
            )

            points.append((x, y))

        if len(points) >= 2:
            pygame.draw.lines(
                screen, color, False, points, 3
            )

        # Axis descriptions
        x_label = small_font.render("Time (s)", True, white)
        screen.blit(
            x_label,
            (plot.centerx - 25, plot.bottom + 35)
        )

        y_text = small_font.render(y_label, True, white)
        screen.blit(y_text, (panel_x + 15, panel_y + 43))

    footer = font.render(
        "Press G to return to simulation | SPACE: Pause | R: Reset",
        True, muted
    )

    screen.blit(
        footer,
        (WIDTH // 2 - footer.get_width() // 2, HEIGHT - 45)
    )
