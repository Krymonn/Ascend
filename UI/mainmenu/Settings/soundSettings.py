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
class soundSettings:
    def __init__(self):
        self.surface = pygame.Surface((700,350), pygame.SRCALPHA)
        self.buttons = []

        
        
        Title = font.render("MUSIC", 1, (200, 200, 200))
        self.surface.blit(Title, (20, 10))
        pygame.draw.rect(self.surface, (200,200,200), (220,20,30,30), menucache.menucache.MusicWidth)
    
        def changeMusic(screen):
            if(menucache.menucache.MusicWidth==4):
                menucache.menucache.MusicWidth = 0
                settings.Settings.Music=True
            else:
                menucache.menucache.MusicWidth=4
                settings.Settings.Music=False
            
            menucache.menucache.currentmenu = menucache.menucache.settings()

        exitButton = settingsButton(270,270,30,30, changeMusic)
        self.buttons.append(exitButton)

        Title = font.render("SFX", 1, (200, 200, 200))
        self.surface.blit(Title, (20, 60))
        pygame.draw.rect(self.surface, (200,200,200), (220,70,30,30), menucache.menucache.SFXWidth)
    
        def changeSFX(screen):
            if(menucache.menucache.SFXWidth==4):
                menucache.menucache.SFXWidth = 0
                settings.Settings.SFX=True
            else:
                menucache.menucache.SFXWidth=4
                settings.Settings.SFX=False
            
            menucache.menucache.currentmenu = menucache.menucache.settings()
        exitButton = settingsButton(270,320,30,30, changeSFX)
        self.buttons.append(exitButton)
    
        


    