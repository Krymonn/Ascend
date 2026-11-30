def Axis(roomz, roomoffset, roomend, z):
    player = 375
    roompos = 0-roomoffset
    
    if z<roomz+375:
        player=(roomoffset+375)
        roompos=0
    elif z>roomend-425:
        roompos = (0-roomend+425)+roomz+375
        player=(800-(roomend-roomoffset))+roomz+375

    return player,roompos
    
    