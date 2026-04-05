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
  pygame.display.set_caption("Timer")

  # Text
  myfont = pygame.font.SysFont('Arial', 25)
  text = myfont.render("0", True, WHITE)

  # Control
  clock = pygame.time.Clock()
  dt_timer = 0
  time_s = 0
  run = True

  # Main loop
  while run:
    for event in pygame.event.get():
      if event.type == QUIT:
        run = False

    dt_timer += clock.tick(30)
    screen.fill(BLACK)
    screen.blit(text, (50, 50))
    pygame.display.update()
    
    if dt_timer >= 1000:
      dt_timer = 0
      time_s += 1
      text = myfont.render(str(time_s), True, WHITE)

  pygame.quit()
  sys.exit()

###
#
###
if (__name__ == "__main__"):
  main()
