import pygame
import os, sys
from pygame.locals import *

BLACK = pygame.Color(0, 0, 0, 255)

###
def main():
  # Screen initialization
  pygame.init()
  screen = pygame.display.set_mode((600, 336))
  pygame.display.set_caption("Image")
  
  # Image
  img = pygame.image.load_extended(os.path.join(PATH, "python-logo-only.png"))
  img_l = 165
  img_t = 5

  # Control
  clock = pygame.time.Clock()
  run = True

  # Main loop
  while run:
    for event in pygame.event.get():
      if event.type == QUIT:
        run = False

    clock.tick(30)
    screen.fill(BLACK)
    screen.blit(img, (img_l, img_t))
    pygame.display.update()

  pygame.quit()
  sys.exit()

###
#
###
PATH = os.path.dirname(os.path.abspath(__file__))

if (__name__ == "__main__"):
  main()
