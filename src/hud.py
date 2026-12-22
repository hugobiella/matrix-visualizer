import pygame


class HUD:

    def __init__(self):
        self.visible = True
        self.selected = 0

        self.font = pygame.font.SysFont("consolas", 16)
        self.title_font = pygame.font.SysFont("consolas", 23, bold=True)

        self.controls = [
            "COLOR PALETTE",
            "SYMBOL SET",
            "RAIN SPEED",
            "DENSITY",
            "RANDOMNESS",
            "FONT SIZE",
            "TRAIL LENGTH",
        ]

        self.buttons = {}

    def handle_event(self, event):

        if not self.visible:
            return None

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            for action, rect in self.buttons.items():

                if rect.collidepoint(event.pos):
                    return action

        return None

    def draw(self, surface, settings, paused):

        self.buttons.clear()

        if not self.visible:
            return

        width = 350
        height = 390

        panel_x = 20
        panel_y = 20

        panel = pygame.Surface((width, height), pygame.SRCALPHA)

        panel.fill((0, 8, 2, 225))

        pygame.draw.rect(panel, (0, 120, 40, 220), (0, 0, width, height), 1)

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
            f"{settings.randomness * 100:.1f}%",
            f"{settings.font_size} px",
            f"{settings.min_trail}-{settings.max_trail}",
        ]

        for i, (name, value) in enumerate(zip(self.controls, values)):

            y = 85 + i * 30

            selected = i == self.selected

            if selected:

                pygame.draw.rect(
                    panel, (0, 75, 25, 180), (9, y - 4, width - 18, 27), border_radius=4
                )

                pygame.draw.rect(panel, (0, 255, 65), (9, y - 4, 3, 27))

            color = (0, 255, 65) if selected else (120, 180, 130)

            label = self.font.render(name, True, color)

            value_text = self.font.render(value, True, (0, 255, 65))

            panel.blit(label, (20, y))

            panel.blit(value_text, (width - value_text.get_width() - 18, y))

        pygame.draw.line(panel, (0, 100, 35), (12, 302), (width - 12, 302))

        button_data = [("randomize", "R  RANDOMIZE"), ("reset", "D  RESET DEFAULTS")]

        button_width = 154
        button_height = 34

        for i, (action, label) in enumerate(button_data):

            x = 14 + i * 164
            y = 316

            rect = pygame.Rect(x, y, button_width, button_height)

            self.buttons[action] = rect.move(panel_x, panel_y)

            pygame.draw.rect(panel, (0, 65, 25, 220), rect, border_radius=4)

            pygame.draw.rect(panel, (0, 150, 55), rect, 1, border_radius=4)

            text = self.font.render(label, True, (0, 255, 65))

            panel.blit(text, (x + (button_width - text.get_width()) // 2, y + 9))

        footer = self.font.render("TAB: HIDE  |  G: NEW SEED", True, (0, 180, 45))

        panel.blit(footer, (16, 365))

        surface.blit(panel, (panel_x, panel_y))
