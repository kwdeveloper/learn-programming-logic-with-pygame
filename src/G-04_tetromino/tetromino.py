import sys
from pygame.locals import *
from game import *

###
#
###
def main():
  loop = True
  game = Game()
  
  while loop:
    for event in pygame.event.get():
      if event.type == QUIT:
        loop = False
        
    keys = pygame.key.get_pressed()
    
    if keys[K_ESCAPE]:
      loop = False
    else:
      game.update(keys)

    pygame.display.update()

  pygame.quit()
  sys.exit()
  
###
#
###
if (__name__ == "__main__"):
  main()

