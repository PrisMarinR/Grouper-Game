import pygame
#region testing phase
pygame.init()
print("we did it boyz")
running=True
screen = pygame.display.set_mode((1800,1000))

    

#1. IMPORTS


#2. GAME INITIALISATION


#3. ASSETS
#region ALL ASSETS
    
    #region player sprites
    #endregion

    #region grouper sprites
    #endregion

    #region environment sprites
    #endregion

    #region SFX & Music
    #endregion

#endregion

#4. PLAYER VARIABLES
#region Player Variables
player_x=400
player_y=300
player_speed=0.5
player_velocity_x=0.0
player_velocity_y=0.0
player_acceleration=0.005
player_drag=0.992
player_max_speed=2.5

#endregion

#5. GROUPER VRIABLES


#6. ENVIRONMENT VARIABLES


#7. PLAYER FUNCTIONS
    #region Movement
def move_player():
    global player_x,player_y
    global player_velocity_x,player_velocity_y

    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        player_velocity_y -= player_acceleration

    if keys[pygame.K_s]:
        player_velocity_y += player_acceleration

    if keys[pygame.K_a]:
        player_velocity_x -= player_acceleration

    if keys[pygame.K_d]:
        player_velocity_x += player_acceleration
    #water resistance
    player_velocity_x *= player_drag
    player_velocity_y *= player_drag
    #max speed limit
    player_velocity_x = max(-player_max_speed,min(player_max_speed,player_velocity_x))
    player_velocity_y = max(-player_max_speed,min(player_max_speed,player_velocity_y))
    #update player pos
    player_x += player_velocity_x
    player_y += player_velocity_y
#8. GROUPER FUNCTIONS


#9. COLLISION SYSTEM


#10.INTERACTION SYSTEM


#11.CAMERA SYSTEM


#12.DRAWING AND RENDERING
def draw_game():
    screen.fill((20,80,120))

    pygame.draw.rect(screen,(255,100,100),(player_x,player_y,40,40))
    pygame.display.update()

#13.GAMELOOP
while running:#this is the game loop everything must happen inside it :)
    #region Event handlin
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    #endregion

    #region player input
    move_player()
    #endregion
    
    #region drawing
    draw_game()
    #endregion
#14.CLEANUP
