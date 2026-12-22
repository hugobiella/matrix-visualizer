import pygame
import sys

from settings import Settings
from matrix import Matrix
from controls import handle_key, execute_action
from hud import HUD

TRAIL_ALPHA = 55


def create_fade(size):
    return pygame.Surface(size, pygame.SRCALPHA)


def main():

    pygame.init()

    pygame.display.set_caption("Matrix Visualizer")

    pygame.key.set_repeat(250, 60)

    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

    clock = pygame.time.Clock()

    settings = Settings()

    matrix = Matrix(*screen.get_size(), settings)

    hud = HUD()

    fullscreen = True
    paused = False
    running = True
    trails_enabled = True

    previous_palette = settings.palette_name

    fade = create_fade(screen.get_size())

    screen.fill(settings.palette["background"])

    while running:

        clock.tick(settings.fps)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_b:

                    if not getattr(event, "repeat", False):

                        trails_enabled = not trails_enabled

                        screen.fill(settings.palette["background"])

                    continue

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
                    fade = create_fade(screen.get_size())

                    screen.fill(settings.palette["background"])

                elif action in ("randomize", "reset", "seed"):
                    execute_action(action, settings, matrix)

            if event.type == pygame.MOUSEBUTTONDOWN:

                action = hud.handle_event(event)

                if action:
                    execute_action(action, settings, matrix)

            if event.type == pygame.VIDEORESIZE and not fullscreen:

                screen = pygame.display.set_mode(event.size, pygame.RESIZABLE)

                matrix = Matrix(*screen.get_size(), settings)
                fade = create_fade(screen.get_size())

                screen.fill(settings.palette["background"])

        if settings.palette_name != previous_palette:

            screen.fill(settings.palette["background"])

            previous_palette = settings.palette_name

        if not paused:

            if trails_enabled:

                fade.fill((*settings.palette["background"], TRAIL_ALPHA))

                screen.blit(fade, (0, 0))

            else:

                screen.fill(settings.palette["background"])

            matrix.update()
            matrix.draw(screen)

        hud.draw(screen, settings, paused)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
