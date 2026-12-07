
import pygame
import os


class SettingsMenu:

    def __init__(self):

        self.title_font = pygame.font.SysFont(
            "Arial", 38, bold=True
        )
        self.font = pygame.font.SysFont("Arial", 20)
        self.small_font = pygame.font.SysFont("Arial", 15)

        self.background_color = (19, 24, 35)
        self.card_color = (29, 36, 50)
        self.text_color = (235, 240, 250)
        self.muted_color = (145, 157, 177)
        self.accent = (90, 160, 230)

        # Physics parameters
        self.values = {
            "mass": 60.0,
            "force": 120.0,
            "drag_coefficient": 0.8,
            "frontal_area": 0.5,
            "air_density": 1.225,
        }

        self.parameters = {
            "mass": ("Mass", 1.0, 1.0, 200.0, "kg"),
            "force": ("Force", 5.0, 0.0, 500.0, "N"),
            "drag_coefficient": (
                "Drag Coefficient", 0.1, 0.0, 2.0, ""
            ),
            "frontal_area": (
                "Frontal Area", 0.05, 0.1, 3.0, "m²"
            ),
            "air_density": (
                "Air Density", 0.025, 0.1, 2.0, "kg/m³"
            ),
        }

        # Surface selection
        self.surfaces = ["mud", "snow", "grass"]
        self.surface_index = 1

        # =================================
        # BACKGROUND SELECTION
        # =================================

        BASE_DIR = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        self.background_folder = os.path.join(
            BASE_DIR, "assets", "background"
        )

        # Automatically read image files
        self.backgrounds = []

        if os.path.exists(self.background_folder):

            for file in sorted(os.listdir(self.background_folder)):

                if file.lower().endswith(
                    (".png", ".jpg", ".jpeg")
                ):

                    path = os.path.join(
                        self.background_folder, file
                    )

                    self.backgrounds.append({
                        "name": os.path.splitext(file)[0],
                        "path": path
                    })

        self.background_index = 0

        # Load preview images
        self.preview_images = []

        for background in self.backgrounds:

            try:
                image = pygame.image.load(
                    background["path"]
                ).convert()

                image_rect = image.get_rect()

                scale = min(
                    340 / image_rect.width,
                    190 / image_rect.height
                )

                new_size = (
                    int(image_rect.width * scale),
                    int(image_rect.height * scale)
                )

                image = pygame.transform.smoothscale(
                    image, new_size
                )

                self.preview_images.append(image)

            except pygame.error:
                self.preview_images.append(None)

        # =================================
        # BUTTONS
        # =================================

        self.parameter_buttons = {}

        for i, key in enumerate(self.values):

            y = 240 + i * 58

            self.parameter_buttons[key] = {
                "minus": pygame.Rect(570, y, 34, 32),
                "plus": pygame.Rect(615, y, 34, 32)
            }

        self.surface_buttons = {
            "left": pygame.Rect(420, 555, 34, 32),
            "right": pygame.Rect(615, 555, 34, 32)
        }

        self.background_buttons = {
            "left": pygame.Rect(735, 475, 38, 32),
            "right": pygame.Rect(1005, 475, 38, 32)
        }

        self.start_button = pygame.Rect(
            820, 555, 220, 45
        )

    # =================================
    # DRAWING FUNCTIONS
    # =================================

    def draw_text(self, screen, text, x, y, font, color):

        rendered = font.render(text, True, color)
        screen.blit(rendered, (x, y))

    def draw_button(self, screen, rect, text, active=False):

        color = (
            self.accent
            if active
            else (45, 55, 72)
        )

        pygame.draw.rect(
            screen, color, rect,
            border_radius=8
        )

        rendered = self.font.render(
            text, True, self.text_color
        )

        screen.blit(
            rendered,
            rendered.get_rect(center=rect.center)
        )

    def draw(self, screen):

        screen.fill(self.background_color)

        self.draw_text(
            screen,
            "SIMULATION SETTINGS",
            180, 55,
            self.title_font,
            self.text_color
        )

        self.draw_text(
            screen,
            "Configure your physics experiment",
            183, 100,
            self.small_font,
            self.muted_color
        )

        # Main card
        pygame.draw.rect(
            screen,
            self.card_color,
            pygame.Rect(170, 145, 940, 490),
            border_radius=16
        )

        # Physics parameters
        self.draw_text(
            screen,
            "PHYSICS PARAMETERS",
            215, 180,
            self.font,
            self.accent
        )

        for i, key in enumerate(self.values):

            y = 240 + i * 58

            label, step, minimum, maximum, unit = (
                self.parameters[key]
            )

            value = self.values[key]

            self.draw_text(
                screen,
                label,
                220, y + 5,
                self.font,
                self.text_color
            )

            self.draw_text(
                screen,
                f"{value:.3f} {unit}".strip(),
                420, y + 6,
                self.small_font,
                self.muted_color
            )

            self.draw_button(
                screen,
                self.parameter_buttons[key]["minus"],
                "-"
            )

            self.draw_button(
                screen,
                self.parameter_buttons[key]["plus"],
                "+"
            )

        # Surface selection
        self.draw_text(
            screen,
            "Surface",
            220, 560,
            self.font,
            self.text_color
        )

        self.draw_button(
            screen,
            self.surface_buttons["left"],
            "<"
        )

        self.draw_text(
            screen,
            self.surfaces[self.surface_index].upper(),
            500, 563,
            self.small_font,
            self.accent
        )

        self.draw_button(
            screen,
            self.surface_buttons["right"],
            ">"
        )

        # =================================
        # BACKGROUND PREVIEW
        # =================================

        self.draw_text(
            screen,
            "BACKGROUND SELECTION",
            735, 180,
            self.font,
            self.accent
        )

        preview_rect = pygame.Rect(
            715, 235, 360, 220
        )

        pygame.draw.rect(
            screen,
            (15, 20, 30),
            preview_rect,
            border_radius=10
        )

        if self.backgrounds:

            background_name = self.backgrounds[
                self.background_index
            ]["name"]

            preview = self.preview_images[
                self.background_index
            ]

            if preview is not None:

                preview_position = preview.get_rect(
                    center=preview_rect.center
                )

                screen.blit(
                    preview,
                    preview_position
                )

            else:

                self.draw_text(
                    screen,
                    "Image cannot be loaded",
                    800, 335,
                    self.font,
                    self.muted_color
                )

            self.draw_text(
                screen,
                background_name,
                815, 480,
                self.font,
                self.text_color
            )

            self.draw_button(
                screen,
                self.background_buttons["left"],
                "<"
            )

            self.draw_button(
                screen,
                self.background_buttons["right"],
                ">"
            )

        else:

            self.draw_text(
                screen,
                "No background found",
                800, 335,
                self.font,
                self.muted_color
            )

        # Start button
        self.draw_button(
            screen,
            self.start_button,
            "START SIMULATION",
            active=True
        )

        self.draw_text(
            screen,
            "PRETTY DERBY / PHYSICS PROJECT",
            30, 680,
            self.small_font,
            self.muted_color
        )

    # =================================
    # EVENT HANDLING
    # =================================

    def handle_event(self, event):

        # Keyboard controls
        if event.type == pygame.KEYDOWN:

            if self.backgrounds:

                if event.key == pygame.K_RIGHT:

                    self.background_index = (
                        self.background_index + 1
                    ) % len(self.backgrounds)

                elif event.key == pygame.K_LEFT:

                    self.background_index = (
                        self.background_index - 1
                    ) % len(self.backgrounds)

            return False

        # Mouse controls
        if event.type != pygame.MOUSEBUTTONDOWN:
            return False

        if event.button != 1:
            return False

        # Change physics parameters
        for key, buttons in self.parameter_buttons.items():

            label, step, minimum, maximum, unit = (
                self.parameters[key]
            )

            if buttons["minus"].collidepoint(event.pos):

                self.values[key] = max(
                    minimum,
                    round(self.values[key] - step, 4)
                )

            elif buttons["plus"].collidepoint(event.pos):

                self.values[key] = min(
                    maximum,
                    round(self.values[key] + step, 4)
                )

        # Change surface
        if self.surface_buttons["left"].collidepoint(event.pos):

            self.surface_index = (
                self.surface_index - 1
            ) % len(self.surfaces)

        elif self.surface_buttons["right"].collidepoint(event.pos):

            self.surface_index = (
                self.surface_index + 1
            ) % len(self.surfaces)

        # Change background
        if self.backgrounds:

            if self.background_buttons["left"].collidepoint(event.pos):

                self.background_index = (
                    self.background_index - 1
                ) % len(self.backgrounds)

            elif self.background_buttons["right"].collidepoint(event.pos):

                self.background_index = (
                    self.background_index + 1
                ) % len(self.backgrounds)

        # Start simulation
        if self.start_button.collidepoint(event.pos):

            if not self.backgrounds:
                print("No background available!")
                return False

            selected = self.backgrounds[
                self.background_index
            ]

            if not os.path.exists(selected["path"]):
                print("Background file not found!")
                return False

            return True

        return False

    # =================================
    # GET SETTINGS
    # =================================

    def get_settings(self):

        selected_background = self.backgrounds[
            self.background_index
        ]

        return {
            **self.values,

            "surface": self.surfaces[
                self.surface_index
            ],

            "background": selected_background["path"]
        }
