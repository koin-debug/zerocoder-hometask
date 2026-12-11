import random
import pygame

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

pygame.display.set_caption("Игра Тир")
icon = pygame.image.load("og05/img/icon.jpeg")
pygame.display.set_icon(icon)

target_width = 80
target_height = 80
raw_target_image = pygame.image.load("og05/img/target.png").convert_alpha()
target_image = pygame.transform.scale(raw_target_image, (target_width, target_height))

target_x = random.randint(0, SCREEN_WIDTH - target_width)
target_y = random.randint(0, SCREEN_HEIGHT - target_height)

color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_x, mouse_y = event.pos
            if (
                target_x <= mouse_x <= target_x + target_width
                and target_y <= mouse_y <= target_y + target_height
            ):
                print("Попадание!")
                target_x = random.randint(0, SCREEN_WIDTH - target_width)
                target_y = random.randint(0, SCREEN_HEIGHT - target_height)
                color = (
                    random.randint(0, 255),
                    random.randint(0, 255),
                    random.randint(0, 255),
                )

    screen.fill(color)
    screen.blit(target_image, (target_x, target_y))
    pygame.display.update()
    clock.tick(60)

pygame.quit()