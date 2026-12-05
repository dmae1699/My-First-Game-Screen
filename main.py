import pygame
pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("My first game screen")
screen.fill((58, 58, 58))
image = pygame.image.load("image.png")
image = pygame.transform.scale(image, (300, 300))
screen.blit(image, (100, 100))
pygame.display.update()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
