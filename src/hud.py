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

    def handle_event(self, event):
        return None

    def draw(self, surface, settings, paused):

        if not self.visible:
            return

        width = 350
        height = 490

        panel_x = 20
        panel_y = 20

        base = settings.palette["base"]
        head = settings.palette["head"]
        background = settings.palette["background"]

        panel = pygame.Surface((width, height), pygame.SRCALPHA)

        panel.fill((*background, 225))

        border_color = tuple(int(channel * 0.65) for channel in base)

        label_color = tuple(int(channel * 0.55 + 255 * 0.0) for channel in base)

        accent_color = tuple(
            int(channel * 0.75 + head[i] * 0.25) for i, channel in enumerate(base)
        )

        pygame.draw.rect(panel, (*border_color, 220), (0, 0, width, height), 1)

        title = self.title_font.render("MATRIX CONTROL", True, base)

        panel.blit(title, (16, 14))

        status = "PAUSED" if paused else "ONLINE"

        status_text = self.font.render(status, True, head)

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

                selection_surface = pygame.Surface((width - 18, 27), pygame.SRCALPHA)

                selection_surface.fill((*base, 35))

                panel.blit(selection_surface, (9, y - 4))

                pygame.draw.rect(panel, base, (9, y - 4, 3, 27))

            color = base if selected else label_color

            label = self.font.render(name, True, color)

            value_text = self.font.render(value, True, base)

            panel.blit(label, (20, y))

            panel.blit(value_text, (width - value_text.get_width() - 18, y))

        pygame.draw.line(panel, (*border_color, 220), (12, 302), (width - 12, 302))

        shortcuts_title = self.font.render("KEYBOARD SHORTCUTS", True, base)

        panel.blit(shortcuts_title, (16, 316))

        shortcuts = [
            ("R", "RANDOMIZE"),
            ("G", "NEW SEED"),
            ("D", "RESET DEFAULTS"),
            ("TAB", "HIDE HUD"),
            ("SPACE", "PAUSE / UNPAUSE"),
            ("ESC", "QUIT"),
        ]

        for i, (key, action) in enumerate(shortcuts):

            y = 346 + i * 23

            key_text = self.font.render(key, True, label_color)

            action_text = self.font.render(action, True, base)

            panel.blit(key_text, (20, y))

            panel.blit(action_text, (width - action_text.get_width() - 18, y))

        surface.blit(panel, (panel_x, panel_y))
