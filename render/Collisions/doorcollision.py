def doorcollision(player, collisions, offsetx, offsety, collidertype):
    for collider in collisions:
        if player.colliderect([collider[0],collider[1],collider[2],collider[3]]):
            collided =[]
            collided.append(collider)
            collided.append(collidertype[collisions.index(collider)])
            return collided
    return False
        
