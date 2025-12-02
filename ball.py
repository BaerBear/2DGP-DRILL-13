import common
from pico2d import *
import random


class Ball:
    image = None
    def __init__(self):
        self.x = random.randint(50, common.court.w - 1 - 50)
        self.y = random.randint(50, common.court.h - 1 - 50)
        if Ball.image is None:
            Ball.image = load_image('ball21x21.png')
            self.hw = Ball.image.w // 2
            self.hh = Ball.image.h // 2

    def draw(self):
        self.image.draw(self.x, self.y)

    def get_bb(self):
        return self.x - self.hw, self.y - self.hh, self.x + self.hw, self.y + self.hh