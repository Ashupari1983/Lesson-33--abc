import pygame
import random

SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
SPEED = 2
FONT_SIZE = 72
CHANGE_COLOR = pygame.USEREVENT + 1

pygame.init()

bg = pygame.transform.scale(pygame.image.load('bg.png'), (SCREEN_WIDTH, SCREEN_HEIGHT))
font = pygame.font.SysFont('Ariel', FONT_SIZE)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        pygame.draw.rect(self.image, color, [0, 0, width, height])
        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):
        self.rect.x = max(min(self.rect.x + x_change, SCREEN_WIDTH - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + y_change, SCREEN_HEIGHT - self.rect.height), 0)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Move the Square with Arrow Keys")
all_sprites = pygame.sprite.Group()

sprite1 = Sprite(pygame.Color('blue'), 50, 50)
sprite1.rect.x, sprite1.rect.y = random.randint(0, SCREEN_WIDTH - 50), random.randint(0, SCREEN_HEIGHT - 50)
all_sprites.add(sprite1)

sprite2 = Sprite(pygame.Color('black'), 50, 50)
sprite2.rect.x, sprite2.rect.y = random.randint(0, SCREEN_WIDTH - 50), random.randint(0, SCREEN_HEIGHT - 50)
all_sprites.add(sprite2)

won = False
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == CHANGE_COLOR:
            sprite2.image.fill(random.choice(['red', 'green', 'yellow', 'purple', 'orange']))

    if not won:
        keys = pygame.key.get_pressed()
        x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * SPEED
        y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * SPEED
        sprite1.move(x_change, y_change)

        if sprite1.rect.colliderect(sprite2.rect):
            pygame.event.post(pygame.event.Event(CHANGE_COLOR))
            all_sprites.remove(sprite2)
            won = True

    screen.blit(bg, (0, 0))
    all_sprites.draw(screen)
    if won:
        text = font.render("You Win!", True, pygame.Color('black'))
        screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 - text.get_height() // 2))

    pygame.display.flip()
    clock.tick(90)
