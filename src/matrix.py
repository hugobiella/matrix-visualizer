import random
import math
import pygame


class Drop:
    def __init__(self, x, height, settings):
        self.x = x
        self.height = height
        self.settings = settings

        self.y = random.randint(-height, 0)
        self.base_speed = random.uniform(1.0, 4.0)
        self.length = self.get_trail_length()

        self.chars = [settings.random_symbol() for _ in range(self.length)]

    def get_trail_length(self):
        variation = self.settings.complexity * 6
        base = self.settings.min_trail
        maximum = self.settings.max_trail + variation

        return random.randint(base, int(maximum))

    def update(self):
        self.y += self.base_speed * self.settings.speed

        if random.random() < self.settings.randomness:
            index = random.randrange(self.length)
            self.chars[index] = self.settings.random_symbol()

        if self.y - self.length * self.settings.font_size > self.height:
            self.y = random.randint(-self.height, -self.settings.font_size)
            self.base_speed = random.uniform(1.0, 4.0)
            self.length = self.get_trail_length()

            self.chars = [self.settings.random_symbol() for _ in range(self.length)]

    def draw(self, surface, font, cache):
        palette = self.settings.palette

        for i, char in enumerate(self.chars):
            char_y = int(self.y - i * self.settings.font_size)

            if char_y < -self.settings.font_size or char_y > self.height:
                continue

            if i == 0:
                color = palette["head"]
            else:
                intensity = max(10, int(255 * (1 - i / self.length)))

                color = tuple(
                    int(channel * intensity / 255) for channel in palette["base"]
                )

            key = (char, color)

            if key not in cache:
                cache[key] = font.render(char, True, color)

            surface.blit(cache[key], (self.x, char_y))


class Matrix:
    def __init__(self, width, height, settings):
        self.width = width
        self.height = height
        self.settings = settings

        self.font = pygame.font.SysFont("ms gothic", settings.font_size)

        self.cache = {}
        self.drops = []

        self.reset()

    def reset(self):
        self.drops.clear()
        self.cache.clear()

        columns = math.ceil(self.width / self.settings.font_size)

        for i in range(columns):
            if random.random() <= self.settings.density:
                x = i * self.settings.font_size

                self.drops.append(Drop(x, self.height, self.settings))

    def rebuild(self):
        self.font = pygame.font.SysFont("ms gothic", self.settings.font_size)

        self.reset()

    def update(self):
        for drop in self.drops:
            drop.update()

    def draw(self, surface):
        for drop in self.drops:
            drop.draw(surface, self.font, self.cache)
