from enemies.enemies import enemies
import pygame

def renderenemies(roomxpos, roomypos):
    colliders = []
    enemiesToRender = []
    underhealth = []
    overhealth = []
    for i in range(len(enemies.enemies)):
        enemy = enemies.enemies[i]
        colliders.append(pygame.Rect(enemy.xpos,enemy.ypos, enemy.width, enemy.height))
        enemiesToRender.append([[enemy.xpos+roomxpos,enemy.ypos+roomypos, enemy.width, enemy.height], enemy.color])
        underhealth.append((enemiesToRender[i][0][0]-10, enemiesToRender[i][0][1]+enemy.height+10, enemy.width+20, 10))
        health = (enemy.health/enemy.maxhealth)*(enemy.width+20)
        overhealth.append((enemiesToRender[i][0][0]-10, enemiesToRender[i][0][1]+enemy.height+10, health, 10))
    return colliders, enemiesToRender, underhealth, overhealth