from .roomdata import rooms
from player import playercache
import pygame

def doorrender(room, surface):
    doors = rooms[room][5]

    doorcolliders = []
    doortypes = []
    for door in doors:
        if True: # bierze drzwi i sprawdza czy w tamtym miejscu jest pokoj czy nie ma
            #potem sprawdzanie typu pokoju zeby dostosowac kolor drzwi
            if(door[0]==playercache.cache.lastdoor):
                pygame.draw.rect(surface, (0, 0, 0), door[0])
                continue
            if playercache.cache.roomcomplete:
                pygame.draw.rect(surface, (139, 69, 19), door[0])
            else:
                pygame.draw.rect(surface, (65, 50, 50), door[0])
            doorcolliders.append(door[0])
            doortypes.append(door[1])
    return surface, doorcolliders, doortypes
        