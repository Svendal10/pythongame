import pygame 
from constant import *
from projetctile import Projectile

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("assets\images/player.png") 
        self.image = pygame.transform.scale(self.image,(PLAYER_WIDTH,PLAYER_HEIGHT))
        self.rect = self.image.get_rect()
        self.rect.x = 100
        self.rect.y = GAME_FLOOR
        self.speed = 15

        self.all_projectiles = pygame.sprite.Group()

    def launch_projectile(self):
        new_projectile = Projectile(self.rect.x, self.rect.y)
        self.all_projectiles.add(new_projectile)

    def moove_right(self):
        if self.rect.x + self.speed + PLAYER_WIDTH < SCREEN_WIDTH :
            self.rect.x += self.speed

    def moove_left(self):
        if self.rect.x - self.speed > 0 :
            self.rect.x -= self.speed

    def moove_up(self) :
        if self.rect.y - self.speed >0 :
            self.rect.y -= self.speed

    def moove_down(self) :
        if self.rect.y + self.speed  < GAME_FLOOR :
            self.rect.y += self.speed