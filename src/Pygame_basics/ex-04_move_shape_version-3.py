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
def move_xy(keys, x, y, radius):  # TODO: change name to move_circle
  if keys[K_LEFT]:
    x = max(x - STEP, radius)
  elif keys[K_RIGHT]:
    x = min(x + STEP, SCR_W - radius)
  elif keys[K_UP]:
    y = max(y - STEP, radius)
  elif keys[K_DOWN]:
    y = min(y + STEP, SCR_H - radius)

  return x, y
    
###
#
###
def main():
  pygame.init()
  pygame.display.set_caption('Shapes')
  screen = pygame.display.set_mode((SCR_W, SCR_H))
  clock = pygame.time.Clock()
  rect = pygame.Rect(70, 130, 100, 60)
  c_x = 360
  c_y = 160
  c_r = 30

  while True:
    for event in pygame.event.get():
      if event.type == QUIT:
        pygame.quit()
        sys.exit()
        
    keys = pygame.key.get_pressed()        
    c_x, c_y = move_xy(keys, c_x, c_y, c_r)
    
    clock.tick(30)
    screen.fill(BLACK)
    pygame.draw.rect(screen, RED, rect)
    pygame.draw.circle(screen, YELLOW, (c_x, c_y), c_r)
    pygame.display.update()
  
###
#
###
if (__name__ == "__main__"):
  main()
