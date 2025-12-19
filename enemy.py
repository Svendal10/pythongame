import pygame 
import random 
from constant import *

class Enemy(pygame.sprite.Sprite):

    def __init__(self,):
        super().__init__()
        self.image = pygame.image.load("assets\images/bat.png")
        self.image = pygame.transform.scale(self.image, (100, 100))
        self.rect = self.image.get_rect()
        self.rect.x = SCREEN_WIDTH - 50 + random.randint(10,1000)
        self.rect.y = GAME_FLOOR - random.randint(0,150)
        
    def respawn(self):
        self.rect.x = SCREEN_WIDTH + random.randint(10,1000)
        self.rect.y = GAME_FLOOR - random.randint(0,150)

        
    def move(self):
        self.rect.x -= 5
        if self.rect.x <= 0 : 
            self.respawn()