import pygame
import sys

from settings import FPS, BACKGROUND
from matrix import Matrix


def create_fade(size):
    fade = pygame.Surface(size)
    fade.set_alpha(45)
    fade.fill(BACKGROUND)
    return fade


def main():
    pygame.init()
    pygame.display.set_caption("Matrix Visualizer")

    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

    clock = pygame.time.Clock()

    fullscreen = True
    paused = False
    running = True

    matrix = Matrix(*screen.get_size())
    fade = create_fade(screen.get_size())

    screen.fill(BACKGROUND)

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                elif event.key == pygame.K_SPACE:
                    paused = not paused

                elif event.key == pygame.K_r:
                    matrix.reset()
                    screen.fill(BACKGROUND)

                elif event.key == pygame.K_F11:
                    fullscreen = not fullscreen

                    if fullscreen:
                        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                    else:
                        info = pygame.display.Info()
                        window_size = (
                            int(info.current_w * 0.8),
                            int(info.current_h * 0.8),
                        )

                        screen = pygame.display.set_mode(window_size, pygame.RESIZABLE)

                    matrix = Matrix(*screen.get_size())
                    fade = create_fade(screen.get_size())
                    screen.fill(BACKGROUND)

            if event.type == pygame.VIDEORESIZE and not fullscreen:
                screen = pygame.display.set_mode(event.size, pygame.RESIZABLE)

                matrix = Matrix(*screen.get_size())
                fade = create_fade(screen.get_size())
                screen.fill(BACKGROUND)

        if not paused:
            screen.blit(fade, (0, 0))
            matrix.update()
            matrix.draw(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
