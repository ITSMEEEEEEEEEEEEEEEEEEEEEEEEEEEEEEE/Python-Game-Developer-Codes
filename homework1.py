
import pgzrun
import random

WIDTH = 1000
HEIGHT = 700

# CREATE SMILEY FACES
smileys = []

for i in range(50):
    x = random.randint(50, WIDTH - 50)
    y = random.randint(50, HEIGHT - 50)
    size = random.randint(20, 40)

    smileys.append((x, y, size))


def draw():
    screen.fill((0, 0, 0))

    for x, y, size in smileys:
    
        screen.draw.filled_circle((x, y), size, (255, 255, 0))
        screen.draw.circle((x, y), size, (0, 0, 0))

        # TWO BLACK DOT EYES
        screen.draw.filled_circle(
            (x - size // 3, y - size // 4),
            max(2, size // 10),
            (0, 0, 0)
        )

        screen.draw.filled_circle(
            (x + size // 3, y - size // 4),
            max(2, size // 10),
            (0, 0, 0)
        )

        screen.draw.line(
            Rect(x - size // 2, y - size // 5,
                 size, size // 2),
            0, 180,
            (0, 0, 0),
            4
        )


pgzrun.go()

