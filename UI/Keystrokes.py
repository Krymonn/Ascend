
import pygame
from .keypatterns import keyst

pygame.init()
font = pygame.font.SysFont("Arial", 10)
def keystrokes():
    surface = pygame.Surface((100,100), pygame.SRCALPHA)
    pygame.draw.rect(surface, (255,255,255), (33, 0, 28, 28), keyst.wbg)
    tekst = font.render("W", 1, (keyst.w,keyst.w,keyst.w))
    surface.blit(tekst, (43,8))
    pygame.draw.rect(surface, (255,255,255), (0, 33, 28, 28), keyst.abg)
    tekst = font.render("A", 1, (keyst.a,keyst.a,keyst.a))
    surface.blit(tekst, (10,40))
    pygame.draw.rect(surface, (255,255,255), (33, 33, 28, 28), keyst.sbg)
    tekst = font.render("S", 1, (keyst.s,keyst.s,keyst.s))
    surface.blit(tekst, (43,40))
    pygame.draw.rect(surface, (255,255,255), (66, 33, 28, 28), keyst.dbg)
    tekst = font.render("D", 1, (keyst.d,keyst.d,keyst.d))
    surface.blit(tekst, (76,40))
    pygame.draw.rect(surface, (255,255,255), (0, 70, 45, 28), keyst.lbg)
    tekst = font.render("LMB", 1, (keyst.lb,keyst.lb,keyst.lb))
    surface.blit(tekst, (12,77))
    pygame.draw.rect(surface, (255,255,255), (49, 70, 45, 28), keyst.rbg)
    tekst = font.render("RMB", 1, (keyst.rb,keyst.rb,keyst.rb))
    surface.blit(tekst, (60,77))
    keyst.surf = surface
