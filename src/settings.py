import random

FPS = 60

BACKGROUND = (0, 5, 0)
BASE_COLOR = (0, 255, 45)
HEAD_COLOR = (190, 255, 200)

FONT_SIZE = 22

MIN_SPEED = 1.0
MAX_SPEED = 4.0

MIN_TRAIL = 6
MAX_TRAIL = 18

DENSITY = 0.70

SYMBOLS = (
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "abcdefghijklmnopqrstuvwxyz"
    "0123456789"
    "!@#$%^&*()-_=+[]{}<>?/\\|"
    "アイウエオカキクケコサシスセソ"
    "タチツテトナニヌネノハヒフヘホ"
    "マミムメモヤユヨラリルレロワン"
    "あいうえおかきくけこさしすせそ"
    "水火風土龍神月星"
)


def random_symbol():
    return random.choice(SYMBOLS)
