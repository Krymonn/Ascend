import pygame
from .button import Button
from UI.mainmenu.menucache import menucache

gold = (71,45,0)
class intro:
    def __init__(self, dt):
        self.surface = pygame.Surface((800,800)) 
        
        menucache.introVisibility+=(dt/4000)
        if(menucache.introVisibility>=1):
            menucache.intro=False

        Gamename=pygame.font.Font('assets/PixelifySans.ttf', 150)
        Title = Gamename.render("ASCEND", 1, (212, 175, 55))
        self.surface.blit(Title, (400-Title.get_width()/2, 200))
        self.surface.set_alpha(menucache.introVisibility*500)
        print(self.surface.get_alpha())
