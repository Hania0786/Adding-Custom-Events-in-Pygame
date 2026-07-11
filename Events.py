import pygame

pygame.init()

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Custom Event")

sprite1 = pygame.Rect(150, 180, 80, 80)
sprite2 = pygame.Rect(410, 180, 80, 80)

color1 = (255, 0, 0)
color2 = (0, 0, 255)

CHANGE_COLOR = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR, 1000)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == CHANGE_COLOR:
            if color1 == (255, 0, 0):
                color1 = (0, 255, 0)
                color2 = (255, 255, 0)
            else:
                color1 = (255, 0, 0)
                color2 = (0, 0, 255)

    screen.fill((255, 255, 255))

    pygame.draw.rect(screen, color1, sprite1)
    pygame.draw.rect(screen, color2, sprite2)

    pygame.display.update()

pygame.quit()