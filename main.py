from pygame import *

back = (36, 210, 71)
wight = 600
hihgt = 500
win = display.set_mode((wight, hihgt))
win.fill(back)
FPS = 60
game = True
clock = time.Clock()
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False







    display.update()
    clock.tick(FPS)