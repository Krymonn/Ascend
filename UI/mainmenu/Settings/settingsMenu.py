import pygame
from ..button import Button
from UI.mainmenu.menucache import menucache
from . import settings
from . import graphicSettings
from . import keybindSettings
from . import soundSettings

gold = (71,45,0)


settingMenus = [graphicSettings.graphicSettings, keybindSettings.keybindSettings, soundSettings.soundSettings]
class settingsMenu:

    def __init__(self):
        self.surface = pygame.Surface((800,800))
        self.currentmenu=settingMenus[menucache.currentSettingsMenu]()
        self.buttons = []
        self.surface.fill((15,15,15))
    
        for button in self.currentmenu.buttons:
            self.buttons.append(button)
    
        Gamename=pygame.font.Font('assets/PixelifySans.ttf', 150)
        Title = Gamename.render("Settings", 1, (200, 200, 200))
        self.surface.blit(Title, (400-Title.get_width()/2, -20))
    
        def exit(screen):
            menucache.currentmenu=menucache.lastmenu
        exitButton = Button("EXIT", exit, 400, 600, 'assets/button.png', gold, 420,150)
        self.surface.blit(exitButton.texture, (exitButton.x, exitButton.y))
        self.buttons.append(exitButton)
    
        def changeToGfx(screen):
            menucache.currentSettingsMenu=0
            menucache.currentmenu = menucache.settings()
        GFXButton = Button("GRAPHICS", changeToGfx, 135, 150, 'assets/button2.png', (100,100,100), 280,100)
        self.surface.blit(GFXButton.texture, (GFXButton.x, GFXButton.y))
        self.buttons.append(GFXButton)
    
        def changeToBinds(screen):
            menucache.currentSettingsMenu=1 
            menucache.currentmenu = menucache.settings()
        KeyBindsButton = Button("KEYBINDS", changeToBinds, 400, 150, 'assets/button2.png', (100,100,100), 280,100)
        self.surface.blit(KeyBindsButton.texture, (KeyBindsButton.x, KeyBindsButton.y))
        self.buttons.append(KeyBindsButton)
    
        def changeToSounds(screen):
            menucache.currentSettingsMenu=2
            menucache.currentmenu = menucache.settings()
        SFXButton = Button("SOUNDS", changeToSounds, 665, 150, 'assets/button2.png', (100,100,100), 280,100)
        self.surface.blit(SFXButton.texture, (SFXButton.x, SFXButton.y))
        self.buttons.append(SFXButton)
    
        self.surface.blit(self.currentmenu.surface, (50,250))
        #pygame.draw.rect(surface, (255,255,255), (50, 250, 700, 350))
    
