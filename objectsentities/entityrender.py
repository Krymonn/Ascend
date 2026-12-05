from player import playercache
import pygame
from .objectlist import objects

def entityrender(surface):

    surf = surface
    for object in playercache.cache.objects:
        pygame.draw.rect(surface, object.color, (object.posx, object.posy, object.width, object.height))
            

    return surf
            