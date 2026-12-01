import pygame
from .button import Button
from UI.mainmenu.menucache import menucache
from .leaderboardMenu import leaderboardMenu
from .Settings.settingsMenu import settingsMenu
from player import playercache
from player import stats
from enemies.enemies import enemies
from enemies.bullet import bullets
from . import runMenu


gold = (71,45,0)
class mainmenu:


    surface = pygame.Surface((800,800))
    buttons = []

    surface.fill((20,20,15))
    Gamename=pygame.font.Font('assets/PixelifySans.ttf', 150)
    Title = Gamename.render("Ascend", 1, (212, 175, 55))
    surface.blit(Title, (400-Title.get_width()/2, -20))
    def startgame(screen):
        menucache.lastmenu = menucache.currentmenu
        menucache.currentMenuRef = runMenu.runMenu
        menucache.currentmenu = runMenu.runMenu()
        stats.Player = stats.stats()
        playercache.cache=playercache.PCache()
        bullets.clear()
        enemies.enemies.clear()
        #menucache.menu=False

    startbutton = Button("PLAY", startgame, 400, 150, 'assets/button.png',gold, 420,150)
    surface.blit(startbutton.texture, (startbutton.x, startbutton.y))
    buttons.append(startbutton)

    def openRecords(screen):
        menucache.lastmenu = menucache.currentmenu
        menucache.currentmenu = leaderboardMenu()
    
    recordButton = Button("RECORDS", openRecords, 400, 300, 'assets/button.png',gold, 420,150)
    surface.blit(recordButton.texture, (recordButton.x, recordButton.y))
    buttons.append(recordButton)

    def openSettings(screen):
        menucache.lastmenu = menucache.currentmenu
        menucache.currentmenu = settingsMenu()
        
    settingsButton = Button("SETTINGS", openSettings, 400, 450, 'assets/button.png',gold, 420,150)
    surface.blit(settingsButton.texture, (settingsButton.x, settingsButton.y))
    buttons.append(settingsButton)

    def quit(screen):
        return "QUIT"
    exitButton = Button("QUIT", quit, 400, 600, 'assets/button.png',gold, 420,150)
    surface.blit(exitButton.texture, (exitButton.x, exitButton.y))
    buttons.append(exitButton)



