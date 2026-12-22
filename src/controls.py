import pygame


def handle_key(event, settings, matrix, hud):
    if event.key == pygame.K_TAB:
        hud.visible = not hud.visible
        return

    if event.key == pygame.K_SPACE:
        return "pause"

    if event.key == pygame.K_ESCAPE:
        return "exit"

    if event.key == pygame.K_F11:
        return "fullscreen"

    if event.key == pygame.K_r:
        matrix.reset()
        return

    if pygame.K_1 <= event.key <= pygame.K_8:
        hud.selected = event.key - pygame.K_1
        return

    if event.key not in (pygame.K_LEFT, pygame.K_RIGHT):
        return

    direction = 1 if event.key == pygame.K_RIGHT else -1

    selected = hud.selected
    rebuild = False

    if selected == 0:
        settings.palette_index = (settings.palette_index + direction) % 6

    elif selected == 1:
        settings.symbol_index = (settings.symbol_index + direction) % 8
        rebuild = True

    elif selected == 2:
        settings.speed = max(0.1, min(5.0, settings.speed + direction * 0.1))

    elif selected == 3:
        settings.density = max(0.05, min(1.0, settings.density + direction * 0.05))
        rebuild = True

    elif selected == 4:
        settings.complexity = max(0.0, min(1.0, settings.complexity + direction * 0.1))

    elif selected == 5:
        settings.randomness = max(
            0.0, min(0.20, settings.randomness + direction * 0.005)
        )

    elif selected == 6:
        settings.font_size = max(12, min(40, settings.font_size + direction * 2))
        rebuild = True

    elif selected == 7:
        settings.min_trail = max(2, min(30, settings.min_trail + direction * 2))

        settings.max_trail = max(
            settings.min_trail + 2, min(50, settings.max_trail + direction * 2)
        )

        rebuild = True

    if rebuild:
        matrix.rebuild()
