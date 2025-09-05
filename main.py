# to set up python for this demo:
#   sudo apt install python
#   curl https://pyenv.run | bash
# (add what it tells you to ~/.bashrc)
#   pyenv install 3.11.7
#   pyenv virtualenv 3.11.7 my-pygame-env
# (navigate to project folder)
#   pyenv local my-pygame-env
#   pip install pygame
import pygame as pg

# VARS
WIDTH  = 800
HEIGHT = 600

pg.init()
win = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Hello World")

clock = pg.time.Clock()
running = True

while running:
    clock.tick(60) # limit framerate

    # check for quit (red X) events
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    win.fill((0, 0, 255))

    # draw call
    pg.display.flip()

pg.quit()
