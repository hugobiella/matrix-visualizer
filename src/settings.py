import random

PALETTES = {
    "Classic Green": {
        "base": (0, 255, 45),
        "head": (190, 255, 200),
        "background": (0, 5, 0),
    },
    "Cyber Blue": {
        "base": (0, 160, 255),
        "head": (190, 235, 255),
        "background": (0, 3, 10),
    },
    "Neon Purple": {
        "base": (210, 35, 255),
        "head": (245, 190, 255),
        "background": (8, 0, 12),
    },
    "Cyber Amber": {
        "base": (255, 125, 0),
        "head": (255, 220, 150),
        "background": (12, 5, 0),
    },
    "Blood Red": {
        "base": (255, 20, 35),
        "head": (255, 180, 180),
        "background": (10, 0, 0),
    },
    "Ice White": {
        "base": (160, 210, 255),
        "head": (255, 255, 255),
        "background": (2, 5, 12),
    },
}


SYMBOL_SETS = {
    "Mixed": "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワン水火風土龍神月星!@#$%&*",
    "Katakana": "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワン",
    "Hiragana": "あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわん",
    "Chinese": "天地玄黄宇宙洪荒日月盈昃辰宿列张寒来暑往秋收冬藏水火風雲龍神山川天地人",
    "ASCII": "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()-_=+[]{}<>?/",
    "Binary": "01",
    "Hexadecimal": "0123456789ABCDEF",
    "Symbols": "!@#$%^&*()-_=+[]{}<>?/\\|~`",
}


class Settings:
    def __init__(self):
        self.fps = 60

        self.palette_index = 0
        self.symbol_index = 0

        self.speed = 1.0
        self.density = 0.70
        self.complexity = 0.50
        self.randomness = 0.025
        self.font_size = 22

        self.min_trail = 6
        self.max_trail = 18

    @property
    def palette_name(self):
        return list(PALETTES.keys())[self.palette_index]

    @property
    def palette(self):
        return PALETTES[self.palette_name]

    @property
    def symbol_name(self):
        return list(SYMBOL_SETS.keys())[self.symbol_index]

    @property
    def symbols(self):
        return SYMBOL_SETS[self.symbol_name]

    def random_symbol(self):
        return random.choice(self.symbols)
