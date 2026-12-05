from render import renderer
import pygame
from player import stats
from player import playercache
from events import eventhandling
from UI.UI import UI
from UI.Keystrokes import keystrokes
from UI.keypatterns import keyst
from rooms.roomdata import rooms
from player.attacks import attacks
from UI.mainmenu.menucache import menucache
from UI.mainmenu import mainmenuevents
from UI.mainmenu.Settings import settingsMenu
from UI.mainmenu.mainmenu import mainmenu
from UI.mainmenu.intro import intro

import tracemalloc

tracemalloc.start() # sprawdzanie co zuzywa najwiecej pamieci

pygame.init()
running = True

clock = pygame.time.Clock()

screen = pygame.display.set_mode((800, 800), pygame.NOFRAME) #wersja bez frame'a
# screen = pygame.display.set_mode((800, 800), pygame.NOFRAME | pygame.FULLSCREEN | pygame.SCALED) # wersja zeskalowany fullscreen
# screen = pygame.display.set_mode((800, 800)) # zwykly screen

frames = 0
time = 0


# initial keyframes UI
keystrokes()
playercache.cache.roomsurf = rooms[0][0]()

menucache.currentmenu = mainmenu()
menucache.settings = settingsMenu.settingsMenu


# to niby optymalizuje surface'y :)
attacks.sword = attacks.sword.convert_alpha()
menucache.gamenamefont = pygame.font.Font('assets/PixelifySans.ttf', 60)

while running:


    dt = clock.tick()

    if menucache.menu:
        if menucache.intro:
            introsurf = intro(dt)
            screen.fill((0,0,0))
            screen.blit(introsurf.surface, (0,0))
        else:
            screen.blit(menucache.currentmenu.surface, (0,0))
            running = mainmenuevents.MenuEvents(screen)
        
        pygame.display.update()

        

    else:
        
        cache = playercache.cache
        cache.ticktime += dt
        currentroomtype = cache.currentroomtype
        currentroomx = cache.currentroomx
        currentroomy = cache.currentroomy

        if attacks.attacking == False:
            attacks.cooldown += dt


        running = eventhandling.eventhandle(dt)
        player = stats.Player

                        # (x,y,roomx,roomy,roomtype, display)   -375 to górny lewy róg ekranu gdy gracz jest na punktach (0,0)
        renderer.Rendering(player.posx,player.posy,currentroomx,currentroomy,currentroomtype, screen, dt)

        if cache.UI:
            UI(dt, screen)
        if(player.health<=0):
            print("Twój Score: "+str(player.difficulty*2))
            menucache.menu=True

        
        pygame.display.update()


    frames+=1
    time+=dt





snapshot = tracemalloc.take_snapshot()

for stat in snapshot.statistics("lineno")[:20]:
    print(stat)    # sprawdzanie co zuzywa najwiecej pamieci

print("Average fps: ",frames/(time/1000))
pygame.quit()




