import os
os.environ['KANDINSKY_ZOOM_RATIO'] = '3' # set the zoom ratio so the window is visible
import sys
from pathlib import Path

alpha_dir = Path(__file__).resolve().parents[1] / "src" / "alpha-numworks"
sys.path.insert(0, str(alpha_dir))
import mage as alpha

import ion
from kandinsky import fill_rect


class MainScene(alpha.Scene):
    WIDTH = 320 
    HEIGHT = 222
    SIZE = 50
    SPEED = 4
    BACKGROUND = (255, 255, 255)
    SQUARE = (255, 0, 0)

    def __init__(self):
        super().__init__()
        self.x = 100
        self.y = 100
        self.drawn_pos = None

    def update(self, app):
        dx = ion.keydown(ion.KEY_RIGHT) - ion.keydown(ion.KEY_LEFT) # every axes are equals to -1 0 1 
        dy = ion.keydown(ion.KEY_DOWN) - ion.keydown(ion.KEY_UP)
        self.x = max(0, min(self.WIDTH - self.SIZE, self.x + dx * self.SPEED)) # fit the square in the screen
        self.y = max(0, min(self.HEIGHT - self.SIZE, self.y + dy * self.SPEED))

    def render(self):
        pos = (self.x, self.y)
        if pos == self.drawn_pos: # avoid render when nothing had changed
            return

        if self.drawn_pos is None:
            fill_rect(0, 0, self.WIDTH, self.HEIGHT, self.BACKGROUND) # fill the screen on first frame

        fill_rect(self.x, self.y, self.SIZE, self.SIZE, self.SQUARE) # draw square
        if self.drawn_pos is not None:
            old_x, old_y = self.drawn_pos
            if self.x != old_x:
                width = min(abs(self.x - old_x), self.SIZE)
                left = old_x if self.x > old_x else old_x + self.SIZE - width
                fill_rect(left, old_y, width, self.SIZE, self.BACKGROUND)
            if self.y != old_y:
                height = min(abs(self.y - old_y), self.SIZE)
                top = old_y if self.y > old_y else old_y + self.SIZE - height
                fill_rect(old_x, top, self.SIZE, height, self.BACKGROUND)

        self.drawn_pos = pos


if __name__ == "__main__":
    app = alpha.App(True) # debug mode
    app.scenes.push(MainScene())
    app.run()
