import pygame

class Button:
    def __init__(self, name, buttonfunc, x, y, button, color, width, height):
        font = pygame.font.Font('assets/PixelifySans.ttf', int(60*(width/420)))
        self.buttonfunction = buttonfunc
        self.texture = pygame.transform.scale(pygame.image.load(button), (width, height))
        text = font.render(name, 1, color)
        self.texture.blit(text,((width/2)-text.get_width()/2,(height/2)-text.get_height()/2))

        self.width = self.texture.get_width()
        self.height = self.texture.get_height()
        self.x = x-self.width/2
        self.y = y
        self.hitbox = pygame.Rect(self.x,self.y,self.width,self.height)