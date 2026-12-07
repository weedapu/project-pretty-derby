import pygame
import os


class HorseCharacter:

    def __init__(self, asset_folder):

        self.width = 160
        self.height = 160

        self.frames = []

        # Load idle image
        idle_path = os.path.join(
            asset_folder,
            "1-horse-idle.PNG"
        )

        self.idle_image = self.load_image(idle_path)

        # Load running animation frames
        for i in range(2, 9):

            path = os.path.join(
                asset_folder,
                f"{i}-horse.PNG"
            )

            self.frames.append(
                self.load_image(path)
            )

        self.frame_index = 0
        self.animation_timer = 0
        self.animation_speed = 0.10

    # ==================================
    # LOAD IMAGE
    # ==================================

    def load_image(self, path):

        if not os.path.exists(path):
            raise FileNotFoundError(
                f"Image not found: {path}"
            )

        image = pygame.image.load(path).convert_alpha()

        # Remove transparent area
        bounding_box = image.get_bounding_rect()

        if bounding_box.width > 0 and bounding_box.height > 0:
            image = image.subsurface(bounding_box).copy()

        image = pygame.transform.scale(
            image,
            (self.width, self.height)
        )

        return image

    # ==================================
    # UPDATE ANIMATION
    # ==================================

    def update(self, dt, velocity):

        if velocity > 0.1:

            self.animation_timer += dt

            if self.animation_timer >= self.animation_speed:

                self.frame_index = (
                    self.frame_index + 1
                ) % len(self.frames)

                self.animation_timer = 0

        else:
            self.frame_index = 0
            self.animation_timer = 0

    # ==================================
    # DRAW CHARACTER
    # ==================================

    def draw(self, screen, x, y, velocity):

        if velocity > 0.1:
            image = self.frames[self.frame_index]
        else:
            image = self.idle_image

        screen.blit(image, (x, y))
