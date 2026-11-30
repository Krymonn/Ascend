from player.attacks import attacks
from player import stats
import pygame

def renderattack(dt):
    if attacks.attacking:
        hitbox = attacks.attacklist[stats.Player.currentAtkType](dt)
        return attacks.tempsword, attacks.atkpos, hitbox
    return 0, 0, 0
    
