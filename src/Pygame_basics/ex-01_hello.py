import pygame
import sys
from pygame.locals import *

###
#
###
def main():
  pygame.init()
  pygame.display.set_caption('Hello')
  pygame.display.set_mode((480, 320))

  while True:
    for event in pygame.event.get():
      if event.type == QUIT:
        pygame.quit()
        sys.exit()

    pygame.display.update()

###
#
###
if (__name__ == "__main__"):
  main()
