import pygame

pygame.init()

# Размеры окна
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Настройки
FPS = 60
PLAYER_SPEED = 5
BG_SPEED = 5

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Упражнение 2")

clock = pygame.time.Clock()

background_img = pygame.image.load("fon2.jpg").convert()
background_img = pygame.transform.scale(background_img, (WINDOW_WIDTH, WINDOW_HEIGHT))

player_img = pygame.image.load("valorant.png").convert_alpha()

class Player(pygame.sprite.Sprite):
    def __init__(self, filename, x=100, y=250, x_speed=0, y_speed=0):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(filename).convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 120))
        self.rect = self.image.get_rect()
        self.hero_x = x
        self.hero_y = y
        self.x_speed = x_speed
        self.y_speed = y_speed

        self.rect.x = self.hero_x
        self.rect.y = self.hero_y

    def update(self):
        self.rect.x += self.x_speed
        self.rect.y += self.y_speed

        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > WINDOW_HEIGHT:
            self.rect.bottom = WINDOW_HEIGHT

all_sprites = pygame.sprite.Group()

hero = Player("valorant.png", x=100, y=250)
all_sprites.add(hero)

bg_x = 0
running = True

while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    hero.x_speed = 0
    hero.y_speed = 0

    if keys[pygame.K_LEFT]:
        if hero.rect.left > 0:
            hero.x_speed = -PLAYER_SPEED
        else:
            bg_x = (bg_x + BG_SPEED) % WINDOW_WIDTH

    if keys[pygame.K_RIGHT]:
        if hero.rect.right < WINDOW_WIDTH:
            hero.x_speed = PLAYER_SPEED
        else:
            bg_x = (bg_x - BG_SPEED) % WINDOW_WIDTH

    if keys[pygame.K_UP]:
        hero.y_speed = -PLAYER_SPEED

    if keys[pygame.K_DOWN]:
        hero.y_speed = PLAYER_SPEED

    hero.update()

    if hero.rect.left < 0:
        hero.rect.left = 0
    if hero.rect.right > WINDOW_WIDTH:
        hero.rect.right = WINDOW_WIDTH

    screen.blit(background_img, (bg_x - WINDOW_WIDTH, 0))
    screen.blit(background_img, (bg_x, 0))

    all_sprites.draw(screen)

    pygame.display.update()

pygame.quit()

