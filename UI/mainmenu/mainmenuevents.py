import pygame
from .menucache import menucache


def MenuEvents(screen):

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousepos = pygame.mouse.get_pos()
            if event.button == 1:
                for button in menucache.currentmenu.buttons:
                    if button.hitbox.collidepoint(mousepos[0], mousepos[1]):
                        x = button.buttonfunction(screen)
                        if(x=="QUIT"):
                            return False

    return True
        




            

            

            
            