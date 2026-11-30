import pygame
from rooms.roomdata import rooms
from .AxisMovement import Axis
from player import stats
from player import playercache
from .Collisions.xcollision import collision
from rooms.doorrendering import doorrender
from rooms.newroom import newroom
import random
from enemies.enemies import enemies
from objectsentities.entityrender import entityrender
from .renderattack import renderattack
from .renderenemies import renderenemies
from .Collisions.enemyhitcollisions import enemycollisions
from .Collisions.enemybodycollisions import enemyBodyCol
from .Collisions.doorcollision import doorcollision
from player.attacks import attacks
from .renderstats import renderstats
from enemies.enemymovement import enemymovement
from enemies.bullethandling import handlebullets
from .renderbullets import renderBullets
from .Collisions.colliders import *

def Rendering(x,y,roomx,roomy,room, screen, dt):
    surf = playercache.cache.roomsurf
    roomxoffset = (x-(roomx+375)) # pozycja x gracza w pokoju
    roomyoffset = (y-(roomy+375)) # pozycja y gracza w pokoju

    roomxend = rooms[room][1]+roomx # koordynaty x na których kończy się pokój
    roomyend = rooms[room][2]+roomy # koordynaty y na których kończy się pokój
    currentroomtype = playercache.cache.currentroomtype
    currentroomx = playercache.cache.currentroomx
    currentroomy = playercache.cache.currentroomy

    # -------- Player and room pos on screen -------------
    playerx,roomxpos = Axis(roomx,roomxoffset,roomxend,x)
    playery,roomypos = Axis(roomy, roomyoffset, roomyend,y)


    player = pygame.Rect(roomxoffset+375, roomyoffset+375, 50, 50)


    # ------------ Rendering ------------
    surface, doorcolliders, doortypes=doorrender(room, surf)
    surface = entityrender(surface)
    atk, atkpos, atkhitbox = renderattack(dt)
    enemycollider, enemiesToRender, enemyUndearHealth, enemyOverHealth = renderenemies(roomxpos, roomypos)




    # --------- Collisions ------------
    #collision with walls on x axis
    dirx = collision(player, [rooms[room][4], xcolliders], [roomxpos, roomypos], 0, roomxoffset+375)
    if dirx:
        stats.Player.posx=playercache.cache.x+dirx
        playerx = playerx-(x-stats.Player.posx)

    #collision with walls on y axis
    diry = collision(player, [rooms[room][3], ycolliders], [roomxpos, roomypos], 1, roomyoffset+375)
    if diry:
        stats.Player.posy=playercache.cache.y+diry
        playery = playery-(y-stats.Player.posy)

    #collisions with enemies
    # enemy - attack collision
    if attacks.attacking:
        enemiesToRender = enemycollisions(enemycollider, atkhitbox, roomxoffset+375, roomyoffset+375, enemiesToRender)
    #enemy - player collision:


    #enemy actions:
    if not playercache.cache.paused:
        enemyBodyCol(player, enemycollider)
        enemymovement(roomxoffset+375, roomyoffset+375, [xcolliders, ycolliders, rooms[room][3], rooms[room][4]], roomxpos, roomypos, dt)
        for enemy in enemies.enemies:
            if enemy.attack:
                enemy.action(roomxpos, roomypos, [xcolliders, ycolliders, rooms[room][3], rooms[room][4]], playerx, playery, dt)
    else:
        playercache.cache.pausetime += dt
        if playercache.cache.pausetime>1000:
            playercache.cache.paused=False
    

    handlebullets(dt, roomxpos, roomypos, [xcolliders, ycolliders, rooms[room][3], rooms[room][4]], player)

    


    #collision with triggers:
    #door trigger
    if playercache.cache.roomcomplete:
        collided = doorcollision(player, doorcolliders, roomxpos, roomypos, doortypes)
        newroomtype = random.randint(0, len(rooms)-1) 
        #newroomtype=3
        if collided:
            newroom(newroomtype, collided, currentroomy, currentroomx, currentroomtype)



    # ------- adding final player data to cache ----------
    playercache.cache.x = stats.Player.posx
    playercache.cache.y = stats.Player.posy
    playercache.cache.screenplayerx = playerx
    playercache.cache.screenplayery = playery


    # ----------- bliting/drawing everything on screen ----------------
    # Room rendering
    screen.blit(surface, (roomxpos, roomypos))
    # Attack rendering
    renderBullets(screen, roomxpos, roomypos)
    if atkpos:
        screen.blit(atk, (atkpos[0]+playerx, atkpos[1]+playery))
        if playercache.cache.hitboxes:
            pygame.draw.line(screen, (0,0,0), (playerx+25,playery+25), (playerx+atkhitbox[0]+25, playery+atkhitbox[1]+25), 5)
    #EnemyRendering
    for i in range(len(enemiesToRender)):
        pygame.draw.rect(screen, enemiesToRender[i][1], enemiesToRender[i][0])
        pygame.draw.rect(screen, (200,200,200), enemyUndearHealth[i])
        pygame.draw.rect(screen, (255,50,50), enemyOverHealth[i])
    if enemies.enemies==[]:
        playercache.cache.roomcomplete=True
    #Player rendering
    pygame.draw.rect(screen, (255,0,0), (playerx, playery,50,50))
    #Player stats rendering:
    renderstats(screen)


    