import pygame
from ..button import Button
from . import settings
from UI.mainmenu import menucache

gold = (71,45,0)


class settingsButton:
    # zawsze dodawaj do x i y 50,250
    def __init__(self, x,y,width,height,buttonfunc):
        self.hitbox = pygame.Rect(x,y,width,height)
        self.buttonfunction = buttonfunc
    

font=pygame.font.Font('assets/PixelifySans.ttf', 40)
class graphicSettings:
    def __init__(self):
        self.surface = pygame.Surface((700,350), pygame.SRCALPHA)
        self.buttons = []

        
        
        Title = font.render("LOCK FPS", 1, (200, 200, 200))
        self.surface.blit(Title, (20, 10))
        pygame.draw.rect(self.surface, (200,200,200), (220,20,30,30), menucache.menucache.FPSwidth)
    
        def changeGFX(screen):
            if(menucache.menucache.FPSwidth==4):
                menucache.menucache.FPSwidth = 0
                settings.Settings.lockedFPS=True
            else:
                menucache.menucache.FPSwidth=4
                settings.Settings.lockedFPS=False
            
            menucache.menucache.currentmenu = menucache.menucache.settings()
    
        exitButton = settingsButton(270,270,30,30, changeGFX)
        self.buttons.append(exitButton)


    