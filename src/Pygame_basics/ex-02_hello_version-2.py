import pygame
import sys
from pygame.locals import *

###
#
###
def main():
  pygame.init()
  pygame.display.set_caption('Hello - Version 2')
  pygame.display.set_mode((480, 320))
  clock = pygame.time.Clock()

  while True:
    for event in pygame.event.get():
      if event.type == QUIT:
        pygame.quit()
        sys.exit()
    
    clock.tick(30)
    pygame.display.update()
  
###
#
###
if (__name__ == "__main__"):
  main()
