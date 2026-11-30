from player import playercache
from player import stats
from enemies.enemies import enemies

import math
import pygame

class attacks:
    cooldown = 0
    attacking = False
    atkdir = [0,0]
    atkpos = [0,0]
    hitboxpos = [0,0]
    hitboxdir = [0,0]

    attack1distance=[0,0]
    rotate=0
    sword = pygame.transform.scale(pygame.image.load('assets/sword.png'), (80,80))
    tempsword = 0
    tempwidth = 80
    tempheight = 80
    returning = True




    def attackSetup(x, y):
        Player = stats.Player
        for i in range(len(enemies.enemies)):
            enemies.enemies[i].beenhit = False
        attacks.returning=True
        attacks.attack1distance[0] =0
        attacks.attack1distance[1]=0
        attacks.attacking=True
        attacks.cooldown=0
        playerx=playercache.cache.screenplayerx
        playery=playercache.cache.screenplayery
        x2 = x-playerx-25
        y2 = y-playery-25
        attacks.hitboxpos = [0,0]
        attacks.hitboxdir = [0,0]

        dzielnik = (x*x)+(y*y)
        if(x2!=0 and y2!=0):
            rot = math.degrees(math.atan(x2/y2))
        elif(x2==0):
            rot=0
        elif(y2==0):
            if(x>=0):
                rot=270
            else:
                rot=90

        if(y2>0):
            rot += 180

        dirs = (pygame.math.Vector2(x,y)-pygame.math.Vector2(playerx+25, playery+25)).normalize()
        dirx = dirs[0]
        diry = dirs[1]
        attacks.atkdir[0]=dirx
        attacks.atkdir[1]=diry
        attacks.hitboxdir[0]=dirx
        attacks.hitboxdir[1]=diry
        
        if(Player.currentAtkType==0):
            attacks.tempsword = pygame.transform.rotate(pygame.transform.scale(attacks.sword, (80*Player.attacksize, 80*Player.attacksize)), rot)
            attacks.tempwidth = attacks.tempsword.get_width()
            attacks.tempheight = attacks.tempsword.get_height()

            attacks.atkpos[0]=25-((attacks.tempwidth/2))
            attacks.atkpos[1]=25-((attacks.tempheight/2))
        elif(Player.currentAtkType==1):
            rot = rot-60      
            offset = pygame.Vector2.from_polar((80, (rot-90)))
            #print("offset: ",offset[0])
            
            attacks.atkpos[0]=(25-40)+offset[0]
            attacks.atkpos[1]=(25-40)+offset[1]
            attacks.tempsword = pygame.transform.rotate(pygame.transform.scale(attacks.sword, (80*Player.attacksize, 80*Player.attacksize)), rot)

        

        
        attacks.rotate = rot

    def attack1(dt):
        Player = stats.Player
        xdist = attacks.attack1distance[0]
        ydist = attacks.attack1distance[1]
        xmovement=0
        ymovement=0
        if (xdist*xdist)+(ydist*ydist)<40000*Player.attacksize:
            xmovement = attacks.atkdir[0]*(Player.atkspeed*dt)
            attacks.atkpos[0] += xmovement
            ymovement = attacks.atkdir[1]*(Player.atkspeed*dt)
            attacks.atkpos[1] += ymovement
            attacks.attack1distance[0] += abs(xmovement)
            attacks.attack1distance[1] += abs(ymovement)
            attacks.hitboxpos[0] += xmovement
            attacks.hitboxpos[1] += ymovement
        if (xdist*xdist)+(ydist*ydist)>10000*Player.attacksize and attacks.returning:
            attacks.returning=False
            attacks.atkdir[0] = attacks.atkdir[0]*-1
            attacks.atkdir[1] = attacks.atkdir[1]*-1
        if(xdist*xdist)+(ydist*ydist)>=40000*Player.attacksize:
            attacks.attacking=False
        return [attacks.hitboxpos[0]+attacks.hitboxdir[0]*Player.attacksize*50, attacks.hitboxpos[1]+attacks.hitboxdir[1]*Player.attacksize*50]

    def attack2(dt):
        Player = stats.Player
        
        attacks.attack1distance[0]+=Player.atkspeed*(dt/2)
        if(attacks.attack1distance[0]<=120):
            attacks.rotate+=Player.atkspeed*(dt/2)
        else:
            attacks.rotate-=Player.atkspeed*(dt/2)

        if attacks.attack1distance[0]>=120 and attacks.returning:
            attacks.returning = False
            for i in range(len(enemies.enemies)):
                enemies.enemies[i].beenhit = False
            

        if attacks.attack1distance[0]>=240:
            attacks.attacking=False
        

        offset = pygame.Vector2.from_polar((80, 180-(attacks.rotate-90)))


        attacks.tempsword = pygame.transform.rotate(pygame.transform.scale(attacks.sword, (80*Player.attacksize, 80*Player.attacksize)), attacks.rotate)
        attacks.tempwidth = attacks.tempsword.get_width()
        attacks.tempheight = attacks.tempsword.get_height()
        attacks.atkpos[0]=25-((attacks.tempwidth/2))+offset[0]
        attacks.atkpos[1]=25-((attacks.tempheight/2))+offset[1]
        
        return [offset[0]+(offset[0]/2)*Player.attacksize, offset[1]+(offset[1]/2)*Player.attacksize]

        

    attacklist = [attack1, attack2]



