import pygame
import random
import time
from pygame.locals import *
from pygame.locals import (
    K_w, K_s , K_d, K_a, K_ESCAPE, QUIT, KEYDOWN
)
ts = time.time()
clock = pygame.time.Clock()
t=0
pygame.init()
width = 800
height = 600

screen = pygame.display.set_mode((width,height))
screen2 = pygame.display.set_mode((width,height))
running = True

class Player(pygame.sprite.Sprite):
    def __init__(self, speed):
        super(Player, self).__init__()
        self.speed = speed
        self.surf = pygame.image.load("Images/Jet.png").convert()  # vazw tin eikona gia xaraktira
        self.surf.set_colorkey((255, 255, 255), RLEACCEL)  # vgazw to aspro fonto
        self.rect = self.surf.get_rect()

    def update(self, pressed_keys):
        if pressed_keys[K_w]:
            self.rect.move_ip(0, -self.speed)
        if pressed_keys[K_s]:
            self.rect.move_ip(0, self.speed)
        if pressed_keys[K_d]:
            self.rect.move_ip(self.speed, 0)
        if pressed_keys[K_a]:
            self.rect.move_ip(-self.speed, 0)

        if self.rect.top <= 0 :
            self.rect.top = 0
        if self.rect.bottom >= height:
            self.rect.bottom = height
        if self.rect.left <= 0:
            self.rect.left = 0
        if self.rect.right >= width :
            self.rect.right = width


class Cloud(pygame.sprite.Sprite):
    def __init__(self):
        super(Cloud, self).__init__()
        self.surf = pygame.image.load("Images/Cloud.png").convert()
        self.surf.set_colorkey((0,0,0), RLEACCEL)
        self.rect = self.surf.get_rect(center=((width+50),random.randint(0,height)))

    def update(self):
        self.rect.move_ip(-5,0)
        if self.rect.right <= 0:
            Cloud.kill(self)
            print("del")

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super(Enemy, self).__init__()
        self.surf = pygame.image.load("Images/Rocket.png").convert()
        self.surf.set_colorkey((255, 255, 255), RLEACCEL)
        self.rect = self.surf.get_rect(center=((width+50),random.randint(0,height)))

    def update(self):
        self.rect.move_ip(-5,0)
        if self.rect.right <= 0:
            Enemy.kill(self)
            print("del")

player = Player(10)
cloud = Cloud()
enemy = Enemy()



addenemy = pygame.USEREVENT + 1
addcloud = pygame.USEREVENT + 1

pygame.time.set_timer(addcloud, 1000)
pygame.time.set_timer(addenemy, 2000)

enemies = pygame.sprite.Group()
clouds = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()

all_sprites.add(player)

while running:
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                running = False
        if event.type == addcloud:
            new_cloud = Cloud()
            clouds.add(new_cloud)
            all_sprites.add(new_cloud)
        if event.type == addenemy:
            new_enemy = Enemy()
            enemies.add(new_enemy)
            all_sprites.add(new_enemy)

    pressed_keys = pygame.key.get_pressed()
    player.update(pressed_keys)
    clouds.update()
    enemies.update()
    te = time.time()
    t = round(te - ts, 1)
    font1 = pygame.font.SysFont("tahoma", 30, True, False)
    time1 = font1.render("Seconds: " + str(t), True, (0, 0, 0))
    screen.fill((179, 216, 255))

    for items in all_sprites:
        screen.blit(items.surf, items.rect)
        screen.blit(time1, (0, 0))
    if pygame.sprite.spritecollideany(player , enemies):
        player.kill()
        print("GAMEOVER")



    pygame.display.flip()
    clock.tick(60)