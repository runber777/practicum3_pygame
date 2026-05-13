import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
FPS = 60
PLAYER_SPEED = 5
ARROW_SPEED = 10
BG_SPEED = 5

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Упражнение 3")
clock = pygame.time.Clock()

background_img = pygame.image.load("fon2.jpg").convert()
background_img = pygame.transform.scale(background_img, (WIDTH, HEIGHT))

class Player(pygame.sprite.Sprite):
    def __init__(self, filename, x, y):
        super().__init__()
        self.image = pygame.image.load(filename).convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 120))
        self.rect = self.image.get_rect(topleft=(x, y))
        self.x_speed = 0
        self.y_speed = 0

    def update(self):
        self.rect.x += self.x_speed
        self.rect.y += self.y_speed

        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > HEIGHT:
            self.rect.bottom = HEIGHT

class Enemy(pygame.sprite.Sprite):
    def __init__(self, filename, x, y, speed):
        super().__init__()
        self.image = pygame.image.load(filename).convert_alpha()
        self.image = pygame.transform.scale(self.image, (90, 100))
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = speed

    def update(self):
        self.rect.x += self.speed
        if self.rect.left > WIDTH:
            self.rect.right = 0

class Arrow(pygame.sprite.Sprite):
    def __init__(self, filename, hero):
        super().__init__()
        self.image = pygame.image.load(filename).convert_alpha()
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.hero = hero
        self.active = False
        self.speed = ARROW_SPEED

    def fire(self):
        if not self.active:
            self.active = True
            self.rect.midleft = self.hero.rect.midright

    def update(self):
        if self.active:
            self.rect.x += self.speed
            if self.rect.left > WIDTH:
                self.active = False
                self.rect.x = -1000

hero = Player("valorant.png", 100, 250)
hero2 = Enemy("enemy1.png", 300, 150, 3)
hero3 = Enemy("enemy2.png", 500, 350, 4)
arrow = Arrow("arrow.png", hero)

all_sprites = pygame.sprite.Group()
all_sprites.add(hero)
all_sprites.add(hero2)
all_sprites.add(hero3)
all_sprites.add(arrow)

enemies = pygame.sprite.Group()
enemies.add(hero2)
enemies.add(hero3)

bg_x = 0
running = True

while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                arrow.fire()

    keys = pygame.key.get_pressed()

    hero.x_speed = 0
    hero.y_speed = 0

    if keys[pygame.K_LEFT]:
        if hero.rect.left > 0:
            hero.x_speed = -PLAYER_SPEED
        else:
            bg_x = (bg_x + BG_SPEED) % WIDTH

    if keys[pygame.K_RIGHT]:
        if hero.rect.right < WIDTH:
            hero.x_speed = PLAYER_SPEED
        else:
            bg_x = (bg_x - BG_SPEED) % WIDTH

    if keys[pygame.K_UP]:
        hero.y_speed = -PLAYER_SPEED

    if keys[pygame.K_DOWN]:
        hero.y_speed = PLAYER_SPEED

    hero.update()
    hero2.update()
    hero3.update()
    arrow.update()

    if pygame.sprite.spritecollide(arrow, enemies, dokill=True):
        arrow.active = False
        arrow.rect.x = -1000

    screen.blit(background_img, (bg_x - WIDTH, 0))
    screen.blit(background_img, (bg_x, 0))

    all_sprites.draw(screen)

    pygame.display.update()

pygame.quit()