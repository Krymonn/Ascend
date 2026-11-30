class zombie:
    def __init__(self, x, y):
        self.xpos=x
        self.ypos=y
    maxhealth = 100
    health=maxhealth
    beenhit = False
    bodyDamage = 20
    width=50
    height=50
    color = (0,255,0)
    seenPlayer=False
    movementType="Follow"
    movementspeed = 0.2
    shottimer = 0
    # action = funkcja tu sie bede odwolywal do zombie i mowil mu jak ma sie zachowywac
    attack=0