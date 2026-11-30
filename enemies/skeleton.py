from .bullet import *
from player import stats
import pygame
import math

class skeleton:
    def __init__(self, x, y):
        self.xpos=x
        self.ypos=y
    maxhealth = 60
    health=maxhealth
    beenhit = False
    bodyDamage = 10
    width=50
    height=50
    color = (180,180,180)
    seenPlayer=False
    movementType="RandomWhenPlayerNotVisible"
    movementspeed = 0.2
    shotcooldown = 1500
    shottimer = 0
    dirx = 0
    diry = 0

    # action = funkcja tu sie bede odwolywal do zombie i mowil mu jak ma sie zachowywac
    attack=1
    def action(self, roomxpos, roomypos, colliders, playerx, playery, dt):
        x = self.xpos + roomxpos+self.width/2
        y = self.ypos + roomypos+self.height/2

        if self.seenPlayer:
            if(self.shottimer<self.shotcooldown):
                self.shottimer+=dt
            elif self.shottimer>=self.shotcooldown:
                x2 = playerx+25-x
                y2 = playery+25-y
                self.shottimer-=self.shotcooldown
                dirs = pygame.math.Vector2(playerx+25-x, playery+25-y).normalize()
                if(x!=0 and y!=0):
                    rot = math.degrees(math.atan(x2/y2))
                elif(x==0):
                    rot=0
                elif(y==0):
                    if(x>=0):
                        rot=270
                    else:
                        rot=90
                if(y2>0):
                    rot += 180
                texture = pygame.transform.rotate(pygame.transform.scale(pygame.image.load('assets/arrow.png'), (40,40)), rot).convert_alpha()
                w = texture.get_width()
                h = texture.get_height()
                hitboxX = self.xpos+self.width/2+(dirs[0]*(self.width/2))-dirs[0]*20
                hitboxy = self.ypos+self.height/2+(dirs[1]*(self.height/2))-dirs[1]*20
                bullets.append(bullet(texture, self.xpos+self.width/2-w/2, self.ypos+self.height/2-h/2, dirs, "rect", [hitboxX-3,hitboxy-3,6,6], 0.6, "linear", 10, 'Remove', None))

                


