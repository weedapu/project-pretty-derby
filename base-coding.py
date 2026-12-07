import pygame
import sys
import os
import csv

from physics import HorizontalMotion
from settings import *
from chara import HorseCharacter

# ==========================================
# 1. INITIALIZATION
# ==========================================

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Project Pretty Derby - Stage 1")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 20)
title_font = pygame.font.SysFont("Arial", 28, bold=True)

# ==========================================
# LOAD ASSETS
# ==========================================

ASSET_FOLDER = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets",
    "horse-sheets"
)
horse = HorseCharacter(ASSET_FOLDER)

background_path = os.path.join(
    ASSET_FOLDER,
    "bg-horse-arena.PNG"
)

print("Mencari background:", background_path)

if not os.path.exists(background_path):
    raise FileNotFoundError(
        f"Background tidak ditemukan: {background_path}"
    )

# ==========================================
# BACKGROUND
# ==========================================

background = pygame.image.load(
    os.path.join(
        ASSET_FOLDER,
        "bg-horse-arena.PNG"
    )
).convert()

background = pygame.transform.scale(
    background,
    (WIDTH, HEIGHT)
)

background_width = background.get_width()

# Posisi awal background
background_x = 0.0

# Kecepatan scrolling visual
BACKGROUND_SPEED = 1.0

# ==========================================
# 2. PHYSICS MODEL
# ==========================================

simulation = HorizontalMotion(
    mass=MASS,
    force=FORCE,
    cr=GROUND_RESISTANCE[SURFACE_TYPE],
    rho=AIR_DENSITY,
    cd=DRAG_COEFFICIENT,
    area=FRONTAL_AREA
)

running = True
paused = True

# Data recording
simulation_data = []

# ==========================================
# 3. TEXT FUNCTION
# ==========================================

def draw_text(text, x, y, color=(255, 255, 255), font_size=None):

    selected_font = font

    if font_size:
        selected_font = pygame.font.SysFont(
            "Arial", font_size
        )

    rendered = selected_font.render(
        text, True, color
    )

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

    # ==========================================
    # BACKGROUND UPDATE
    # ==========================================

    if not paused:

        background_x += (
            simulation.velocity
            * SCALE
            * BACKGROUND_SPEED
            * dt
        )

        # Mengulang background
        background_x %= background_width

    # --------------------------------------
    # ANIMATION UPDATE
    # --------------------------------------

    horse.update(dt, simulation.velocity)
    
    # ==========================================
    # INFINITE BACKGROUND
    # ==========================================

    offset = int(background_x)

    screen.blit(
        background,
        (-offset, 0)
    )

    screen.blit(
        background,
        (background_width - offset, 0)
    )
    # ==========================================
    # TITLE
    # ==========================================

    draw_text(
        "PRETTY DERBY",
        30, 25,
        (255, 255, 255),
        34
    )

    draw_text(
        "PHYSICS SIMULATION",
        33, 65,
        (230, 240, 255),
        18
    )

    # ==========================================
    # HORSE MODEL
    # ==========================================

    screen_x = 200

    screen_y = GROUND_Y - 160

    horse.draw(
        screen,
        screen_x,
        screen_y,
        simulation.velocity
    )

    # ==========================================
    # LEFT PANEL - PHYSICS
    # ==========================================

    panel_left = pygame.Rect(
        30, 105, 390, 160
    )

    pygame.draw.rect(
        screen,
        (25, 35, 55),
        panel_left,
        border_radius=12
    )

    pygame.draw.rect(
        screen,
        (100, 180, 230),
        panel_left,
        2,
        border_radius=12
    )

    draw_text(
        "PHYSICS PARAMETERS",
        50, 120,
        (100, 200, 255),
        21
    )

    draw_text(
        f"Mass          : {simulation.mass:.2f} kg",
        50, 158
    )

    draw_text(
        f"Force         : {simulation.force:.2f} N",
        50, 185
    )

    draw_text(
        f"Acceleration  : {simulation.acceleration:.3f} m/s2",
        50, 212
    )

    # ==========================================
    # RIGHT PANEL - SIMULATION
    # ==========================================

    panel_right = pygame.Rect(
        WIDTH - 370, 105, 340, 160
    )

    pygame.draw.rect(
        screen,
        (25, 35, 55),
        panel_right,
        border_radius=12
    )

    pygame.draw.rect(
        screen,
        (100, 180, 230),
        panel_right,
        2,
        border_radius=12
    )

    draw_text(
        "SIMULATION STATUS",
        WIDTH - 345, 120,
        (100, 200, 255),
        21
    )

    draw_text(
        f"Time     : {simulation.time:.2f} s",
        WIDTH - 345, 158
    )

    draw_text(
        f"Velocity : {simulation.velocity:.3f} m/s",
        WIDTH - 345, 185
    )

    draw_text(
        f"Position : {simulation.position:.3f} m",
        WIDTH - 345, 212
    )

    status = "PAUSED" if paused else "RUNNING"

    status_color = (
        (255, 190, 80)
        if paused
        else (100, 230, 130)
    )

    draw_text(
        f"STATUS: {status}",
        WIDTH - 345, 238,
        status_color
    )

    # ==========================================
    # BOTTOM CONTROL PANEL
    # ==========================================

    control_panel = pygame.Rect(
        WIDTH // 2 - 220,
        HEIGHT - 65,
        440,
        45
    )

    pygame.draw.rect(
        screen,
        (25, 35, 55),
        control_panel,
        border_radius=10
    )

    draw_text(
        "SPACE: Start/Pause",
        WIDTH // 2 - 200,
        HEIGHT - 53
    )

    draw_text(
        "R: Reset",
        WIDTH // 2 - 10,
        HEIGHT - 53
    )

    draw_text(
        "S: Export",
        WIDTH // 2 + 100,
        HEIGHT - 53
    )

    # ==========================================
    # UPDATE DISPLAY
    # ==========================================

    pygame.display.flip()

# ==========================================
# 6. EXIT
# ==========================================

pygame.quit()
sys.exit()
