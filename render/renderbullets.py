from enemies.bullet import bullets
from player import playercache
import pygame

def renderBullets(screen, roomxpos, roomypos):
    for bullet in bullets:
        if bullet.x+roomxpos+bullet.width>0 and bullet.x+roomxpos<800 and bullet.y+roomypos+bullet.height>0 and bullet.y+roomypos<800:
            screen.blit(bullet.texture, (bullet.x+roomxpos, bullet.y+roomypos))
            if playercache.cache.hitboxes:
                pygame.draw.rect(screen, (255,0,0), (bullet.hitbox[0]+roomxpos, bullet.hitbox[1]+roomypos, bullet.hitbox[2],bullet.hitbox[3]))