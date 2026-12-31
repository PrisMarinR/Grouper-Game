
#region testing phase

    

#1. IMPORTS
import pygame
import math
import random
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
cam_x=0
cam_y=0
cam_look_ahead=900
cam_smoothing=0.05
screen_height=900
screen_length=1800
world_height=screen_height*3
world_length=screen_length*3
rockz=[]
seafloor=world_height-100
#7. PLAYER FUNCTIONS
    #region Movement
def move_player():
    global player_x,player_y
    global player_velocity_x,player_velocity_y
    global player_angle,player_target_angle
    player_y=max(0,min(player_y,world_height))
    player_x=max(0,min(player_x,world_length))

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


#11.ENVRIONMENT FUNCTION
#Camera
def camera():
    global cam_x,cam_y
    look_ahead_x=(player_velocity_x/player_max_speed)*cam_look_ahead
    look_ahead_y=(player_velocity_y/player_max_speed)*cam_look_ahead

    target_cam_x=player_x-(screen_length/2)+look_ahead_x
    target_cam_y=player_y-(screen_height/2)+look_ahead_y

    target_cam_x=max(0,min(target_cam_x,world_length-screen_length))
    target_cam_y=max(0,min(target_cam_y,world_height-screen_height))

    cam_x+=(target_cam_x-cam_x)*cam_smoothing
    cam_y+=(target_cam_y-cam_y)*cam_smoothing

#rock generation
class rock:
    def __init__(self,x):
        global seafloor
        self.x=x
        self.radius=random.randint(8,24)
        self.y=seafloor-self.radius
        self.held=False
        self.grabbable=True
        self.velocity_x=0
        self.velocity_y=0
def generate_rocks():
    global rockz
    rock_x=100
    while rock_x<world_length-100:
        rockz.append(rock(rock_x))
        rock_x += random.randint(120,300)
#12.DRAWING AND RENDERING
def draw_game():
    screen.fill((20,80,120))
    #tesst markers
    pygame.draw.circle(screen, (255,255,255),
            (int(500-cam_x), int(500-cam_y)), 15)
    
    pygame.draw.circle(screen, (255,255,255),
        (int(1500-cam_x), int(1000-cam_y)), 15)
    
    pygame.draw.circle(screen, (255,255,255),
        (int(3000-cam_x), int(2000-cam_y)), 15)
    #delete later

    for rock in rockz:
        rock_screen_x=int(rock.x-cam_x)
        rock_screen_y=int(rock.y-cam_y)
        pygame.draw.circle(screen,(100,100,100),(rock_screen_x,rock_screen_y),rock.radius)

    player_sprite=pygame.Surface((60,30),pygame.SRCALPHA)

    pygame.draw.rect(player_sprite,(255,100,100),(0,0,60,30),border_radius=8)
    rotated_player=pygame.transform.rotate(player_sprite,player_angle)

    player_rect = rotated_player.get_rect(center=(int(player_x-cam_x + 20), int(player_y-cam_y + 20)))
    screen.blit(rotated_player,player_rect)
    pygame.display.update()

#13.GAMELOOP

pygame.init()
clock=pygame.time.Clock()
print("we did it boyz")
running=True
screen = pygame.display.set_mode((screen_length,screen_height))
generate_rocks()

while running:#this is the game loop everything must happen inside it :)
    #region Event handlin
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    #endregion
    
    #region player input
    move_player()
    #endregion
    camera()
    #region drawing
    draw_game()
    #endregion
    clock.tick(60)
#14.CLEANUP


