import pygame
import sys
from pygame.locals import *

BLACK = pygame.Color(0, 0, 0, 255)
WHITE = pygame.Color(255, 255, 255, 255)

###
def main():
  # Screen initialization
  pygame.init()
  screen = pygame.display.set_mode((480, 320))
  pygame.display.set_caption("Writing text")

  # Text
  myfont = pygame.font.SysFont('Arial', 25)
  text = myfont.render("Hello, world!", True, WHITE)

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
    screen.blit(text, (50, 50))
    pygame.display.update()

  pygame.quit()
  sys.exit()

###
#
###
if (__name__ == "__main__"):
  main()
