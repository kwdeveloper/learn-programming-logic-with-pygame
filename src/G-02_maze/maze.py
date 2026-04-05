#
import os, sys
import pygame
from pygame.locals import *
from utils import *

### Constants
# Vertical walls configuration (10 x 9)
V_GRID = (
  (0, 0, 0, 0, 0, 0, 1, 0, 0),
  (1, 0, 0, 0, 0, 1, 1, 0, 1),
  (0, 0, 0, 0, 1, 1, 0, 0, 0),
  (1, 1, 1, 1, 1, 0, 0, 1, 1),
  (1, 1, 0, 0, 0, 0, 0, 1, 1),
  (0, 0, 0, 1, 1, 1, 0, 0, 0),
  (0, 0, 0, 1, 0, 1, 1, 1, 0),
  (1, 1, 0, 0, 1, 0, 1, 0, 1),
  (1, 1, 0, 0, 0, 0, 0, 1, 1),
  (0, 0, 1, 0, 1, 0, 0, 1, 0)
)

# Horizontal walls configuration (9 x 10)
H_GRID = (
  (1, 0, 1, 1, 1, 1, 0, 0, 1, 1),
  (0, 1, 1, 1, 1, 0, 0, 1, 0, 0),
  (0, 0, 0, 1, 0, 0, 1, 1, 0, 0),
  (0, 0, 1, 0, 0, 1, 1, 0, 0, 1),
  (0, 0, 1, 1, 0, 0, 1, 0, 1, 0),
  (1, 1, 1, 0, 1, 0, 0, 1, 1, 0),
  (1, 0, 1, 1, 1, 1, 0, 0, 1, 1),
  (0, 0, 0, 1, 1, 1, 1, 0, 0, 0),
  (0, 0, 0, 0, 1, 1, 0, 1, 0, 0)
)

#
TOP = 50
WALL_THICK = 5
WDW_HEIGHT_ = 650
WDW_HEIGHT = WDW_HEIGHT_ + (3 * WALL_THICK)
WDW_WIDTH_ = 600
WDW_WIDTH = WDW_WIDTH_ + (2 * WALL_THICK)
CELL_H = (WDW_HEIGHT_ - TOP) / 10  # Cell height
CELL_W = WDW_WIDTH_ / 10  # Cell width
#
RED1 = pygame.Color(255, 64, 64, 128)
GREEN1 = pygame.Color(64, 255, 64, 128)
WHITE = pygame.Color(255, 255, 255, 255)
BLACK = pygame.Color(0, 0, 0, 255)

# States
ST_IDLE = 0
ST_RUN  = 1
ST_MOVE = 2
ST_END  = 3


###
def make_grid():
  # TODO: check if V_GRID and H_GRID dimensions match
  
  grid = []

  # Vertical walls
  for i in range(10): 
    for j in range(9):
      if V_GRID[i][j] == 0:
        continue
          
      # left, top, width, height
      grid.append(pygame.Rect((j+1)*CELL_W + WALL_THICK, 
                              (i*CELL_H) + TOP + WALL_THICK,
                              WALL_THICK,
                              CELL_H))
      
  # Horizontal walls
  for i in range(9):
    for j in range(10):
      if H_GRID[i][j] == 0:
        continue
        
      # left, top, width, height
      grid.append(pygame.Rect(j*CELL_W + WALL_THICK,
                              (i+1)*CELL_H + TOP + WALL_THICK,
                              CELL_W,
                              WALL_THICK))

  # Four more rectangles to make the maze outer walls
  # top left to top right
  grid.append(pygame.Rect(0, 0, WDW_WIDTH, WALL_THICK))
  # bottom left to bottom right
  grid.append(pygame.Rect(0, WDW_HEIGHT - WALL_THICK, WDW_WIDTH,
      WALL_THICK))
  # top left to bottom left
  grid.append(pygame.Rect(0, 0, WALL_THICK, WDW_HEIGHT))
  # top right to bottom right
  grid.append(pygame.Rect(WDW_WIDTH - WALL_THICK, 0, WALL_THICK, 
      WDW_HEIGHT))
  
  # Another wall from left to right separates the text area from 
  # the maze grid
  grid.append(pygame.Rect(0, CELL_H - WALL_THICK, WDW_WIDTH,
      WALL_THICK))
    
  return grid
   
###
#
###
def check_wall_collision(cur, fut, grid, keys):  
  collides = False
  barrier = pygame.Rect(0, 0, 0, 0)
  
  for wall in grid:
    if collides_or_pass(cur, fut, wall):
      collides = True
      barrier = wall
      break

  if collides:
    if keys[K_LEFT]:
      fut.left = barrier.right + 1
    elif keys[K_RIGHT]:
      fut.right = barrier.left - 1
    elif keys[K_UP]:
      fut.top = barrier.bottom + 1
    elif keys[K_DOWN]:
      fut.bottom = barrier.top - 1 
      
    return True

  return False  
    
###
def main():
  pygame.init()
  screen = pygame.display.set_mode((WDW_WIDTH, WDW_HEIGHT))
  pygame.display.set_caption("Maze")
  hit_sound = pygame.mixer.Sound(os.path.join(PATH, "sounds/cartoon054.wav"))

  # The grid holds the maze walls
  grid_surface = pygame.Surface((WDW_WIDTH, WDW_HEIGHT))
  grid = make_grid()
  for wall in grid:
    pygame.draw.rect(grid_surface, RED1, wall)
      
  # Other elements
  start_pos = (WALL_THICK + 2, WDW_HEIGHT - 35, 25, 25)
  player = pygame.Rect(start_pos)
  start_r = pygame.Rect(0, WDW_HEIGHT - CELL_H, WALL_THICK, CELL_H)
  end_r = pygame.Rect(WDW_WIDTH - WALL_THICK, CELL_H, WALL_THICK,
      CELL_H)
  
  pygame.font.init()
  myfont = pygame.font.SysFont('Comic Sans MS', 20)
  text_surface = myfont.render(
      'Welcome to MAZE! Press enter to start.', True, WHITE)
  
  clock = pygame.time.Clock()
  FPS = 30
  STEP = 3
  dt = 0
  time_s = 0
  state = ST_IDLE

  while state != ST_END:
    for event in pygame.event.get():
      if event.type == QUIT:
        state = ST_END

    keys = pygame.key.get_pressed()

    if keys[K_ESCAPE]:
      state = ST_END
    elif keys[K_RETURN]:
      if state != ST_RUN:
        state = ST_RUN
        dt = 0
        time_s = 0

    cur_pos = player.copy()
    
    if state == ST_RUN:
      if keys[K_LEFT]:
        player.left -= STEP
        state = ST_MOVE
      elif keys[K_RIGHT]:
        player.left += STEP
        state = ST_MOVE
      elif keys[K_UP]:
        player.top -= STEP
        state = ST_MOVE
      elif keys[K_DOWN]:
        player.top += STEP
        state = ST_MOVE
      # else:
        # print("Other key")

    if state == ST_MOVE:
      if (player.colliderect(end_r) or 
          pass_through(cur_pos, player, end_r)):
        hit_sound.play()  # TODO: play the endgame sound
        player = pygame.Rect(start_pos)
        state = ST_IDLE
      elif check_wall_collision(cur_pos, player, grid, keys):
        hit_sound.play()
      
    screen.fill(BLACK)
    screen.blit(grid_surface, (0, 0))
    screen.blit(text_surface, (10, 10))
    pygame.draw.rect(screen, WHITE, player)
    pygame.draw.rect(screen, BLACK, start_r)
    pygame.draw.rect(screen, BLACK, end_r)
    pygame.display.update()

    if state == ST_MOVE:
      state = ST_RUN

    dt += clock.tick(FPS)
    if state == ST_RUN and dt >= 1000:
      time_s += 1
      text_surface = myfont.render(str(time_s), True, WHITE)
      dt = 0
  # end while
  
  pygame.quit()
  sys.exit()
# end main()

  
###
# Starting point
###
PATH = os.path.dirname(os.path.abspath(__file__))

if (__name__ == "__main__"):
  main()

