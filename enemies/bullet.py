from player import stats
import pygame

bullets = []

def linear(self, dt):
    self.x+=self.dirs[0]*self.speed*(dt/2)
    self.y+=self.dirs[1]*self.speed*(dt/2)
    self.hitbox[0]+=self.dirs[0]*self.speed*(dt/2)
    self.hitbox[1]+=self.dirs[1]*self.speed*(dt/2)

def damagecol(self):
    stats.Player.health -= self.damage

    

class bullet:
    def __init__(self, texture, x, y, dirs, hitboxtype, hitbox, speed, movementType, damage, col, maxdistance):
        self.texture=texture
        self.width=self.texture.get_width()
        self.height=self.texture.get_height()
        self.x=x
        self.y=y
        self.dirs=dirs
        self.hitboxtype=hitboxtype
        self.hitbox=hitbox
        self.speed=speed
        self.maxdistance = maxdistance
        if(movementType=="linear"):
            self.movement=linear
        elif(movementType=="follow"):
            pass
        self.damage = damage

        self.onCol = col
        self.onPlayerCol = damagecol