from player import stats
import pygame
from player import playercache
from objectsentities.objectlist import objects

pygame.init()

font = pygame.font.SysFont("Arial", 10)

def debug(dt, screen):
    playercache.cache.frames += 1
    playercache.cache.time += dt
    if playercache.cache.time>=300:
        playercache.cache.fps = round((playercache.cache.frames / (playercache.cache.time/1000)), 2)
        playercache.cache.frames = 0
        playercache.cache.time -= 300
    # debug menu
    
    tekst = font.render("X: "+str(round(stats.Player.posx,2))+" | Y: "+str(round(stats.Player.posy,2))+" FPS: "+str(playercache.cache.fps) + " | Score: "+str(stats.Player.difficulty*2), True, (255,255,255))
    for i in range(len(playercache.cache.objects)):
        screen.blit(font.render(objects[i].name+": "+str(len(playercache.cache.objects[0])),True, (255,255,255)), (10,i*10+40))
    tekst2 = font.render("Objects: ", True, (255,255,255))
    screen.blit(tekst, (10,10))
    screen.blit(tekst2, (10,25))