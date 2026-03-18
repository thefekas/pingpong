import pygame
from pygame.locals import *
import random
pygame.init()
WIDTH = 700
HEIGHT = 500
SKY_BLUE = (135, 206, 235)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong Game")
font = pygame.font.Font(None, 36)
paddle_img = pygame.image.load("ball.jpeg")
ball_img = pygame.image.load("bar.jpeg")
class Paddle(pygame.sprite.Sprite):
    def __init__(self, x, y, controls):
        super().__init__()
        self.image = pygame.transform.scale(paddle_img, (20, 100))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 5
        self.controls = controls
    def update(self):
        keys = pygame.key.get_pressed()
        if self.controls == 'a_d':
            if keys[K_a] and self.rect.top > 0:
                self.rect.y -= self.speed
            if keys[K_d] and self.rect.bottom < HEIGHT:
                self.rect.y += self.speed
        elif self.controls == 'left_right':
            if keys[K_LEFT] and self.rect.top > 0:
                self.rect.y -= self.speed
            if keys[K_RIGHT] and self.rect.bottom < HEIGHT:
                self.rect.y += self.speed
class Ball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.scale(ball_img, (20, 20))
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, HEIGHT // 2)
        self.speed_x = random.choice([-3, 3])
        self.speed_y = random.choice([-3, 3])
    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
            self.speed_y = -self.speed_y
paddle1 = Paddle(10, HEIGHT // 2 - 50, 'a_d')
paddle2 = Paddle(WIDTH - 30, HEIGHT // 2 - 50, 'left_right')
ball = Ball()
all_sprites = pygame.sprite.Group()
all_sprites.add(paddle1, paddle2, ball)
running = True
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
    all_sprites.update()
    if ball.rect.left <= 0:
        screen.fill(SKY_BLUE)
        text = font.render("Game Over, Right Player Wins!", True, (255,255,255))
        screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - text.get_height()//2))
        pygame.display.flip()
        pygame.time.wait(3000)
        running = False
    elif ball.rect.right >= WIDTH:
        screen.fill(SKY_BLUE)
        text = font.render("Game Over, Left Player Wins!", True, (255,255,255))
        screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - text.get_height()//2))
        pygame.display.flip()
        pygame.time.wait(3000)
        running = False
    else:
        if pygame.sprite.collide_rect(ball, paddle1) or pygame.sprite.collide_rect(ball, paddle2):
            ball.speed_x = -ball.speed_x
        screen.fill(SKY_BLUE)
        all_sprites.draw(screen)
        pygame.display.flip()
    clock.tick(60)
pygame.quit()
