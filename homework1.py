import pgzrun

WIDTH = 600
HEIGHT = 500


def draw():
    screen.clear()
    screen.fill("lightblue")

    screen.draw.filled_circle((300, 250) , 150, "yellow")

    screen.draw.filled_circle((245, 210), 20, "black")

    screen.draw.filled_circle((355, 210), 20, "black")

    screen.draw.line((230, 290) , (260, 320), "black")
    screen.draw.line((260, 320) , (300, 330), "black")
    screen.draw.line((300, 330) , (340, 320), "black")
    screen.draw.line((340, 320) , (370, 290), "black")

pgzrun.go()













