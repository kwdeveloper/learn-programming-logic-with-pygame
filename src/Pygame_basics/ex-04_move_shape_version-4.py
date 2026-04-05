import pygame
import sys
from pygame.locals import *

BLACK = pygame.Color(0, 0, 0)
RED = pygame.Color(255, 64, 64)
YELLOW = pygame.Color(255, 255, 64)
SCR_W = 480
SCR_H = 320
STEP = 5

###
#
###
def move_xy(keys, c_rect, rect):  # TODO: change name to move_circle
  diameter = c_rect.width  # or c_rect.height
  radius = c_rect.width / 2  # or c_rect.height / 2

  if keys[K_LEFT]:
    c_rect.left = max(c_rect.left - STEP, 0)
  elif keys[K_RIGHT]:
    c_rect.left = min(c_rect.left + STEP, SCR_W - diameter)
  elif keys[K_UP]:
    c_rect.top = max(c_rect.top - STEP, 0)
  elif keys[K_DOWN]:
    c_rect.top = min(c_rect.top + STEP, SCR_H - diameter)
    
  if rect.colliderect(c_rect):
    if keys[K_LEFT]:
      c_rect.left = rect.left + rect.width
    elif keys[K_RIGHT]:
      c_rect.left = rect.left - diameter
    elif keys[K_UP]:
      c_rect.top = rect.top + rect.height
    elif keys[K_DOWN]:
      c_rect.top = rect.top - diameter

  return c_rect.left + radius, c_rect.top + radius 
    
###
#
###
def main():
  pygame.init()
  pygame.display.set_caption('Shapes - Collision')
  screen = pygame.display.set_mode((SCR_W, SCR_H))
  clock = pygame.time.Clock()
  rect = pygame.Rect(70, 130, 100, 60)
  c_x = 360
  c_y = 160
  c_r = 30
  c_rect = pygame.Rect(c_x - c_r, c_y - c_r, 2 * c_r, 2 * c_r)

  while True:
    for event in pygame.event.get():
      if event.type == QUIT:
        pygame.quit()
        sys.exit()
        
    keys = pygame.key.get_pressed()        
    c_x, c_y = move_xy(keys, c_rect, rect)
    
    clock.tick(30)
    screen.fill(BLACK)
    pygame.draw.rect(screen, RED, rect)
    c_rect = pygame.draw.circle(screen, YELLOW, (c_x, c_y), c_r)
    pygame.display.update()
  
###
#
###
if (__name__ == "__main__"):
  main()
