import pygame
import sys
import os
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)
pygame.init()
#icon=pygame.image.load(resource_path("player.png")).convert()
#pygame.display.set_icon(icon)
W=900
H=600
screen=pygame.display.set_mode((W,H))
bg1=pygame.image.load(resource_path("бг.png")).convert()
bg1=pygame.transform.scale(bg1,(W,H))
bg2=pygame.image.load(resource_path("bgl2.jpg")).convert()
bg2=pygame.transform.scale(bg2,(W,H))
player=pygame.image.load(resource_path("plaer.png")).convert_alpha()
player=pygame.transform.scale(player, (50, 80))
portal=pygame.image.load(resource_path("портал3.png")).convert_alpha()
portal=pygame.transform.scale(portal,(200, 200))
portal_rect=pygame.Rect(2800, 60, 200, 200)
player_right=player
player_left=pygame.transform.flip(player,True,False)
player_rect=player.get_rect()
player_rect.x=20
player_rect.y=400
spawnx=20
spawny=400
level=1
gamestart="MENU"
font=pygame.font.SysFont(None, 70)
smallfont=pygame.font.SysFont(None, 30)
linedeath=610
worldsize=3000
camerax=0
platformas1=[
    pygame.Rect(20,480,50,40),
    pygame.Rect(100, 440, 90, 40 ),
    pygame.Rect(230, 390, 90, 40),
    pygame.Rect(370, 350, 90, 40),
    pygame.Rect(500, 310, 90, 40),
    pygame.Rect(630, 180, 90, 40),
    pygame.Rect(780, 180, 90, 40),
    pygame.Rect(920, 350, 90, 40),
    pygame.Rect(1100, 190, 90, 40),
    pygame.Rect(1300, 120, 90, 40),
    pygame.Rect(1500, 190, 90, 40),
    pygame.Rect(1700, 120, 90, 40),
    pygame.Rect(1900, 190, 90, 40),
    pygame.Rect(2100, 250, 90, 40),
    pygame.Rect(2300, 310, 90, 40),
    pygame.Rect(2600, 310, 90, 40),
    pygame.Rect(2775, 250, 150, 40),
]
platformas2=[
    pygame.Rect(20,480,50,40),
    pygame.Rect(100, 440, 40, 40 ),
    pygame.Rect(230, 390, 40, 40),
    pygame.Rect(370, 350, 40, 40),
    pygame.Rect(390, 200, 40, 40),
    pygame.Rect(500, 80, 40, 40 ),
    pygame.Rect(650, 490, 90, 40),
    pygame.Rect(850, 400, 40,40),
    pygame.Rect(950, 300, 40,40),
    pygame.Rect(1300, 300, 90,40),
    pygame.Rect(1450, 140, 40,40),
    pygame.Rect(1750, 250, 90,40),
    pygame.Rect(1950, 400, 20,40),
    pygame.Rect(2100, 500, 20,40),
    pygame.Rect(2300, 595, 20,40),
    pygame.Rect(2620, 420, 100,40),
    pygame.Rect(2775, 250, 150, 40)


]
speed=7
velocity=0
gravity=0.5
jump=-10
jumpcont=0
maxjump=2
onground=False
playerflip=True
clock=pygame.time.Clock()
running=True
while running:

    clock.tick(60)

    if gamestart=="MENU":
        screen.blit(bg1, (0,0))
        #screen.fill((3,88,7))
        for platform in platformas1:
            drawrect = pygame.Rect(platform.x - camerax, platform.y, platform.width, platform.height)
            pygame.draw.rect(screen, (158, 42, 3), drawrect)
        prozr=pygame.Surface((W,H))
        prozr.set_alpha(200)
        prozr.fill((0,0,0))
        screen.blit(prozr,(0,0))
        namestart=font.render("ПЛАТФОРМЕР", True, (255, 255, 255))
        hhhh=smallfont.render("Нажмите enter, чтобы начать", True, (255, 255, 255))
        screen.blit(namestart,(260, 230))
        screen.blit(hhhh, (280, 330))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_RETURN:
                    gamestart="GAME"
        continue

    if gamestart=="WIN":
        screen.fill((0,0,0))
        wintext=font.render("ВЫ ВЫИГРАЛИ!!", True, (255, 255, 255))
        screen.blit(wintext,(235, 270))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
        continue

    if level==1:
        platformas=platformas1
        portal_rect.x=2800
        portal_rect.y=60
        bg=bg1
        platformcolor=(158, 42, 3)
    elif level==2:
        platformas=platformas2
        #portal_rect.x = 200
        #portal_rect.y = 60
        bg=bg2
        platformcolor=(96, 70, 189)

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP and jumpcont<maxjump:
                velocity=jump
                jumpcont+=1
    clav=pygame.key.get_pressed()
    if clav[pygame.K_LEFT]:
        player_rect.x-=speed
        playerflip=False
    if clav[pygame.K_RIGHT]:
        player_rect.x+=speed
        playerflip=True
    if clav[pygame.K_UP] and onground:
        velocity=jump
        onground=False
    oldrect=player_rect.copy()
    velocity+=gravity
    player_rect.y+=velocity
    onground=False
    for platform in platformas:
        if player_rect.colliderect(platform):
            if velocity>0 and oldrect.bottom<=platform.top:
                player_rect.bottom=platform.top
                velocity=0
                onground=True
            elif velocity<0 and oldrect.top>=platform.bottom:
                player_rect.top=platform.bottom
                velocity=0
    if player_rect.colliderect(portal_rect):
        #level+=1
        if level==1:
            level=2
            print(level)
            player_rect.x=spawnx
            player_rect.y=spawny
            camerax=0
        elif level==2:
            gamestart="WIN"

    if onground:
        jumpcont=0
    if player_rect.bottom>=linedeath:
        player_rect.x=spawnx
        player_rect.y=spawny
        velocity=0
    camerax=player_rect.centerx-450
    if camerax<0:
        camerax=0
    elif camerax>worldsize-900:
        camerax=worldsize-900


    screen.blit(bg,(0,0))
    for platform in platformas:
        drawrect=pygame.Rect(platform.x-camerax, platform.y, platform.width, platform.height)
        pygame.draw.rect(screen,platformcolor, drawrect)
    screen.blit(portal, (portal_rect.x - camerax, portal_rect.y))
    drawx = player_rect.x - camerax
    if playerflip:
        screen.blit(player_right, (drawx, player_rect.y))
    else:
        miror = pygame.transform.flip(player_right, True, False)
        screen.blit(miror, (drawx, player_rect.y))
    pygame.draw.line(screen, (29, 102, 12), (0,linedeath), (900, linedeath), 3)
    pygame.display.flip()

