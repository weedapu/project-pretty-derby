
import pygame
import sys
import os
import csv

from physics import HorizontalMotion
from settings import *

# ==========================================
# 1. INITIALIZATION
# ==========================================

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Uma Physics Simulation - Stage 1")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 20)
title_font = pygame.font.SysFont("Arial", 28, bold=True)

# ==========================================
# 2. PHYSICS MODEL
# ==========================================

simulation = HorizontalMotion(
    mass=MASS,
    force=FORCE,
    initial_position=INITIAL_POSITION,
    initial_velocity=INITIAL_VELOCITY
)

running = True
paused = True

# Data recording
simulation_data = []

# ==========================================
# 3. TEXT FUNCTION
# ==========================================

def draw_text(text, x, y, color=TEXT_COLOR):

    rendered = font.render(text, True, color)
    screen.blit(rendered, (x, y))


# ==========================================
# 4. EXPORT DATA
# ==========================================

def export_data():

    os.makedirs("data", exist_ok=True)

    filename = "data/simulation_data.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Time (s)",
            "Position (m)",
            "Velocity (m/s)",
            "Acceleration (m/s^2)"
        ])

        writer.writerows(simulation_data)

    print(f"Data exported to {filename}")


# ==========================================
# 5. MAIN LOOP
# ==========================================

while running:

    dt = clock.tick(FPS) / 1000.0

    # --------------------------------------
    # EVENT HANDLING
    # --------------------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                paused = not paused

            elif event.key == pygame.K_r:

                simulation.reset()
                simulation_data.clear()
                paused = True

            elif event.key == pygame.K_s:

                export_data()

    # --------------------------------------
    # PHYSICS UPDATE
    # --------------------------------------

    if not paused:

        simulation.update(dt)

        simulation_data.append([
            simulation.time,
            simulation.position,
            simulation.velocity,
            simulation.acceleration
        ])

    # --------------------------------------
    # SCREEN
    # --------------------------------------

    screen.fill(BACKGROUND_COLOR)

    # Title
    title = title_font.render(
        "HORIZONTAL MOTION SIMULATION",
        True,
        TEXT_COLOR
    )

    screen.blit(title, (30, 25))

    # --------------------------------------
    # COORDINATE SYSTEM
    # --------------------------------------

    pygame.draw.line(
        screen,
        (70, 70, 70),
        (0, GROUND_Y),
        (WIDTH, GROUND_Y),
        3
    )

    # --------------------------------------
    # OBJECT POSITION
    # --------------------------------------

    # Camera follows the object
    camera_x = simulation.position

    screen_x = (
        100 + int(
            (simulation.position - camera_x) * SCALE
        )
    )

    pygame.draw.circle(
        screen,
        OBJECT_COLOR,
        (screen_x, GROUND_Y - 25),
        25
    )

    # --------------------------------------
    # PHYSICS INFORMATION
    # --------------------------------------

    pygame.draw.rect(
        screen,
        (255, 255, 255),
        (30, 90, 390, 260),
        border_radius=10
    )

    pygame.draw.rect(
        screen,
        (180, 190, 200),
        (30, 90, 390, 260),
        2,
        border_radius=10
    )

    draw_text("PHYSICS PARAMETERS", 50, 110)

    draw_text(f"Mass          : {simulation.mass:.2f} kg", 50, 150)
    draw_text(f"Force         : {simulation.force:.2f} N", 50, 185)
    draw_text(f"Acceleration  : {simulation.acceleration:.3f} m/s^2", 50, 220)
    draw_text(f"Velocity      : {simulation.velocity:.3f} m/s", 50, 255)
    draw_text(f"Position      : {simulation.position:.3f} m", 50, 290)

    # --------------------------------------
    # TIME INFORMATION
    # --------------------------------------

    draw_text(
        f"Simulation Time: {simulation.time:.2f} s",
        700,
        120
    )

    status = "PAUSED" if paused else "RUNNING"

    draw_text(
        f"STATUS: {status}",
        700,
        160,
        (200, 50, 50) if paused else (30, 140, 70)
    )

    # --------------------------------------
    # CONTROLS
    # --------------------------------------

    draw_text("CONTROLS", 700, 250)
    draw_text("SPACE : Start / Pause", 700, 290)
    draw_text("R     : Reset", 700, 325)
    draw_text("S     : Export CSV", 700, 360)

    # --------------------------------------
    # UPDATE DISPLAY
    # --------------------------------------

    pygame.display.flip()


# ==========================================
# 6. EXIT
# ==========================================

pygame.quit()
sys.exit()
