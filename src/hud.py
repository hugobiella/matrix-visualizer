import pygame


class HUD:
    def __init__(self):
        self.visible = True
        self.selected = 0

        self.font = pygame.font.SysFont("consolas", 17)
        self.title_font = pygame.font.SysFont("consolas", 23, bold=True)

        self.controls = [
            "COLOR PALETTE",
            "SYMBOL SET",
            "RAIN SPEED",
            "DENSITY",
            "COMPLEXITY",
            "RANDOMNESS",
            "FONT SIZE",
            "TRAIL LENGTH",
        ]

    def draw(self, surface, settings, paused):
        if not self.visible:
            return

        width = 310
        height = 340

        panel = pygame.Surface((width, height), pygame.SRCALPHA)

        panel.fill((0, 8, 2, 215))

        pygame.draw.rect(panel, (0, 100, 35, 220), (0, 0, width, height), 1)

        title = self.title_font.render("MATRIX CONTROL", True, (0, 255, 65))

        panel.blit(title, (16, 14))

        status = "PAUSED" if paused else "ONLINE"

        status_text = self.font.render(status, True, (120, 255, 140))

        panel.blit(status_text, (16, 48))

        values = [
            settings.palette_name,
            settings.symbol_name,
            f"{settings.speed:.1f}x",
            f"{settings.density * 100:.0f}%",
            f"{settings.complexity * 100:.0f}%",
            f"{settings.randomness * 100:.1f}%",
            f"{settings.font_size} px",
            f"{settings.min_trail}-{settings.max_trail}",
        ]

        for i, (name, value) in enumerate(zip(self.controls, values)):
            y = 83 + i * 28

            selected = i == self.selected

            if selected:
                pygame.draw.rect(panel, (0, 70, 25, 180), (9, y - 3, width - 18, 25))

            color = (0, 255, 65) if selected else (120, 180, 130)

            label = self.font.render(f"{i + 1}. {name}", True, color)

            value_text = self.font.render(value, True, (0, 255, 65))

            panel.blit(label, (16, y))

            panel.blit(value_text, (width - value_text.get_width() - 16, y))

        pygame.draw.line(panel, (0, 100, 35), (12, 315), (width - 12, 315))

        footer = self.font.render("TAB: HIDE  |  ARROWS: CHANGE", True, (0, 180, 45))

        panel.blit(footer, (16, 322))

        surface.blit(panel, (20, 20))
