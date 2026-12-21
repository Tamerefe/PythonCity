"""Low-resolution isometric tiles for the PythonCity waterfront."""
from random import Random

from PyQt5.QtCore import QPoint, Qt
from PyQt5.QtGui import QColor, QPainter, QPixmap, QPolygon


WIDTH, HEIGHT = 480, 276
INK = "#303040"
SEA, RIPPLE, FOAM = "#68a6ab", "#88bfbb", "#b8d5be"
PAPER, SAND, CLAY = "#ffedc5", "#e2be94", "#b57862"
GRASS, LEAF, PINE = "#b9c77f", "#709466", "#406457"
RED, PEACH, GOLD = "#c75d50", "#ed9272", "#f4bf57"
BLUE, SLATE, GLASS = "#638398", "#48566b", "#9accc5"

# Ground centres, back to front. The central lot is a public square.
LOTS = [
    ("6", 240, 72), ("1", 171, 106), ("3", 309, 106),
    ("4", 102, 140), ("7", 378, 140), ("2", 171, 174),
    ("5", 309, 174), ("8", 240, 208),
]


class Waterfront:
    def __init__(self):
        self.image = QPixmap(WIDTH, HEIGHT)
        self.image.fill(QColor(SEA))
        self.p = QPainter(self.image)
        self.p.setPen(Qt.NoPen)
        self.ground()
        self.p.end()
        self.sprites = {}
        for key, x, y in LOTS:
            tile = QPixmap(112, 108)
            tile.fill(Qt.transparent)
            self.p = QPainter(tile)
            self.p.setPen(Qt.NoPen)
            self.p.translate(56, 80)
            self.building(key)
            self.p.end()
            self.sprites[key] = tile

    def rect(self, x, y, w, h, color):
        self.p.fillRect(x, y, w, h, QColor(color))

    def poly(self, color, *points):
        self.p.setBrush(QColor(color))
        self.p.drawPolygon(QPolygon([QPoint(x, y) for x, y in points]))

    def diamond(self, x, y, radius, color):
        self.poly(color, (x-radius, y), (x, y-radius//2),
                  (x+radius, y), (x, y+radius//2))

    def tree(self, x, y):
        self.diamond(x, y, 9, LEAF)
        self.rect(x-2, y-15, 4, 16, INK)
        self.rect(x-1, y-10, 2, 10, CLAY)
        for dx, dy, size, color in [(0, 0, 10, INK), (0, -1, 9, PINE),
                                    (-1, -3, 7, LEAF), (-3, -5, 4, GRASS)]:
            self.rect(x+dx-size, y-16+dy-size+3, size*2, size*2-6, color)
            self.rect(x+dx-size+3, y-16+dy-size, size*2-6, size*2, color)

    def ground(self):
        rng = Random(82)
        for _ in range(430):
            x, y = rng.randrange(WIDTH), rng.randrange(HEIGHT)
            self.rect(x, y, rng.randrange(2, 11), 1, rng.choice([RIPPLE, RIPPLE, FOAM]))
        for dy, radius, color in [(10, 228, FOAM), (8, 226, INK), (6, 224, CLAY),
                                  (0, 226, INK), (0, 224, PAPER), (0, 218, SAND)]:
            self.diamond(240, 140+dy, radius, color)
        for _, x, y in LOTS:
            self.diamond(x, y, 61, CLAY)
            self.diamond(x, y-1, 61, PAPER)
            self.diamond(x, y-2, 57, GRASS)
            for dx in (-46, 43):
                self.rect(x+dx, y-4, 2, 5, PINE)
                self.rect(x+dx-1, y-5, 4, 2, rng.choice([RED, GOLD, PAPER]))
                self.rect(x+dx+3, y-2, 2, 3, LEAF)
        for i in range(13):
            x, y = 309+i*5, 218+i*2
            self.poly(INK, (x-12, y+5), (x+10, y-6), (x+16, y-2), (x-6, y+9))
            self.poly(CLAY, (x-11, y+5), (x+10, y-5), (x+15, y-2), (x-6, y+8))
            self.poly(SAND, (x-11, y+5), (x+10, y-5), (x+12, y-4), (x-9, y+6))
        for x, y in [(318, 221), (341, 210), (360, 238), (382, 227)]:
            self.rect(x-2, y, 5, 11, INK)
            self.rect(x-1, y, 3, 8, CLAY)
            self.rect(x-2, y, 5, 2, PAPER)
        for i in range(-3, 4):
            for side in (-1, 1):
                self.diamond(240+i*12, 140+side*i*6, 5, PAPER)
        for x, y in [(119, 98), (359, 98), (66, 149), (412, 150),
                     (122, 181), (358, 181), (186, 212), (295, 211)]:
            self.tree(x, y)
        for dy, radius, color in [(3, 28, INK), (1, 28, CLAY), (0, 27, PAPER), (0, 22, SEA)]:
            self.diamond(240, 140+dy, radius, color)
        self.rect(237, 127, 6, 14, BLUE)
        self.diamond(240, 128, 12, INK)
        self.diamond(240, 127, 12, PAPER)
        self.diamond(240, 126, 9, RIPPLE)
        for x in (232, 239, 246):
            self.rect(x, 129, 2, 10, FOAM)
        for x, y in [(52, 67)]:
            self.poly(INK, (x-13, y), (x+15, y), (x+9, y+6), (x-7, y+6))
            self.rect(x-9, y+1, 20, 2, RED)
            self.rect(x, y-21, 1, 21, INK)
            self.poly(PAPER, (x-1, y-20), (x-1, y-2), (x-10, y-2))
            self.poly(GOLD, (x+2, y-15), (x+2, y-2), (x+11, y-2))

    def building(self, key):
        if key == "8":
            self.robot()
            return
        roof, wall, height = {
            "1": (RED, PEACH, 32), "2": (RED, SAND, 24), "3": (SLATE, PAPER, 32),
            "4": (PEACH, PAPER, 23), "5": (PINE, FOAM, 25), "6": (CLAY, PEACH, 29),
            "7": (BLUE, PAPER, 29),
        }[key]
        self.diamond(3, 1, 47, LEAF)
        self.diamond(0, 0, 44, INK)
        self.diamond(0, -1, 43, SAND)
        h = -height
        self.poly(INK, (-39, -1), (-39, h), (39, h), (39, -1), (0, 19))
        self.poly(wall, (-37, -2), (-37, h), (0, h), (0, 17))
        self.poly(CLAY, (0, 17), (0, h), (37, h), (37, -2))
        for i in range(3):
            x = 5+i*11
            y = 11-x//2
            for j in range(8):
                self.rect(x+j, y-j//2-13, 1, 13, INK)
                self.rect(x+j, y-j//2-12, 1, 10, GOLD if key in "124" else GLASS)
            self.rect(x+3, y-15, 1, 12, SLATE)
        for x in range(-34, -4):
            y = 17+x//2
            door = -18 <= x <= -9
            self.rect(x, y-17, 1, 17 if door else 12, INK)
            if x not in (-34, -25, -19, -18, -9, -5):
                self.rect(x, y-15, 1, 14 if door else 8, SLATE if door else GLASS)
        self.rect(-12, 4, 2, 2, GOLD)
        for offset, radius, color in [(2, 42, INK), (0, 42, INK), (0, 40, roof), (-1, 34, SAND)]:
            self.diamond(0, h+offset, radius, color)
        if key in "346":
            self.poly(INK, (-42, h), (-21, h-28), (21, h-28), (42, h), (0, h+21))
            self.poly(roof, (-40, h), (-20, h-26), (20, h-26), (0, h+19))
            self.poly(CLAY if key != "3" else BLUE, (20, h-26), (40, h), (0, h+19))
            self.poly(SAND, (-40, h), (-20, h-26), (0, h+19))
        if key == "4":
            self.rect(14, h-32, 7, 16, INK)
            self.rect(15, h-31, 5, 14, CLAY)
            self.rect(13, h-33, 9, 3, RED)
        if key in "124":
            for i in range(8):
                x = -41+i*5
                y = h+22+x//2
                color = PAPER if i%2 else roof
                self.poly(color, (x, y), (x+5, y+2), (x+5, y+9), (x, y+7))
                self.rect(x, y+7, 5, 1, INK)
        if key == "1":
            for i in range(9):
                self.rect(2+i*4, h+19-i*2, 2, 2, GOLD)
            for i in range(3):
                self.rect(6+i*10, -1-i*5, 2, 6, RED)
        if key == "6":
            self.rect(-10, h-27, 21, 28, INK)
            self.rect(-9, h-26, 19, 26, SAND)
            self.poly(INK, (-14, h-24), (0, h-35), (15, h-24))
            self.poly(RED, (-11, h-25), (0, h-33), (11, h-25))
        if key == "7":
            self.rect(15, h-34, 2, 28, INK)
            self.rect(17, h-34, 12, 8, RED)
            self.rect(17, h-31, 12, 2, PAPER)
        signs = {
            "1": ["#########", "#.#.#.#.#", "#########", "#..#.#..#", "#..#.#..#", "#########", "#.#.#.#.#", "#########"],
            "2": ["#.#.#..##", "#.#.#.###", "#####.###", "..#...###", "..#....##", "..#....#.", "..#....#.", "..#....#."],
            "3": ["###...###", "#..###..#", "#...#...#", "#...#...#", "#...#...#", "#########", "...###..."],
            "4": ["....#....", "..#####..", ".#######.", "#########", ".#.#.#.#.", ".#######.", "..#####.."],
            "5": ["...###...", "...###...", "#########", "#########", "#########", "...###...", "...###..."],
            "6": ["..#####..", ".#..#..#.", "#...#...#", "#...###.#", "#.......#", ".#.....#.", "..#####.."],
            "7": ["..#####..", ".#.#.#.#.", "#..#.#..#", "#########", "#..#.#..#", ".#.#.#.#.", "..#####.."],
        }
        top = h-21 if key == "6" else h-14
        self.rect(-12, top-3, 25, 22, INK)
        self.rect(-11, top-2, 23, 19, PAPER)
        for row, line in enumerate(signs[key]):
            for col, pixel in enumerate(line):
                if pixel == "#":
                    self.rect(-9+col*2, top+row*2, 2, 2, RED if key in "45" else INK)

    def robot(self):
        self.diamond(0, 0, 39, PINE)
        self.diamond(0, -2, 37, SAND)
        for x in (-12, 4):
            self.rect(x, -10, 9, 14, INK)
            self.rect(x+1, -9, 7, 10, BLUE)
        self.rect(-20, -23, 41, 10, INK)
        self.rect(-13, -26, 27, 20, INK)
        self.rect(-11, -25, 23, 17, PAPER)
        self.rect(-5, -20, 10, 5, RED)
        self.rect(-3, -15, 6, 2, RED)
        self.rect(-1, -55, 2, 10, INK)
        self.rect(-3, -57, 6, 6, RED)
        self.rect(-20, -46, 40, 22, INK)
        self.rect(-18, -44, 36, 18, PAPER)
        self.rect(-16, -42, 30, 13, SLATE)
        for x in (-10, 5):
            self.rect(x, -39, 3, 6, FOAM)
