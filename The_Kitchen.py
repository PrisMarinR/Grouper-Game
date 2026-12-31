
#region testing phase

    

#1. IMPORTS
import pygame
import math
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
player_acceleration=0.15
player_drag=0.98
player_brake_drag=0.9
player_max_speed=20
player_angle=90
player_target_angle=90
player_turn_speed=0.03
player_brake_turn_speed=0.1
player_float_threshold=3
#endregion

#5. GROUPER VRIABLES


#6. ENVIRONMENT VARIABLES


#7. PLAYER FUNCTIONS
    #region Movement
def move_player():
    global player_x,player_y
    global player_velocity_x,player_velocity_y
    global player_angle,player_target_angle

    keys = pygame.key.get_pressed()
    input_x=0
    input_y=0
    if keys[pygame.K_w]:
        input_y -= 1

    if keys[pygame.K_s]:
        input_y += 1

    if keys[pygame.K_a]:
        input_x -= 1
        
    if keys[pygame.K_d]:
        input_x += 1

    input_length=math.hypot(input_x,input_y)
    if input_length>0:
        input_x /= input_length
        input_y /= input_length

    if input_x != 0 or input_y != 0:
        player_target_angle = math.degrees(math.atan2(-input_y,input_x))%360
    #acceleration
    player_velocity_x += input_x * player_acceleration
    player_velocity_y += input_y * player_acceleration
    #water resistance
    if keys[pygame.K_SPACE]:
        player_velocity_x *= player_brake_drag
        player_velocity_y *= player_brake_drag
    else:
        player_velocity_x *= player_drag
        player_velocity_y *= player_drag
    #max total speed
    total_speed=math.hypot(player_velocity_x,player_velocity_y)

    if total_speed>player_max_speed:
        player_velocity_x=(player_velocity_x/total_speed)*player_max_speed
        player_velocity_y=(player_velocity_y/total_speed)*player_max_speed
    
    #update player pos
    player_x += player_velocity_x
    player_y += player_velocity_y
    #return to floating
    if input_length==0:
        if math.hypot(player_velocity_x,player_velocity_y)<player_float_threshold:
            player_target_angle=90

    #smooothhh rotations
    angle_difference=(player_target_angle-player_angle+180)%360 -180
    if keys[pygame.K_SPACE]:
        current_turn_speed = player_brake_turn_speed
    else:
        current_turn_speed = player_turn_speed
    player_angle += angle_difference*current_turn_speed
#8. GROUPER FUNCTIONS


#9. COLLISION SYSTEM


#10.INTERACTION SYSTEM


#11.CAMERA SYSTEM


#12.DRAWING AND RENDERING
def draw_game():
    screen.fill((20,80,120))
    player_sprite=pygame.Surface((60,30),pygame.SRCALPHA)

    pygame.draw.rect(player_sprite,(255,100,100),(0,0,60,30),border_radius=8)
    rotated_player=pygame.transform.rotate(player_sprite,player_angle)

    player_rect = rotated_player.get_rect(center=(int(player_x + 20), int(player_y + 20)))
    screen.blit(rotated_player,player_rect)
    pygame.display.update()

#13.GAMELOOP
clock=pygame.time.Clock()
pygame.init()
print("we did it boyz")
running=True
screen = pygame.display.set_mode((1800,1000))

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
    clock.tick(60)
#14.CLEANUP
