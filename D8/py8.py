import pygame
import random
import math
from pygame import mixer
import io

# Initialize Pygame
pygame.init()

screen = pygame.display.set_mode((800, 600)) # Set the window size
title = pygame.display.set_caption("Space Invaders") # Set the window title

icon = pygame.image.load("learning/D8/ovni.png") # Load the icon image
pygame.display.set_icon(icon) # Set the window icon

background = pygame.image.load("learning/D8/galaxy.jpg") # Load the background image

soundtrack = mixer.music.load("learning/D8/track.mp3") # Load the background music
mixer.music.set_volume(0.3) # Set the volume for the background music
mixer.music.play(-1) # Play the background music in a loop
shoot_bullet_sound = mixer.Sound("learning/D8/fire.mp3") # Load the bullet sound effect
bullet_hit_sound = mixer.Sound("learning/D8/hit.mp3") # Load the bullet hit sound effect

def font_to_bytes(font):
    with open(font, 'rb') as f:
        ttf_bytes = f.read()
    return io.BytesIO(ttf_bytes)

score_value = 0
font_bytes = font_to_bytes('learning/D8/FreeSansBold.ttf')
font = pygame.font.Font(font_bytes, 32) # Set the font and size
textx = 10 # x position of the score
texty = 10 # y position of the score

end_font = pygame.font.Font(font_bytes, 64) # Font for game over text
end_textx = 200
end_texty = 250

def show_score(x, y):
    score = font.render(f"Score: {score_value}", True, (255, 255, 255)) # Render the score text
    screen.blit(score, (x, y)) # Draw the score on the screen

def game_over_text(x, y):
    over_text = end_font.render("GAME OVER", True, (255, 255, 255)) # Render the game over text
    screen.blit(over_text, (x, y)) # Draw the game over text on the screen

player = pygame.image.load("learning/D8/space.png") # Load the player image
playerx = 368 # Initial x position of the player
playery = 530 # Initial y position of the player
dx = 0 # Change in x position
dy = 0 # Change in y position

enemy = []
enemyx = []
enemyy = []
dxe = []
dye = []
enemy_count = 5

for i in range(enemy_count):
    enemy.append(pygame.image.load("learning/D8/alien.png")) # Load the enemy image
    enemyx.append(random.randint(0, 736)) # Initial x position of the enemy
    enemyy.append(16) # Initial y position of the enemy
    dxe.append(0.1) # Change in x position of the enemy
    dye.append(64) # Change in y position of the enemy

bullet = pygame.image.load("learning/D8/bullet.png") # Load the bullet image
bulletx = 0 # Initial x position of the bullet
bullety = 480 # Initial y position of the bullet
dxb = 0 # Change in x position of the bullet
dyb = 0.3 # Change in y position of the bullet
bullet_state = False # True = bullet is visible | False = bullet is not visible

def is_collision(ex, ey, px, py):
    # distance = ((ex - px) ** 2 + (ey - py) ** 2) ** 0.5
    distance = math.sqrt(math.pow(ex - px, 2) + math.pow(ey - py, 2))
    if distance < 27:
        return True
    else:
        return False

def shoot_bullet(x, y):
    global bullet_state
    bullet_state = True
    screen.blit(bullet, (x, y + 10)) # Draw the bullet at the given position

def player_draw(x, y):
    screen.blit(player, (x, y)) # Draw the player at the given position

def enemy_draw(x, y, ene):
    screen.blit(enemy[ene], (x, y)) # Draw the enemy at the given position

# Main loop
executing = True
while executing:

    # screen.fill((144, 144, 248)) # Fill the screen with a (RGB) color
    screen.blit(background, (0, 0)) # Draw the background image
    
    # Event handling
    for event in pygame.event.get():
        
        # Quit event
        if event.type == pygame.QUIT:
            executing = False
        # Key press events
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                dx = -0.2
            if event.key == pygame.K_RIGHT:
                dx = 0.2
            if event.key == pygame.K_SPACE:
                if not bullet_state:
                    bulletx = playerx
                    shoot_bullet(bulletx, bullety)
                    shoot_bullet_sound.play()
        # Key release events
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                dx = 0
    
    # Update player position
    playerx += dx
    if playerx <= 0:
        playerx = 0
    elif playerx >= 736:
        playerx = 736

    # Update enemy position
    for e in range(enemy_count):
        enemyx[e] += dxe[e]
        if enemyx[e] <= 0:
            dxe[e] = 0.1
            enemyy[e] += dye[e]
        elif enemyx[e] >= 736:
            dxe[e] = -0.1
            enemyy[e] += dye[e]
        if enemyy[e] > 580:
            enemyy[e] = 16
    
        # Bullet-Enemy collision detection
        collision = is_collision(enemyx[e], enemyy[e], bulletx, bullety)
        if collision and bullet_state:
            bullety = 480
            bullet_state = False
            enemyx[e] = random.randint(0, 736)
            enemyy[e] = 16
            score_value += 1
            bullet_hit_sound.play()

        # Player-Enemy collision detection
        collision_pe = is_collision(enemyx[e], enemyy[e], playerx, playery)
        if collision_pe or enemyy[e] > 540:
            for k in range(enemy_count):
                enemyy[k] = 2000
            game_over_text(end_textx, end_texty)
            show_score(textx, texty)
            # Wait for 2 seconds before quitting
            pygame.display.update()
            pygame.time.delay(2000)
            # End the game
            executing = False
        
        enemy_draw(enemyx[e], enemyy[e], e) # Draw the enemy

    # Update bullet position
    if bullety <= -64:
        bullety = 480
        bullet_state = False
    if bullet_state:
        shoot_bullet(bulletx, bullety)
        bullety -= dyb
    
    

    # update screen | Frame rate
    player_draw(playerx, playery) # Draw the player
    show_score(textx, texty) # Show the score
    
    pygame.display.update() # Update the display

    