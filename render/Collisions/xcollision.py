def collision(player, collisions, offsets, xory, pos):
    for collidergroup in collisions:
        for collider in collidergroup:
            if player.colliderect(collider):

                if collider[xory]+(collider[xory+2]/2)<pos+25:
                    return 1
                else:
                    return -1   
                    
    
    return False
