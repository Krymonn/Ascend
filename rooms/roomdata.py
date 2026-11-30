import pygame

def room0surf():
    surf = pygame.Surface((800,800))
    pygame.draw.rect(surf, (100,100,100), (150,150,500,500))
    return surf

def room1surf():
    surf = pygame.Surface((1500,1500))
    pygame.draw.rect(surf, (100,100,100), (150,150,1200,1200))
    return surf

def room2surf():
    surf = pygame.Surface((1200,1200))
    pygame.draw.rect(surf, (100,100,100), (150,150, 450, 900))
    pygame.draw.rect(surf, (100,100,100), (150,600,900, 450))
    return surf

def room3surf():
    surf = pygame.Surface((1200,1200))
    pygame.draw.rect(surf, (100,100,100), (450, 150, 300, 900))
    pygame.draw.rect(surf, (100,100,100), (150, 450, 900, 300))
    return surf


rooms = [
    # [surface, width, height, xedges, yedges, door and side type, surfacearea, objectlimit, enemylimit]
    # doors : [[door rect], direction(t=top l=left b=bottom r=right) ]

    # doorrect wartosci: 150 na osi oznacza ze tworzysz drzwi na lewej lub prawej krawedzi
    # drzwi na srodku sciany jakiejs to musisz dac punkt poczatkowy sciany + (pol dlugosci sciany-pol dlugosci drzwi)
    # width i height oraz wartosc do dodania do x lub y recta:
    # drzwi L: 10, 80
    # drzwi R: 10, 80 x-10
    # drzwi T: 80, 10
    # drzwi B: 80, 10 y-10
    [room0surf, 800,800, 
        [pygame.Rect(150,149,500,1), pygame.Rect(150,650,500,1)], #xedges
        [pygame.Rect(149,150,1,500), pygame.Rect(650, 150, 1, 500)], #yedges
        [ #doors
            [[150, 360, 10, 80], "L"], 
            [[360, 150, 80, 10], "T"],
            [[640, 360, 10, 80], "R"],
            [[360, 640, 80, 10], "B"] 
        ],
        [
            (150,150,500,500)
        ],1,0
     ],
    [room1surf, 1500, 1500,
        [pygame.Rect(150,149,1200,1), pygame.Rect(150,1350,1200,1)], #xedges
        [pygame.Rect(149,150,1,1200), pygame.Rect(1350, 150, 1, 1200)], #yedges
        [ #doors
            [[150, 710, 10, 80], "L"], 
            [[710, 150, 80, 10], "T"],
            [[1340, 710, 10, 80], "R"],
            [[710, 1340, 80, 10], "B"] 
        ], 
        [
            (150,150,1200,1200)
        ],8,13
    ],
    [room2surf,1200,1200,
        [pygame.Rect(150,149,450,1), pygame.Rect(150,1050,900,1), pygame.Rect(602, 599, 450, 1)], #xedges
        [pygame.Rect(149,150,1,1200), pygame.Rect(1050, 600, 1, 450), pygame.Rect(600, 150, 1, 448)], #yedges
        [
            [[150, 335, 10, 80], "L"], 
            [[150, 785, 10, 80], "L"], 
            [[335, 150, 80, 10], "T"],
            [[1040, 785, 10, 80], "R"],
            [[560, 1040, 80, 10], "B"] 
        ],
        [
            (150,150, 450, 900),
            (150,600,900, 450)
        ],4,7
    ],
    [room3surf,1200,1200,
        [pygame.Rect(450, 149, 300, 1),pygame.Rect(450, 1050, 300, 1),pygame.Rect(150, 450, 300, 1),pygame.Rect(150, 750, 298, 1),pygame.Rect(753, 450, 300, 1),pygame.Rect(753, 750, 300, 1)], #xedges
        [pygame.Rect(149, 450, 1, 300),pygame.Rect(1050, 450, 1, 300),pygame.Rect(450, 150, 1, 300),pygame.Rect(750, 150, 1, 298),pygame.Rect(450, 753, 1, 300),pygame.Rect(750, 753, 1, 300)], #yedges
        [
            [[560, 150, 80, 10], "T"],
            [[150, 560, 10, 80], "L"],
            [[1040, 560, 10, 80], "R"],
            [[560, 1040, 80, 10], "B"]
        ],
        [
            (450, 150, 300, 900),
            (150, 450, 900, 300)
        ],3,5
    ]

]