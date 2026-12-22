import pygame
from settings import PALETTES, SYMBOL_SETS


def handle_key(event, settings, matrix, hud):

    if event.key == pygame.K_TAB:
        hud.visible = not hud.visible
        return None

    if event.key == pygame.K_SPACE:
        return "pause"

    if event.key == pygame.K_ESCAPE:
        return "exit"

    if event.key == pygame.K_F11:
        return "fullscreen"

    if event.key == pygame.K_r:
        return "randomize"

    if event.key == pygame.K_d:
        return "reset"

    if event.key == pygame.K_g:
        return "seed"

    if event.key == pygame.K_UP:
        hud.selected = (hud.selected - 1) % len(hud.controls)

        return None

    if event.key == pygame.K_DOWN:
        hud.selected = (hud.selected + 1) % len(hud.controls)

        return None

    if event.key not in (pygame.K_LEFT, pygame.K_RIGHT):
        return None

    direction = 1 if event.key == pygame.K_RIGHT else -1

    selected = hud.selected
    rebuild = False

    if selected == 0:

        settings.palette_index = (settings.palette_index + direction) % len(PALETTES)

    elif selected == 1:

        settings.symbol_index = (settings.symbol_index + direction) % len(SYMBOL_SETS)

        rebuild = True

    elif selected == 2:

        settings.speed = max(0.1, min(5.0, round(settings.speed + direction * 0.1, 1)))

    elif selected == 3:

        settings.density = max(
            0.05, min(1.0, round(settings.density + direction * 0.05, 2))
        )

        rebuild = True

    elif selected == 4:

        settings.randomness = max(
            0.0, min(0.20, round(settings.randomness + direction * 0.005, 3))
        )

    elif selected == 5:

        settings.font_size = max(12, min(40, settings.font_size + direction * 2))

        rebuild = True

    elif selected == 6:

        settings.min_trail = max(2, min(30, settings.min_trail + direction * 2))

        settings.max_trail = max(
            settings.min_trail + 2, min(50, settings.max_trail + direction * 2)
        )

        rebuild = True

    if rebuild:
        matrix.rebuild()

    return None


def execute_action(action, settings, matrix):

    if action == "randomize":

        settings.randomize()
        matrix.rebuild()

    elif action == "reset":

        settings.reset_defaults()
        matrix.rebuild()

    elif action == "seed":

        matrix.reset()
