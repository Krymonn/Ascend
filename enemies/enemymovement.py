from enemies.enemies import enemies
import pygame
import math
import random

def enemymovement(playerx, playery, colliders,roomxpos,roomypos, dt):

    for enemy in enemies.enemies:
        x=enemy.xpos
        y=enemy.ypos
        if not enemy.seenPlayer:
            Cantsee = False
            for collidergroup in colliders:
                for collider in collidergroup:
                    if collider.clipline(x+enemy.width/2, y+enemy.height/2, playerx+25, playery+25):
                        Cantsee=True
                        break
                if Cantsee: break
            if not Cantsee:
                enemy.seenPlayer=True
        elif enemy.movementType=="Follow":

            distance =  pygame.math.Vector2(playerx+25-x-enemy.width/2, playery+25-y-enemy.height/2).normalize()
            movedenemy = pygame.Rect(enemy.xpos+distance[0]/abs(distance[0]),enemy.ypos+distance[1]/abs(distance[1]),enemy.width, enemy.height)
            collides = False
            for j in range(len(colliders)):
                if movedenemy.collideobjects(colliders[j])!=None:
                    collides=True
                    break
            if not collides:
                enemy.xpos+=distance[0] * enemy.movementspeed * (dt/2)
                enemy.ypos+=distance[1] * enemy.movementspeed * (dt/2)
            else:
                x2 = (distance[0]/abs(distance[0]))
                y2 = (distance[1]/abs(distance[1]))
                xcol = False
                ycol = False
                xenemy = pygame.Rect(enemy.xpos+x2,enemy.ypos,enemy.width, enemy.height) 
                yenemy = pygame.Rect(enemy.xpos,enemy.ypos+y2,enemy.width, enemy.height)
                for j in range(len(colliders)):
                    if xenemy.collideobjects(colliders[j])!=None:
                        xcol=True
                        break
                        
                for j in range(len(colliders)):
                    if yenemy.collideobjects(colliders[j])!=None:
                        ycol=True
                        break
                if not xcol:
                    enemy.xpos+=x2*enemy.movementspeed * (dt/2)
                elif not ycol:
                    enemy.ypos+=y2*enemy.movementspeed * (dt/2)
        if enemy.movementType=="RandomWhenPlayerNotVisible":
            if enemy.dirx==0 and enemy.diry==0:
                enemy.dirx = random.random()*2-1
                enemy.diry = random.random()*2-1
                Wiktor = pygame.Vector2(enemy.dirx, enemy.diry).normalize()
                enemy.dirx, enemy.diry = Wiktor[0], Wiktor[1]
            if enemy.seenPlayer:
                for collidergroup in colliders:
                    for collider in collidergroup:
                        if collider.clipline(x+enemy.width/2, y+enemy.height/2, playerx+25, playery+25):
                            enemy.seenPlayer=False
                            break
                    if not enemy.seenPlayer: break
            else:
                movedenemy = pygame.Rect(enemy.xpos+enemy.dirx/abs(enemy.dirx),enemy.ypos+enemy.diry/abs(enemy.diry),enemy.width, enemy.height)
                collides = False
                for j in range(len(colliders)):
                    if movedenemy.collideobjects(colliders[j])!=None:
                        collides=True
                        break
                if collides:
                    enemy.dirx = random.random()*2-1
                    enemy.diry = random.random()*2-1
                    Wiktor = pygame.Vector2(enemy.dirx, enemy.diry).normalize()
                    enemy.dirx, enemy.diry = Wiktor[0], Wiktor[1]
                else:
                    enemy.xpos+=enemy.dirx * enemy.movementspeed * (dt/2)
                    enemy.ypos+=enemy.diry * enemy.movementspeed * (dt/2)
                
            
            



                

            

                        
            
