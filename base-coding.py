import pygame
import sys
import os
import csv

from physics import HorizontalMotion
from settings import *
from chara import HorseCharacter
from ui.settings_menu import SettingsMenu
from ui.graph_panel import draw_graphs
from ui.comparison_panel import (calculate_surface_comparison, draw_surface_comparison)

# ==========================================
# 1. INITIALIZATION
# ==========================================

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Project Pretty Derby")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 20)
small_font = pygame.font.SysFont("Arial", 16)
hud_font = pygame.font.SysFont("Arial", 19)
title_font = pygame.font.SysFont("Arial", 30, bold=True)

current_config = None

# ==========================================
# 2. LOAD ASSETS
# ==========================================

ASSET_FOLDER = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets",
    "horse-sheets"
)

horse = HorseCharacter(ASSET_FOLDER)

# Background akan dipilih melalui Settings Menu
background = None
background_width = WIDTH
background_x = 0.0
BACKGROUND_SPEED = 1.0


# ==========================================
# 3. GAME STATE
# ==========================================

settings_menu = SettingsMenu()

simulation = None

game_state = "settings"

running = True
paused = False

simulation_data = []
show_graphs = False
show_comparison = False
comparison_data = {}

# INTRO CAMERA ANIMATION
intro_timer = 0.0
INTRO_DURATION = 3.0

HORSE_START_X = 150
HORSE_CENTER_X = WIDTH // 2

# ==========================================
# 4. TEXT FUNCTION
# ==========================================

def draw_text(
    text,
    x,
    y,
    color=(255, 255, 255),
    font_size=None
):

    selected_font = font

    if font_size:
        selected_font = pygame.font.SysFont(
            "Arial", font_size
        )

    rendered = selected_font.render(
        text, True, color
    )

    screen.blit(rendered, (x, y))

def draw_hud(screen, simulation, paused, config):

    white = (235, 240, 250)
    muted = (155, 170, 190)
    accent = (100, 180, 240)
    card = (22, 30, 43)

    # Header
    draw_text(
        "PRETTY DERBY",
        30, 25,
        white, 30
    )

    draw_text(
        "PHYSICS SIMULATION",
        32, 60,
        muted, 15
    )

    # ----------------------------------
    # LEFT PANEL: PHYSICS
    # ----------------------------------

    left = pygame.Rect(30, 100, 285, 175)

    pygame.draw.rect(
        screen, card, left,
        border_radius=12
    )

    draw_text(
        "PHYSICS PARAMETERS",
        50, 120,
        accent, 17
    )

    draw_text(
        f"Mass          {simulation.mass:.2f} kg",
        50, 160, white, 17
    )

    draw_text(
        f"Force         {simulation.force:.2f} N",
        50, 190, white, 17
    )

    draw_text(
        f"Acceleration  {simulation.acceleration:.3f} m/s²",
        50, 220, white, 17
    )

    # ----------------------------------
    # RIGHT PANEL: STATUS
    # ----------------------------------

    right = pygame.Rect(
        WIDTH - 290, 100, 260, 175
    )

    pygame.draw.rect(
        screen, card, right,
        border_radius=12
    )

    draw_text(
        "SIMULATION DATA",
        WIDTH - 270, 120,
        accent, 17
    )

    draw_text(
        f"Time       {simulation.time:.2f} s",
        WIDTH - 270, 160, white, 17
    )

    draw_text(
        f"Velocity   {simulation.velocity:.3f} m/s",
        WIDTH - 270, 190, white, 17
    )

    draw_text(
        f"Position   {simulation.position:.3f} m",
        WIDTH - 270, 220, white, 17
    )

    # ----------------------------------
    # BOTTOM STATUS BAR
    # ----------------------------------

    status_bar = pygame.Rect(
        WIDTH // 2 - 250,
        HEIGHT - 55,
        500, 38
    )

    pygame.draw.rect(
        screen,
        card,
        status_bar,
        border_radius=9
    )

    status = "PAUSED" if paused else "RUNNING"

    status_color = (
        (255, 190, 90)
        if paused
        else (110, 220, 150)
    )

    draw_text(
        status,
        WIDTH // 2 - 225,
        HEIGHT - 46,
        status_color, 16
    )

    draw_text(
        "SPACE: Pause     R: Reset     S: Export     ESC: Settings",
        WIDTH // 2 - 145,
        HEIGHT - 46,
        muted, 14
    )


# ==========================================
# 5. EXPORT DATA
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
# 6. CREATE SIMULATION
# ==========================================

def start_simulation(config):

    global simulation
    global simulation_data
    global paused
    global background_x
    global current_config
    global intro_timer
    global comparison_data
    global show_comparison

    current_config = config.copy()

    comparison_data = calculate_surface_comparison(
    config,
    GROUND_RESISTANCE,
    FPS,
    duration=15
    )

    show_comparison = False

    simulation = HorizontalMotion(
        mass=config["mass"],
        force=config["force"],
        cr=GROUND_RESISTANCE[config["surface"]],
        rho=config["air_density"],
        cd=config["drag_coefficient"],
        area=config["frontal_area"]
    )
    
    global background, background_width, background_x

    background = pygame.image.load(
        config["background"]
    ).convert()

    background = pygame.transform.scale(
        background, (WIDTH, HEIGHT)
    )

    background_width = background.get_width()
    background_x = 0.0

    simulation_data = []
    background_x = 0.0
    intro_timer = 0.0
    paused = False


# ==========================================
# 7. MAIN LOOP
# ==========================================

while running:

    dt = clock.tick(FPS) / 1000.0

    # ======================================
    # EVENT HANDLING
    # ======================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # ----------------------------------
        # SETTINGS SCREEN
        # ----------------------------------

        if game_state == "settings":

            start = settings_menu.handle_event(event)

            if start:

                config = settings_menu.get_settings()

                start_simulation(config)

                game_state = "simulation"

        # ----------------------------------
        # SIMULATION SCREEN
        # ----------------------------------

        elif game_state == "simulation":

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:
                    paused = not paused

                elif event.key == pygame.K_g:
                    show_graphs = not show_graphs
                    show_comparison = False

                elif event.key == pygame.K_c:
                    show_comparison = not show_comparison
                    show_graphs = False

                elif event.key == pygame.K_r:

                    simulation.reset()
                    simulation_data.clear()

                    background_x = 0.0
                    paused = True
                    intro_timer = 0.0

                elif event.key == pygame.K_s:

                    export_data()

                elif event.key == pygame.K_ESCAPE:

                    game_state = "settings"


    # ======================================
    # SETTINGS SCREEN
    # ======================================

    if game_state == "settings":

        settings_menu.draw(screen)


    # ======================================
    # SIMULATION SCREEN
    # ======================================

    elif game_state == "simulation":

        # ----------------------------------
        # PHYSICS UPDATE
        # ----------------------------------

        if not paused:

            simulation.update(dt)
            simulation_data.append([
                simulation.time,
                simulation.position,
                simulation.velocity,
                simulation.acceleration
            ])

        # Update intro animation
        intro_timer += dt

        progress = min(
            intro_timer / INTRO_DURATION,
            1.0
        )

        # Smooth easing
        eased_progress = progress * progress * (
            3 - 2 * progress
        )

        # Camera speed gradually decreases
        camera_speed = 3.0 - (
            2.0 * eased_progress
        )

        # Background movement
        background_x += (
            simulation.velocity
            * SCALE
            * BACKGROUND_SPEED
            * camera_speed
            * dt
        )

        background_x %= background_width

        # Horse animation
        horse.update(
            dt,
            simulation.velocity
        )

        # ----------------------------------
        # BACKGROUND
        # ----------------------------------

        offset = int(background_x)

        screen.blit(
            background,
            (-offset, 0)
        )

        screen.blit(
            background,
            (background_width - offset, 0)
        )


        # ----------------------------------
        # TITLE
        # ----------------------------------

        # ----------------------------------
        # HORSE MODEL
        # ----------------------------------

        # Horse moves toward screen center
        screen_x = HORSE_START_X + (
            HORSE_CENTER_X - HORSE_START_X
            ) * eased_progress

        screen_y = GROUND_Y - 160

        horse.draw(
            screen,
            screen_x,
            screen_y,
            simulation.velocity
        )

        # ----------------------------------
        # HUD
        # ----------------------------------

        draw_hud(
            screen,
            simulation,
            paused,
            current_config
        )
        if show_graphs:
            draw_graphs(screen, simulation_data)

        if show_comparison:
            draw_surface_comparison(
                screen,
                comparison_data
            )

    # ======================================
    # UPDATE DISPLAY
    # ======================================

    pygame.display.flip()


# ==========================================
# 8. EXIT
# ==========================================

pygame.quit()
sys.exit()
