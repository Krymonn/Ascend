import pygame

def bulletWallCol(bullethitbox, colliders):
    bullet = pygame.Rect(bullethitbox[0], bullethitbox[1], bullethitbox[2], bullethitbox[3])
    for collisiongroup in colliders:
        for collider in collisiongroup:
            if bullet.colliderect(collider):
                return True
    return False
