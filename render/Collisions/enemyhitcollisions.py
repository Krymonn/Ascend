from enemies.enemies import enemies
from player.stats import Player
import pygame

def enemycollisions(enemycollider, atkhitbox, playerx, playery, enemiesToRender):
    for i in range(len(enemycollider)):
        # print(i)
        # print(enemies)
        # print(enemycollider)
        if not enemies.enemies[i].beenhit:
            if enemycollider[i].clipline((playerx+25,playery+25), (playerx+atkhitbox[0]+25, playery+atkhitbox[1]+25)):
                enemies.enemies[i].health -= Player.damage
                enemies.enemies[i].shottimer = -500
                if enemies.enemies[i].health<=0:
                    enemies.enemies.pop(i)
                    enemiesToRender.pop(i)
                    enemycollider.pop(i)
                    break
                enemies.enemies[i].beenhit = True

    return enemiesToRender
