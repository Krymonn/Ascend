from player import playercache
import pygame
from .objectlist import objects

def entityrender(surface):

    surf = surface
    for i in range(len(playercache.cache.objects)):
        for j in range(len(playercache.cache.objects[i])):
            pygame.draw.rect(surface, objects[i].color, (playercache.cache.objects[i][j][0], playercache.cache.objects[i][j][1], objects[i].width, objects[i].height))
            

    return surf
            