import pygame
from .button import Button
from UI.mainmenu import menucache
from UI.mainmenu.Settings import settings

gold = (71,45,0)

class enterButton:
    # zawsze dodawaj do x i y 50,250
    def __init__(self, x,y,width,height,buttonfunc):
        self.hitbox = pygame.Rect(x,y,width,height)
        self.buttonfunction = buttonfunc
    

runname = pygame.font.Font('assets/PixelifySans.ttf', 40)

keys = [pygame.K_q, pygame.K_w, pygame.K_e, pygame.K_r, pygame.K_t, pygame.K_y, pygame.K_u, pygame.K_i, pygame.K_o, pygame.K_p, pygame.K_a, pygame.K_s, pygame.K_d, pygame.K_f, pygame.K_g, pygame.K_h, pygame.K_j, pygame.K_k, pygame.K_l, pygame.K_z, pygame.K_x, pygame.K_c, pygame.K_v, pygame.K_b, pygame.K_n, pygame.K_m]
letters = ['q','w','e','r','t','y','u','i','o','p','a','s','d','f','g','h','j','k','l','z','x','c','v','b','n','m']




class runMenu:
    def __init__(self):
        self.surface = pygame.Surface((800,800))
        self.buttons = []
        Gamename=menucache.menucache.gamenamefont
        
        Title = Gamename.render("Enter run name:", 1, (200, 200, 200))
        self.surface.blit(Title, (400-Title.get_width()/2, 200))

        def entername(screen):
            entering = True
            shifting = False
            while(entering):

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_BACKSPACE:
                            print("back")
                            menucache.menucache.runname = menucache.menucache.runname[:-1]
                            menucache.menucache.currentmenu = menucache.menucache.currentMenuRef()
                        elif event.key in keys:
                            index = keys.index(event.key)
                            if len(menucache.menucache.runname)<=12:
                                if shifting:
                                    menucache.menucache.runname = menucache.menucache.runname + letters[index].upper()
                                else:
                                    menucache.menucache.runname = menucache.menucache.runname + letters[index]
                            menucache.menucache.currentmenu = menucache.menucache.currentMenuRef()
                        elif event.key == pygame.K_LSHIFT:
                            shifting=True
                        elif event.key == pygame.K_RETURN:
                            entering=False
                    screen.blit(menucache.menucache.currentmenu.surface, (0,0))
                    pygame.display.update()
                    if event.type==pygame.KEYUP:
                        if event.key == pygame.K_LSHIFT:
                            shifting=False
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        entering = False
                
                #menucache.menucache.currentMenu = menucache.menucache.currentMenuRef()
                

        pygame.draw.rect(self.surface, (100,100,100), (100,300,600,50))
        text = runname.render(menucache.menucache.runname, 1, (200,200,200))
        self.surface.blit(text, (100,300))

        EnterButton = enterButton(100,300,600,50, entername) 
        self.buttons.append(EnterButton)


        
        def Run(screen):
            menucache.menucache.currentmenu=menucache.menucache.lastmenu
            menucache.menucache.menu=False
            settings.Settings.runname = menucache.menucache.runname
            menucache.menucache.runname=""
        exitButton = Button("RUN", Run, 400, 475, 'assets/button.png',gold, 420,150)
        self.surface.blit(exitButton.texture, (exitButton.x, exitButton.y))
        self.buttons.append(exitButton)

        def exit(screen):
            menucache.menucache.currentmenu=menucache.menucache.lastmenu
            menucache.menucache.runname = ""
        exitButton = Button("EXIT", exit, 400, 625, 'assets/button.png',gold, 420,150)
        self.surface.blit(exitButton.texture, (exitButton.x, exitButton.y))
        self.buttons.append(exitButton)