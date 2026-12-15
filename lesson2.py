import ctypes
try:
    ctypes.windll.shcore.SetProcessDPIAwareness(1)
except:
    ctypes.windll.user32.SetProcessDPIAware()

import pgzrun

WIDTH = 1000
HEIGHT = 600

SKY = (7, 9, 35)
GROUND = (0, 70, 20)

TREE_1 = (0, 145, 0)
TREE_2 = (0, 125, 0)
TREE_3 = (0, 105, 0)

BARK = (92, 52, 20)

HOUSE = (151, 76, 16)
ROOF = (112, 48, 4)

DOOR = (77, 35, 5)

WINDOW  = (255, 237, 92)

FENCE = (184, 132, 67)

SMOKE = (145, 145, 140)

MOON = (245, 245, 218)

STARS = (220, 225, 240)

FIREFLY = (255, 344, 60)

def rectangle (x,y, width, height , color):
    for yy in range (int(y + height)):
        screen.draw.line((int(x), yy), (int(x + width), yy), color)
def triangle(x1, y1, x2, y2, x3, y3, color):
    top = min(y1, y2, y3)
    bottom = max(y1, y2, y3)

    for y in range(int(top), int(bottom) +1):
        points = []

     if y1 != y3:
        if min(y1, y2) <= y <= max(y1, y2):
            x = x1 + (y - y1) * (x2 - x1) /(y2 - y1)
            points.append(x)


























































































































































