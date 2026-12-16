import asyncio
import random
from sys import exit

import pygame

# asyncio lets the same code run on the desktop and in the browser (pygbag):
# every loop hands control back to the browser once per frame.

pygame.init()
clock = pygame.time.Clock()

game_height = 640
game_width = 470
window = pygame.display.set_mode((game_width, game_height))
pygame.display.set_caption("Flappy Cosmo")

cosmo_image = pygame.image.load("images/cosmo.png").convert_alpha()
stadium_image = pygame.image.load("images/stadium2.png").convert()
ground_image = pygame.image.load("images/ground1.png").convert_alpha()

# Colors
NAVY = (0, 46, 93)
ROYAL = (0, 98, 184)
LIGHT_BLUE = (90, 160, 230)
WHITE = (245, 247, 250)

PIPE_WIDTH = 52
PIPE_LENGTH = 800


def make_pillar(cap_at_bottom):
    """Draw a BYU-blue stadium pillar with a striped cap, like the stadium roof.

    Same size (52 x 800) and hitbox as the old pipe images, so the gameplay
    doesn't change.
    """
    surface = pygame.Surface((PIPE_WIDTH, PIPE_LENGTH), pygame.SRCALPHA)

    # Pillar body with a highlight and a shadow for some depth
    body = pygame.Rect(3, 0, PIPE_WIDTH - 6, PIPE_LENGTH)
    pygame.draw.rect(surface, ROYAL, body)
    pygame.draw.rect(surface, LIGHT_BLUE, (body.x + 5, 0, 6, PIPE_LENGTH))
    pygame.draw.rect(surface, NAVY, (body.right - 9, 0, 9, PIPE_LENGTH))
    for y in range(0, PIPE_LENGTH, 48):
        pygame.draw.rect(surface, WHITE, (body.x, y, body.width, 6))
    pygame.draw.rect(surface, NAVY, body, 2)

    # Striped cap on the end that faces the gap
    cap_height = 26
    cap_y = PIPE_LENGTH - cap_height if cap_at_bottom else 0
    cap = pygame.Rect(0, cap_y, PIPE_WIDTH, cap_height)
    pygame.draw.rect(surface, WHITE, cap)
    for x in range(0, PIPE_WIDTH, 13):
        pygame.draw.rect(surface, ROYAL, (x, cap_y, 7, cap_height))
    pygame.draw.rect(surface, NAVY, cap, 2)

    return surface


pipe_top_image = make_pillar(cap_at_bottom=True)
pipe_bottom_image = make_pillar(cap_at_bottom=False)

scroll_speed = 2
cosmo_start_position = (100, 270)
score = 0

# Default pygame font: works the same on every system and in the browser
font = pygame.font.Font(None, 36)
title_font = pygame.font.Font(None, 72)
message_font = pygame.font.Font(None, 30)


def draw_text(text, text_font, position, anchor="center", color=WHITE):
    """Draw text with a navy outline so it stays readable over the stadium."""
    label = text_font.render(text, True, color)
    outline = text_font.render(text, True, NAVY)
    rect = label.get_rect(**{anchor: position})
    for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (2, 2)):
        window.blit(outline, rect.move(dx, dy))
    window.blit(label, rect)


class Ground(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = ground_image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def update(self):
        self.rect.x -= scroll_speed
        if self.rect.x <= - game_width:
            self.kill()


class Cosmo(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = cosmo_image
        self.rect = self.image.get_rect()
        self.rect.center = cosmo_start_position
        self.vel = 0
        self.flap = False
        self.alive = True

    def update(self, flap_pressed):
        self.vel += 0.5
        if self.vel > 7:
            self.vel = 7
        if self.rect.y < 545:
            self.rect.y += int(self.vel)
        if self.vel == 0:
            self.flap = False

        if flap_pressed and not self.flap and self.rect.y > 0 and self.alive:
            self.flap = True
            self.vel = -7


class Pipes(pygame.sprite.Sprite):
    def __init__(self, x, y, image, pipe_type):
        pygame.sprite.Sprite.__init__(self)
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.enter = False
        self.exit = False
        self.passed = False
        self.pipe_type = pipe_type

    def update(self):
        self.rect.x -= scroll_speed
        if self.rect.x <= - game_width:
            self.kill()

        global score
        if self.pipe_type == 'bottom':
            if cosmo_start_position[0] > self.rect.topleft[0] and not self.passed:
                self.enter = True
            if cosmo_start_position[0] > self.rect.topright[0] and not self.passed:
                self.exit = True
            if self.enter and self.exit and not self.passed:
                self.passed = True
                score += 1


def handle_events():
    """Handle quitting and return True if the player clicked or tapped this frame."""
    tapped = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type in (pygame.MOUSEBUTTONDOWN, pygame.FINGERDOWN):
            tapped = True
    return tapped


async def main():
    global score
    #Cosmo
    cosmo = pygame.sprite.GroupSingle()
    cosmo.add(Cosmo())

    #Pipes
    pipe_timer = 0
    pipes = pygame.sprite.Group()

    #Ground
    ground_x = 0
    ground_y = 564
    ground = pygame.sprite.Group()
    ground.add(Ground(ground_x, ground_y))

    run = True
    while run:
        tapped = handle_events()
        #Reset Frame
        window.fill((0, 0, 0))
        #User input: SPACE, mouse click or touch
        user_input = pygame.key.get_pressed()
        flap_pressed = user_input[pygame.K_SPACE] or tapped
        #Draw Background
        window.blit(stadium_image, (0, 0))
        #Infinite Ground
        if len(ground) <= 2:
            ground.add(Ground(game_width, ground_y))
        #Draw objects
        ground.draw(window)
        cosmo.draw(window)
        pipes.draw(window)

        # # Debug: Draw Hitboxes
        # for pipe in pipes:
        #     pygame.draw.rect(window, (255, 0, 0), pipe.rect, 2)  # Red box for pipes
        #
        # pygame.draw.rect(window, (0, 255, 0), cosmo.sprite.rect, 2)  # Green box for Cosmo

        # Show Score
        draw_text('Score: ' + str(score), font, (20, 20), anchor="topleft")

        #Update objects
        if cosmo.sprite.alive:
            ground.update()
            pipes.update()
        cosmo.update(flap_pressed)

        # Collision Detection
        collision_pipes = pygame.sprite.spritecollide(cosmo.sprites()[0], pipes, False)
        collision_ground = pygame.sprite.spritecollide(cosmo.sprites()[0], ground, False)
        if collision_pipes or collision_ground:
            cosmo.sprite.alive = False
            if collision_ground:
                draw_text('Game Over', title_font, (game_width // 2, game_height // 2 - 20))
                draw_text('Press R or tap to restart', message_font,
                          (game_width // 2, game_height // 2 + 30))
                if user_input[pygame.K_r] or tapped:
                    score = 0
                    break

        #Spawn Pipes
        if pipe_timer <= 0 and cosmo.sprite.alive:
            x_top = 550
            x_bottom = 550
            y_top = random.randint(-600, -480)
            y_bottom = y_top + random.randint(110, 140) + pipe_bottom_image.get_height()
            pipes.add(Pipes(x_top, y_top, pipe_top_image, 'top'))
            pipes.add(Pipes(x_bottom, y_bottom, pipe_bottom_image, 'bottom'))
            pipe_timer = random.randint(120, 180)
        pipe_timer -= 1.5

        clock.tick(60)
        pygame.display.update()
        await asyncio.sleep(0)


# Menu
async def menu():
    while True:
        tapped = handle_events()

        # Draw Menu
        window.fill((0, 0, 0))
        window.blit(stadium_image, (0, 0))
        window.blit(ground_image, (0, 564))
        window.blit(cosmo_image, (100, 250))
        draw_text('Flappy Cosmo', title_font, (game_width // 2, 190))
        draw_text('Press SPACE or tap to start', message_font, (game_width // 2, 340))

        # User Input
        user_input = pygame.key.get_pressed()
        if user_input[pygame.K_SPACE] or tapped:
            await main()

        clock.tick(60)
        pygame.display.update()
        await asyncio.sleep(0)


asyncio.run(menu())
