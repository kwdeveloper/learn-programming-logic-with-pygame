import pygame
import sys
from pygame.locals import *

BLACK = pygame.Color(0, 0, 0)
RED = pygame.Color(255, 64, 64)
YELLOW = pygame.Color(255, 255, 64)
STEP = 5

###
#
###
def move_xy(keys, x, y):
  if keys[K_LEFT]:
    x -= STEP
  elif keys[K_RIGHT]:
    x += STEP
  elif keys[K_UP]:
    y -= STEP
  elif keys[K_DOWN]:
    y += STEP

  return x, y
    
###
#
###
def main():
  pygame.init()
  pygame.display.set_caption('Shapes')
  screen = pygame.display.set_mode((480, 320))
  clock = pygame.time.Clock()
  rect = pygame.Rect(70, 130, 100, 60)
  x = 360
  y = 160

  while True:
    for event in pygame.event.get():
      if event.type == QUIT:
        pygame.quit()
        sys.exit()
        
    keys = pygame.key.get_pressed()        
    x, y = move_xy(keys, x, y)
    
    clock.tick(30)
    screen.fill(BLACK)
    pygame.draw.rect(screen, RED, rect)
    pygame.draw.circle(screen, YELLOW, (x, y), 30)
    pygame.display.update()
  
###
#
###
if (__name__ == "__main__"):
  main()
