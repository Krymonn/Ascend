from .Debug import debug
from .Keystrokes import keystrokes
from .keypatterns import keyst
from player import stats
import pygame

font = pygame.font.Font('assets/PixelifySans.ttf', 50)


def UI(dt, screen):
    debug(dt, screen)
    screen.blit(keyst.surf, (690,10))
