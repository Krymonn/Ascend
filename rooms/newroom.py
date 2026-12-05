from .roomdata import rooms
from player import stats
from player import playercache
import random
import pygame
from enemies.enemies import enemies
from objectsentities.objectlist import *
from enemies.bullet import bullets
from render.Collisions.colliders import *


def newroom(newroomtype, collideddoor, currentroomy, currentroomx, currentroomtype):
    enemies.enemies = []
    enemies.enemypos = []

    matchingdoor = 0
    newroomdoors = rooms[newroomtype][5]
    collideddoortype = 0
    newdoors = []
    bullets.clear()
    xcolliders.clear()
    ycolliders.clear()

    playercache.cache.objects = []
    match(collideddoor[1]):
        case "L":
            stats.Player.posx -= 375
            playercache.cache.currentroomx = currentroomx-rooms[newroomtype][1]

            for i in range(len(newroomdoors)):
                if newroomdoors[i][1]=="R":
                    newdoors.append(newroomdoors[i][0])
            ktorydoor = random.randint(0,len(newdoors)-1)
            playercache.cache.currentroomy = currentroomy+(collideddoor[0][1]-newdoors[ktorydoor][1])  
            playercache.cache.lastdoor = newdoors[ktorydoor]          
        case "R":
            stats.Player.posx += 375
            playercache.cache.currentroomx = currentroomx+rooms[currentroomtype][1]
            for i in range(len(newroomdoors)):
                if newroomdoors[i][1]=="L":
                    newdoors.append(newroomdoors[i][0])
            ktorydoor = random.randint(0,len(newdoors)-1)
            playercache.cache.currentroomy = currentroomy+(collideddoor[0][1]-newdoors[ktorydoor][1])
            playercache.cache.lastdoor = newdoors[ktorydoor]     
        case "T":
            stats.Player.posy -= 375
            playercache.cache.currentroomy = currentroomy-rooms[newroomtype][2]
            for i in range(len(newroomdoors)):
                if newroomdoors[i][1]=="B":
                    newdoors.append(newroomdoors[i][0])
            ktorydoor = random.randint(0,len(newdoors)-1)
            playercache.cache.currentroomx = currentroomx+(collideddoor[0][0]-newdoors[ktorydoor][0])  
            playercache.cache.lastdoor = newdoors[ktorydoor]  
        case "B":
            stats.Player.posy += 375
            playercache.cache.currentroomy = currentroomy+rooms[currentroomtype][2]
            for i in range(len(newroomdoors)):
                if newroomdoors[i][1]=="T":
                    newdoors.append(newroomdoors[i][0])
            ktorydoor = random.randint(0,len(newdoors)-1)
            playercache.cache.currentroomx = currentroomx+(collideddoor[0][0]-newdoors[ktorydoor][0])    
            playercache.cache.lastdoor = newdoors[ktorydoor] 



    #losowanie objektów
    ileobiektow = random.randint(0,rooms[newroomtype][7])
    
    ilezrobiono = 0
    while ilezrobiono<ileobiektow:

        collides=False
        x,y = random.randint(150, rooms[newroomtype][1]-150), random.randint(150, rooms[newroomtype][2]-150)

        ktoryobiekt = random.randint(0,100)
        for i in range(len(objectRNG)):
            if ktoryobiekt<=objectRNG[i]:
                ktoryobiekt = i
                break
        chosenObject = objects[ktoryobiekt](x, y)
        objekt = pygame.Rect((x,y,chosenObject.width, chosenObject.height))
        for objekt2 in playercache.cache.objects:
            print(objekt2.posx, objekt2.posy, objekt2.width, objekt2.height)
            if(objekt.collideobjects([(objekt2.posx, objekt2.posy, objekt2.width, objekt2.height)])!=None):
                collides=True
                break
        if collides==False:
            for door in rooms[newroomtype][5]:
                if objekt.colliderect([door[0][0]-100, door[0][1]-100, 200,200]):
                    collides=True
                    break
        if collides:
            continue
        if(objekt.collideobjects(rooms[newroomtype][6])==None or objekt.collideobjects(rooms[newroomtype][3])!=None or objekt.collideobjects(rooms[newroomtype][4])!=None):
            continue
        else:
            ilezrobiono += 1
            playercache.cache.objects.append(chosenObject)
            ycolliders.extend([pygame.Rect(x+1, y, chosenObject.width-2, 1), pygame.Rect(x+1, y+chosenObject.height, chosenObject.width-2, 1)])
            xcolliders.extend([pygame.Rect(x, y+1, 1, chosenObject.height-2), pygame.Rect(x+chosenObject.width, y+1, 1, chosenObject.height-2)])


    # losowanie pozycji mobów
    ilemobów = random.randint(0+int(stats.Player.difficulty),rooms[newroomtype][7]+int(stats.Player.difficulty))

    #roomsurface = rooms[newroomtype][6]
    for i in range(ilemobów):
        notCreated=True
        while notCreated:
            collides = False
            ktoryEnemy = random.randint(0, len(enemies.enemytypes[stats.Player.difficultyLevel])-1)
            x,y = random.randint(150, rooms[newroomtype][1]-150), random.randint(150, rooms[newroomtype][2]-150)
            enemy = pygame.Rect((x,y,enemies.enemytypes[stats.Player.difficultyLevel][ktoryEnemy].width, enemies.enemytypes[stats.Player.difficultyLevel][ktoryEnemy].height))
            for objekt2 in playercache.cache.objects:
                if(enemy.collideobjects([(objekt2.posx, objekt2.posy, objekt2.width, objekt2.height)])!=None):
                    collides=True
                    break
            if collides==False:
                for door in rooms[newroomtype][5]:
                    if enemy.colliderect([door[0][0]-100, door[0][1]-100, 200,200]):
                        collides=True
                        break
            if collides:
                continue
            if(enemy.collideobjects(rooms[newroomtype][6])==None or enemy.collideobjects(rooms[newroomtype][3])!=None or enemy.collideobjects(rooms[newroomtype][4])!=None):
                continue
            else:
                notCreated=False
                enemies.enemies.append(enemies.enemytypes[stats.Player.difficultyLevel][ktoryEnemy](x,y))

    playercache.cache.paused=True

    stats.Player.difficulty+=0.5
    if(stats.Player.difficulty>=6):
        stats.Player.difficultyLevel+=1
        

    playercache.cache.roomcomplete = False
    playercache.cache.pausetime=0
    playercache.cache.currentroomtype = newroomtype
    playercache.cache.roomsurf = rooms[newroomtype][0]().convert()
    