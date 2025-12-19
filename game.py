import pygame 
from constant import *
from enemy import Enemy
from player import Player 

class Game:

    def __init__(self) :

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Mon premier jeu")

        self.background_image = pygame.image.load('assets\images/background.jpg')
        self.background_image = pygame.transform.scale(self.background_image , (SCREEN_WIDTH,SCREEN_HEIGHT))

        #créer le joueur 
        self.player = Player()

        #créer un ennemi
        self.all_enemies = pygame.sprite.Group()
        self.all_enemies.add(Enemy())
        self.all_enemies.add(Enemy())
        self.all_enemies.add(Enemy())

        #créer un score
        self.score = 0
        self.font = pygame.font.Font(None , 30)

        self.running= True
        #maintenir allumer la fenetre du jeu 


    def colision(self) :
        if pygame.sprite.groupcollide(self.player.all_projectiles , self.all_enemies , True , True) :
            print ("ennemi touché")
            self.score += 1
            self.all_enemies.add(Enemy())

        if pygame.sprite.spritecollide(self.player , self.all_enemies , False) :
            print("le joueur est touché ! Game Over")
            self.running = False
            print (f"Votre score est de : {self.score}")
    def keyboard(self) :
        keys = pygame.key.get_pressed()

        if keys[pygame.K_RIGHT]:
            self.player.moove_right()
        if keys[pygame.K_LEFT] :
            self.player.moove_left()
        if keys[pygame.K_UP] :
            self.player.moove_up()
        if keys[pygame.K_DOWN]:
            self.player.moove_down()




    def run(self) :
        clock = pygame.time.Clock()
        while self.running :
                

                self.colision()
                for projectile in self.player.all_projectiles :
                    projectile.move()

                for enemy in self.all_enemies :
                    enemy.move()
                
                clock.tick(60)
                self.keyboard()

                self.screen.blit(self.background_image , (0,0))

                score_text = self.font.render(f"Score: {self.score}" , True , (255,255,255))
                self.screen.blit(score_text , (10,10))
                self.all_enemies.draw(self.screen)
                self.player.all_projectiles.draw(self.screen)
                self.screen.blit(self.player.image , self.player.rect)
                pygame.display.flip()

                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            self.player.launch_projectile()

                    if event.type == pygame.QUIT:
                        print("fermeture du jeu")
                        running = False
                        pygame.quit()
                        exit()