import pygame
import sys
from pygame.locals import *

RED = pygame.Color(255, 64, 64)
YELLOW = pygame.Color(255, 255, 64)

###
#
###
def main():
  pygame.init()
  pygame.display.set_caption('Shapes')
  screen = pygame.display.set_mode((480, 320))
  clock = pygame.time.Clock()
  rect = pygame.Rect(70, 130, 100, 60)

  while True:
    for event in pygame.event.get():
      if event.type == QUIT:
        pygame.quit()
        sys.exit()
    
    clock.tick(30)
    pygame.draw.rect(screen, RED, rect)
    pygame.draw.circle(screen, YELLOW, (360, 160), 30)
    pygame.display.update()
  
###
#
###
if (__name__ == "__main__"):
  main()
