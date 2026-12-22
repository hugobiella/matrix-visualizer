import pygame
import sys

from settings import Settings
from matrix import Matrix
from controls import handle_key
from hud import HUD


def create_fade(size, background):
    fade = pygame.Surface(size)
    fade.set_alpha(45)
    fade.fill(background)
    return fade


def main():
    pygame.init()

    pygame.display.set_caption("Matrix Visualizer")

    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

    clock = pygame.time.Clock()

    settings = Settings()

    matrix = Matrix(*screen.get_size(), settings)

    hud = HUD()

    fullscreen = True
    paused = False
    running = True

    fade = create_fade(screen.get_size(), settings.palette["background"])

    screen.fill(settings.palette["background"])

    while running:
        clock.tick(settings.fps)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                action = handle_key(event, settings, matrix, hud)

                if action == "pause":
                    paused = not paused

                elif action == "exit":
                    running = False

                elif action == "fullscreen":
                    fullscreen = not fullscreen

                    if fullscreen:
                        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                    else:
                        info = pygame.display.Info()

                        screen = pygame.display.set_mode(
                            (int(info.current_w * 0.8), int(info.current_h * 0.8)),
                            pygame.RESIZABLE,
                        )

                    matrix = Matrix(*screen.get_size(), settings)

                    fade = create_fade(
                        screen.get_size(), settings.palette["background"]
                    )

                    screen.fill(settings.palette["background"])

            if event.type == pygame.VIDEORESIZE and not fullscreen:
                screen = pygame.display.set_mode(event.size, pygame.RESIZABLE)

                matrix = Matrix(*screen.get_size(), settings)

                fade = create_fade(screen.get_size(), settings.palette["background"])

                screen.fill(settings.palette["background"])

        if not paused:
            screen.blit(fade, (0, 0))

            matrix.update()
            matrix.draw(screen)

        hud.draw(screen, settings, paused)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
