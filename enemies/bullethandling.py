from .bullet import bullets
from render.Collisions.bulletcollisions.bulletwallCol import bulletWallCol
from render.Collisions.bulletcollisions.bulletPlayerCol import bulletPlayerCol

def handlebullets(dt, roomxpos, roomypos, colliders, player):
    for bullet in bullets:
        bullet.movement(bullet, dt)
        if bulletWallCol(bullet.hitbox, colliders):
            if(bullet.onCol=="Remove"):
                bullets.remove(bullet)
        if bulletPlayerCol(bullet.hitbox, roomxpos, roomypos, player):
            bullet.onPlayerCol(bullet)
            bullets.remove(bullet)
        