import pygame
from sys import exit
import Klasy
from A_gwiazdka import algorytm, generuj_open_set, policz_odleglosc
from Klasy import Block_colide
import A_gwiazdka

pygame.init()
screen=pygame.display.set_mode(( 900,450))
screen.fill('White')
pygame.display.set_caption('RUNNER')
clock = pygame.time.Clock()

block_size=30

block_surface=pygame.Surface((30,30))
block_surface.fill('Light Green')
pygame.draw.rect(block_surface, 'Green', (0, 0, 30, 30), 2)

computer=pygame.Surface((30,30))
computer.fill("blue")
computer_rect=computer.get_rect(topleft=(0,0))
screen.blit(computer,computer_rect)



block_colision_normal=[]
block_rects=[]

przeszkody = {
    (120,0), (120,30), (120,120), (120,150), (120,180), (120,210), (120,240), (120,270), (120,300), (120,330), (120,360), (120,390), (120,420),
    (240,0), (240,30), (240,60), (240,90), (240,120), (240,150), (240,180), (240,210), (240,300), (240,330), (240,360), (240,390), (240,420),
    (360,0), (360,30), (360,60), (360,90), (360,180), (360,210), (360,240), (360,270), (360,300), (360,330), (360,360), (360,390), (360,420),
}

for x, y in przeszkody:
    b = Block_colide(x, y)
    block_colision_normal.append(b)
    block_rects.append(b.block_colide_rect)

player_surface=pygame.Surface((30,30)).convert_alpha()
player_surface.fill("Blue")
player_position=0
player_rect=player_surface.get_rect(topleft=(0,30))

movement=30

def sprawdz_kolizje(tuple, player_rect):
    next_player_rect = player_rect.move(tuple[0],tuple[1])
    if (next_player_rect.collidelist(block_rects)==-1
            and 0 <= next_player_rect.left
            and next_player_rect.right <= 900
            and 0 <= next_player_rect.top
            and next_player_rect.bottom <= 450):
        return True

open_set=generuj_open_set(900,450,30,przeszkody)

wspol_start = (0, 0)
wspol_cel = (300, 300)

start = next((y for y in open_set if y["pos"] == wspol_start), None)
cel = next((y for y in open_set if y["pos"] == wspol_cel), None)

start["g"] = 0
start["h"] = policz_odleglosc(start["pos"], cel["pos"])
start["f"] = start["g"] + start["h"]

route=algorytm(start,cel,open_set)
route_index=0

MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_EVENT, 150)
while True:

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
        # if event.type == pygame.MOUSEMOTION:
        #     print(event.pos)

        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_RIGHT:
                if sprawdz_kolizje((30,0),player_rect):
                    player_rect.x+=30
            if event.key==pygame.K_LEFT:
                if sprawdz_kolizje((-30,0),player_rect):
                    player_rect.x-=30
            if event.key == pygame.K_UP:
                if sprawdz_kolizje((0,-30), player_rect):
                    player_rect.y -= 30
            if event.key == pygame.K_DOWN:
                if sprawdz_kolizje((0,30), player_rect):
                    player_rect.y += 30

        if event.type == MOVE_EVENT:
            if route_index < len(route):
                computer_rect.topleft = route[route_index]
                route_index += 1
#Rysowanie PLANSZY
    for i in range(30):
        for j in range(15):
            x=i*block_size
            y=j*block_size
            screen.blit(block_surface,(x,y))

    for block in block_colision_normal:
        screen.blit(block.block_colide, block.block_colide_rect)

    screen.blit(player_surface,player_rect)
    screen.blit(computer, computer_rect)
    pygame.display.update()
    clock.tick(10)