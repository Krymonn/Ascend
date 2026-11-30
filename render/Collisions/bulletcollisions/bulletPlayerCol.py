import pygame
from player import playercache

def bulletPlayerCol(bullethitbox, roomxpos, roomypos, player):
    if player.colliderect(bullethitbox[0], bullethitbox[1], bullethitbox[2],bullethitbox[3]):
        return True
    return False