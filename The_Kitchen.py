import pygame
pygame.init()
print("we did it boyz")
running=True
screen = pygame.display.set_mode((800,600))
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False 
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        screen.fill((255,25,25))
    else:
        screen.fill((0,0,0))
    pygame.display.update()
            