import common
from pico2d import *
import random

import game_world


class Ball:
    image = None
    def __init__(self):
        self.x = random.randint(50, common.court.w - 1 - 50)
        self.y = random.randint(50, common.court.h - 1 - 50)
        self.hw, self.hh = 0, 0
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
            self.hw = Ball.image.w // 2
            self.hh = Ball.image.h // 2

    def draw(self):
        sx = self.x - common.court.window_left
        sy = self.y - common.court.window_bottom
        self.image.draw(sx, sy)

    def get_bb(self):
        return self.x - self.hw, self.y - self.hh, self.x + self.hw, self.y + self.hh

    def update(self):
        pass

    def handle_collision(self, group, other):
        if group == "공과 소년":
            game_world.remove_object(self)
