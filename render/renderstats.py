from player import stats
from player import playercache
from player.attacks import attacks
import pygame

def renderstats(screen):

    # health bar
    pygame.draw.rect(screen, (200,200,200), (10, 760,400,30))
    healthlength = (stats.Player.health/stats.Player.maxHealth)*400
    pygame.draw.rect(screen, (200,0,0), (10, 760,healthlength,30))

    # sprint cooldown
    sprBarLength = 350
    sprBar2 = (playercache.cache.sprinttime/playercache.cache.sprintmax)*sprBarLength

    pygame.draw.rect(screen, (200,200,200), (10, 740,sprBarLength,15))
    pygame.draw.rect(screen, (0,0,200), (10, 740,sprBar2,15))
    # atk cooldown bar
    barlength = 250
    if(attacks.cooldown>=stats.Player.attackcooldown):
        cooldownlength = 1*barlength
    else:
        cooldownlength = (attacks.cooldown/stats.Player.attackcooldown)*barlength
    pygame.draw.rect(screen, (200,200,200), (10, 730,barlength,6))
    pygame.draw.rect(screen, (0,200,0), (10, 730,cooldownlength,6))
