from rooms.roomdata import rooms

class PCache:
    left = False
    right = False
    up = False
    down = False
    x = 0
    y = 0

    screenplayerx = 375
    screenplayery = 375
    currentroomtype = 0
    doorx = 0
    doory = 0
    currentroomx = -375
    currentroomy = -375
    roomcomplete = False
            # koordynaty objektów
    objects = [[]]
    lastdoor = 0
    w = False
    a = False
    s = False
    t = False
    frames = 0
    time = 0
    fps = 0
    roomsurf = rooms[0][0]()
    UI = False
    hitboxes = False
    hitspertick=2
    ticktime = 0
    damagethistick=0

    sprinting = False
    sprintmax = 3000
    sprinttime = 0
    sprintmultipler = 2

    regainingSprint = True
    sprintpause = 0
    sprintpausetime = 2000

    paused=True
    pausetime=0

cache = PCache()


