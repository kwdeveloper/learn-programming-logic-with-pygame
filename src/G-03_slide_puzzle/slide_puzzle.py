import math
import random
import os, sys
import pygame
from pygame.locals import *

# Colors
BLACK = pygame.Color(0, 0, 0, 255)
GREEN_1 = pygame.Color(0, 126, 0, 255)
WHITE = pygame.Color(255, 255, 255, 255)

# Screen parameters
SCR_W = 388
SCR_H = 413
IMG_W = 87
IMG_H = 87
SHIFT_H = 50
BLANK_TILE = 0

# Other parameters
FPS = 10
ST_WAIT = 1
ST_RUN  = 2
ST_END  = 3
ST_QUIT = 4

###
# order: number of rows and columns (square matrix order)
###
def get_tiles(order):
  # Example: an order 3 board will have 9 tiles
  n_tiles = order * order
  tiles = []
  column = 0
  left = 20
  top = SHIFT_H

  for i in range(1, n_tiles):
    filename = 'img/red/t_' + str(i) + '.png'
    img = pygame.image.load_extended(os.path.join(PATH, filename))
    tiles.append(
      {'id': i,
       'pos': i,
       'img': img,
       'left': left,
       'top': top})

    column += 1
    left += IMG_W

    # Jump to the next row
    if (column % order) == 0:
      top += IMG_H
      left = 20
      column = 0

  empty = pygame.Surface((IMG_W, IMG_H))
  empty.fill(BLACK)
  tiles.append(
    {'id': BLANK_TILE,
     'pos': n_tiles,
     'img': empty,
     'left': left,
     'top': top})

  return tiles

##
# tiles: list of tiles that makes the board
# mouse_xy: position (x, y) where the mouse was clicked
###
def get_clicked_tile(tiles, mouse_xy):
  for tile in tiles:
    left = tile['left']
    top = tile['top']
    tile_r = pygame.Rect(left, top, IMG_W, IMG_H)
    if tile_r.collidepoint(mouse_xy):
      return tile
    #
  #
  return None

###
# Returns true if tile_1 and tile_2 are in the same row in
# a board with size "order"
###
def same_row(tile_1, tile_2, order):
  order_ = order * 1.0  # Python 2 compatibility
  row_1 = math.ceil(tile_1['pos'] / order_)
  row_2 = math.ceil(tile_2['pos'] / order_)
  if row_1 == row_2:
    return True
  return False

###
# Swap the tiles so the selected one will take the
# blank tile's place and vice versa
###
def swap(selected, blank):
  tmp = dict(selected)
  selected['pos'] = blank['pos']
  selected['left'] = blank['left']
  selected['top'] = blank['top']
  blank['pos'] = tmp['pos']
  blank['left'] = tmp['left']
  blank['top'] = tmp['top']

###
# Search the list of tiles for a tile whose ID is "id"
###
def search(id, tiles):
  for tile in tiles:
    if tile['id'] == id:
      return tile
  return None

###
# Search the list of tiles for the "blank" tile
###
def search_blank(tiles):
  blank = search(BLANK_TILE, tiles)
  if blank == None:
    print("Error: didn't find the blank tile!")
    sys.exit()
  return blank

###
# Check if the tiles are neighbors
###
def neighbors(tile_1, tile_2, order):
  pos_1 = tile_1['pos']
  pos_2 = tile_2['pos']

  above = pos_1 == (pos_2 - order)
  under = pos_1 == (pos_2 + order)
  if above or under:
    return True

  if same_row(tile_1, tile_2, order):
    on_right = pos_1 == (pos_2 + 1)
    on_left = pos_1 == (pos_2 - 1)
    if on_right or on_left:
      return True

  return False

###
# Get the tile in the list of tiles located in the position pos
###
def get_tile(tiles, pos):
  for tile in tiles:
    if tile['pos'] == pos:
      return tile
  return None

###
# Get the tile's list of neighbors
###
def get_neighbors(tile, tiles, order):
  n = []
  max_pos = order * order
  pos = tile['pos']

  # Previous row tile
  if (pos - order) >= 1:
    t = get_tile(tiles, pos - order)
    if t != None:
      n.append(t)

  # Next row tile
  if (pos + order) <= max_pos:
    t = get_tile(tiles, pos + order)
    if t != None:
      n.append(t)

  # Left tile
  if (pos - 1) >= 1:
    t = get_tile(tiles, pos - 1)
    if t != None:
      if same_row(tile, t, order):
        n.append(t)

  # Right tile
  if (pos + 1) <= max_pos:
    t = get_tile(tiles, pos + 1)
    if t != None:
      if same_row(tile, t, order):
        n.append(t)

  return n

###
# Swap the clicked tile with the blank tile
###
def swap_with_blank(tiles, order, mouse_xy):
  # Which tile did the player hit?
  selected = get_clicked_tile(tiles, mouse_xy)
  if selected == None:
    return

  # Search the blank tile
  blank = search_blank(tiles)

  # Check if the selected and the blank tiles are neighbors
  if neighbors(selected, blank, order):
    # If they're neighbors we can swap them
    swap(selected, blank)

  return

###
# Shuffle the list of tiles
# Note that if we randomly reorganize the tiles, the puzzle
# could become unsolvable. Instead, we swap the tiles like
# a player would do by repeatedly swapping the blank tile
# with one of its neighbors.
#
# - tiles: set of tiles
# - runs: number of moves we'll make
# - order: number of rows and columns (square matrix order)
###
def shuffle(tiles, runs, order):
  blank = search_blank(tiles)

  for i in range(0, runs):
    n = get_neighbors(blank, tiles, order)

    if len(n) <= 0:
      print("Error: blank tile doesn't have neighbors!")
      sys.exit()

    random.shuffle(n)
    swap(blank, n[0])

###
# Is the puzzle completed?
###
def completed(tiles):
  for tile in tiles:
    if (tile['id'] != BLANK_TILE and
        tile['id'] != tile['pos']):
      return False
  return True

###
# Initialization
###
def init():
  random.seed()
  pygame.init()
  pygame.display.set_caption("Slide Puzzle")
  return pygame.display.set_mode((SCR_W, SCR_H))

###
#
###
def main():
  order = 4
  screen = init()
  state = ST_WAIT
  tiles = []

  myfont = pygame.font.SysFont('Impact', 20)
  info_msg = myfont.render('Press Enter to start or Esc to quit.',
                           True, WHITE)

  error_msg = 'The board must be a 3x3 or 4x4 tile set.'
  assert order > 2 and order < 5, error_msg

  clock = pygame.time.Clock()

  while state != ST_QUIT:
    for event in pygame.event.get():
      if event.type == QUIT:
        state = ST_QUIT
      elif event.type == pygame.KEYUP:
        if event.key == K_ESCAPE:
          state = ST_QUIT
        elif event.key == K_RETURN:
          if state == ST_WAIT or state == ST_END:
            state = ST_RUN
            info_msg = myfont.render('', True, WHITE)
            tiles = get_tiles(order)
            shuffle(tiles, order*order*10, order)
      elif event.type == pygame.MOUSEBUTTONUP:
        if state == ST_RUN:
          swap_with_blank(tiles, order, pygame.mouse.get_pos())

    if state == ST_RUN and completed(tiles):
      state = ST_END

    if state == ST_END:
      info_msg = myfont.render(
          'Well done! Press Enter to restart or Esc to quit.',
          True, WHITE)

    clock.tick(FPS)
    screen.fill(BLACK)
    screen.blit(info_msg, (10, 5))

    for tile in tiles:
      screen.blit(tile['img'], (tile['left'], tile['top']))

    pygame.display.update()

  pygame.quit()
  sys.exit()

###
#
###
PATH = os.path.dirname(os.path.abspath(__file__))

if (__name__ == "__main__"):
  main()
