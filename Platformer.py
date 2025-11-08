import pygame

pygame.init()
#Functions
def screenSetup(width,height):
    screen = pygame.display.set_mode((width,height))
    screen_height = screen.get_height()
    screen_width = screen.get_width()
    return screen, screen_height, screen_width
#screen setup
screen, screen_height, screen_width = screenSetup(640,320)
#General variables
colors =[(60,60,150),(20,70,200)]
#Player setup
player_width = 20
player_height = 20
x = screen_width/2 - player_width/2
y = screen_height/2 - player_height/2
player = pygame.Rect(x ,y ,player_width,player_height)
VelocityY = 0
VelocityX = 0
Gravity = 0.5
#floor
touching_ground = False
height = 40
floor = pygame.Rect(0,screen_height-height,640,height) #Y pos = screenheight - height
#loop
upper_boundx = screen_width
upper_boundy = screen_height
lower_boundx = 0
clock = pygame.time.Clock()
running = True
cameraX = 0
cameraY = 0
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 0, 0))
    if not player.colliderect(floor):
        VelocityY += Gravity
    detection = pygame.key.get_pressed()
    if detection[pygame.K_LEFT]:
        VelocityX -= 1
    if detection[pygame.K_RIGHT]:
        VelocityX += 1
    if x <= lower_boundx and VelocityX < 0:
        VelocityX = 0
    if x >= upper_boundx - player_width and VelocityX > 0:
        VelocityX = 0
    if detection[pygame.K_a]:
        cameraX -= 1
    if detection[pygame.K_d]:
        cameraX += 1
    floor.x = int(0 - cameraX)
    floor.y = int(screen_height-height - cameraY)
    VelocityX *= 0.9
    x += VelocityX
    if detection[pygame.K_UP] and touching_ground:
        VelocityY -= 10
        touching_ground = False
    y += VelocityY
    x = max(0, min(x, upper_boundx - player_width))
    y = max(0, min(y, upper_boundy - player_height))
    player.x = int(x - cameraX)
    player.y = int(y - cameraY)
    if player.colliderect(floor):
        while player.colliderect(floor):
            y += -1
            player.y += -1
            touching_ground = True
        VelocityY = 0
    pygame.draw.rect(screen, colors[1], floor)
    pygame.draw.rect(screen, colors[0], player)
    pygame.display.flip()
    clock.tick(60)