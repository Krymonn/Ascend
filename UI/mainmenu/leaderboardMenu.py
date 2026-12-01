import pygame
from .button import Button
from UI.mainmenu.menucache import menucache

gold = (71,45,0)
class leaderboardMenu:

    surface = pygame.Surface((800,800))
    buttons = []

    Gamename=pygame.font.Font('assets/PixelifySans.ttf', 150)
    Title = Gamename.render("Records", 1, (200, 200, 200))
    surface.blit(Title, (400-Title.get_width()/2, -20))

    def exit(screen):
        menucache.currentmenu=menucache.lastmenu
    exitButton = Button("EXIT", exit, 400, 600, 'assets/button.png',gold, 420,150)
    surface.blit(exitButton.texture, (exitButton.x, exitButton.y))
    buttons.append(exitButton)