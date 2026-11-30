import pygame
from player import playercache
from player import stats
from UI.keypatterns import keyst
from UI.Keystrokes import keystrokes
from player.attacks import attacks
from .sprinthandling import sprint
from UI.mainmenu import menucache
import tracemalloc

def eventhandle(dt):

    keys = pygame.key.get_pressed()

    sprint(dt)

    if playercache.cache.sprinting:
        multiplier = playercache.cache.sprintmultipler
        if keys[pygame.K_w]:
            stats.Player.posy -= stats.Player.speed *(dt/2)*multiplier
        if keys[pygame.K_s]:
            stats.Player.posy += stats.Player.speed *(dt/2)*multiplier
        if keys[pygame.K_a]:
            stats.Player.posx -= stats.Player.speed *(dt/2)*multiplier
        if keys[pygame.K_d]:
            stats.Player.posx += stats.Player.speed *(dt/2)*multiplier
    else:
        if keys[pygame.K_w]:
            stats.Player.posy -= stats.Player.speed *(dt/2)
        if keys[pygame.K_s]:
            stats.Player.posy += stats.Player.speed *(dt/2)
        if keys[pygame.K_a]:
            stats.Player.posx -= stats.Player.speed *(dt/2)
        if keys[pygame.K_d]:
            stats.Player.posx += stats.Player.speed *(dt/2)

    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                keyst.abg=0
                keyst.a=0
            if event.key == pygame.K_w:
                keyst.wbg=0
                keyst.w=0
            if event.key == pygame.K_s:
                keyst.sbg=0
                keyst.s=0
            if event.key == pygame.K_d:
                keyst.dbg=0
                keyst.d=0
            if event.key == pygame.K_LSHIFT and playercache.cache.sprinttime>0:
                playercache.cache.sprinting=True
                playercache.cache.regainingSprint=False
                playercache.cache.sprintpause=0
            keystrokes()
            if event.key == pygame.K_TAB:
                playercache.cache.UI = not playercache.cache.UI
            if event.key == pygame.K_1:
                stats.Player.currentAtkType=1
            if event.key == pygame.K_2:
                stats.Player.currentAtkType=0
            if event.key == pygame.K_h:
                playercache.cache.hitboxes = not playercache.cache.hitboxes
            if event.key == pygame.K_ESCAPE:
                menucache.menucache.menu=True

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                keyst.abg=1
                keyst.a=255
            if event.key == pygame.K_w:
                keyst.wbg=1
                keyst.w=255
            if event.key == pygame.K_s:
                keyst.sbg=1
                keyst.s=255
            if event.key == pygame.K_d:
                keyst.dbg=1
                keyst.d=255
            if event.key == pygame.K_LSHIFT:
                playercache.cache.sprinting=False
                playercache.cache.sprintpause=0

            keystrokes()
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousepos = pygame.mouse.get_pos()
            if event.button == 1:
                if attacks.attacking == False and attacks.cooldown>=stats.Player.attackcooldown:
                    attacks.attackSetup(mousepos[0], mousepos[1])
                keyst.lbg = 0
                keyst.lb = 0
            if event.button == 3:
                playercache.cache.roomcomplete = True
                keyst.rbg = 0
                keyst.rb = 0
        if event.type==pygame.MOUSEBUTTONUP:
            if event.button == 1:
                keyst.lbg = 1
                keyst.lb = 255
            if event.button == 3:
                keyst.rbg = 1
                keyst.rb = 255

    return True
        




            

            

            
            