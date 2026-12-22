import random
import math
import pygame

from settings import (
    FONT_SIZE,
    MIN_SPEED,
    MAX_SPEED,
    MIN_TRAIL,
    MAX_TRAIL,
    DENSITY,
    BASE_COLOR,
    HEAD_COLOR,
    random_symbol,
)


class Drop:
    def __init__(self, x, height):
        self.x = x
        self.y = random.randint(-height, 0)
        self.speed = random.uniform(MIN_SPEED, MAX_SPEED)
        self.length = random.randint(MIN_TRAIL, MAX_TRAIL)
        self.chars = [random_symbol() for _ in range(self.length)]
        self.height = height

    def update(self):
        self.y += self.speed

        if random.random() < 0.025:
            index = random.randrange(self.length)
            self.chars[index] = random_symbol()

        if self.y - self.length * FONT_SIZE > self.height:
            self.y = random.randint(-self.height, -FONT_SIZE)
            self.speed = random.uniform(MIN_SPEED, MAX_SPEED)
            self.length = random.randint(MIN_TRAIL, MAX_TRAIL)
            self.chars = [random_symbol() for _ in range(self.length)]

    def draw(self, surface, cache):
        for i, char in enumerate(self.chars):
            char_y = int(self.y - i * FONT_SIZE)

            if char_y < -FONT_SIZE or char_y > self.height:
                continue

            if i == 0:
                color = HEAD_COLOR
            else:
                intensity = max(15, int(255 * (1 - i / self.length)))

                color = (
                    0,
                    int(intensity * BASE_COLOR[1] / 255),
                    int(intensity * BASE_COLOR[2] / 255),
                )

            key = (char, color)

            if key not in cache:
                cache[key] = cache["font"].render(char, True, color)

            surface.blit(cache[key], (self.x, char_y))


class Matrix:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        self.cache = {"font": pygame.font.SysFont("ms gothic", FONT_SIZE)}

        self.drops = []
        self.reset()

    def reset(self):
        self.drops.clear()

        columns = math.ceil(self.width / FONT_SIZE)

        for i in range(columns):
            if random.random() <= DENSITY:
                x = i * FONT_SIZE
                self.drops.append(Drop(x, self.height))

    def update(self):
        for drop in self.drops:
            drop.update()

    def draw(self, surface):
        for drop in self.drops:
            drop.draw(surface, self.cache)
