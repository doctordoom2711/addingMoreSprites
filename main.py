import pygame
import random

pygame.init()
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Sprite Collision Score")

font = pygame.font.SysFont(None, 36)
clock = pygame.time.Clock()

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, color, pos):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=pos)

player = GameSprite((0, 255, 0), (250, 200))
enemies = pygame.sprite.Group()

for _ in range(7):
    x = random.randint(50, 450)
    y = random.randint(50, 350)
    enemy = GameSprite((255, 0, 0), (x, y))
    enemies.add(enemy)

all_sprites = pygame.sprite.Group(player, *enemies)
score = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: player.rect.x -= 5
    if keys[pygame.K_RIGHT]: player.rect.x += 5
    if keys[pygame.K_UP]: player.rect.y -= 5
    if keys[pygame.K_DOWN]: player.rect.y += 5

    collided = pygame.sprite.spritecollide(player, enemies, dokill=True)
    score += len(collided)

    screen.fill((30, 30, 30))
    all_sprites.draw(screen)
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()