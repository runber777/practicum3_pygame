import pygame
import time


pygame.init()


window_width = 800
window_height = 600
file_fon = "fon.jpg"


window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Игра v1.0")


back_fon = pygame.image.load(file_fon)
back_fon = pygame.transform.scale(back_fon, (window_width, window_height))


speed = 0
shift_fona = 0


running = True
clock = pygame.time.Clock()


while running:
   for event in pygame.event.get():
       if event.type == pygame.QUIT:
           running = False


       if event.type == pygame.KEYDOWN:
           if event.key == pygame.K_LEFT:
               speed = -5
           if event.key == pygame.K_RIGHT:
               speed = 5


       if event.type == pygame.KEYUP:
           if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
               speed = 0


   shift_fona = (shift_fona + speed) % window_width


   window.blit(back_fon, (shift_fona - window_width, 0))
   window.blit(back_fon, (shift_fona, 0))


   pygame.display.update()
   clock.tick(60)


pygame.quit()
