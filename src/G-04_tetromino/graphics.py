import os, pygame
from constants import *

###
#
###
class Graphics:
  SHIFT_R = BOARD_R + TILE_SZ

  ###
  # Initialization (constructor)
  ###
  def __init__(self):
    pygame.init()
    pygame.display.set_caption('Tetromino')

    self.screen = pygame.display.set_mode((SCR_W, SCR_H))
    self.myfont = pygame.font.SysFont('Impact', 18)
    self.info_txt = self.myfont.render('', True, WHITE)
    self.counter_txt = self.myfont.render('', True, WHITE)
    self.score_txt = self.myfont.render('', True, WHITE)
    self.speed_txt = self.myfont.render('', True, WHITE)

    self.create_tiles()
    self.generate_background()

  ###
  #
  ###
  def create_tiles(self):
    self.tiles = {}
    self.tiles[1] = pygame.image.load_extended(os.path.join(self.PATH, 'img/t_01.png'))
    self.tiles[2] = pygame.image.load_extended(os.path.join(self.PATH, 'img/t_02.png'))
    self.tiles[3] = pygame.image.load_extended(os.path.join(self.PATH, 'img/t_03.png'))
    self.tiles[4] = pygame.image.load_extended(os.path.join(self.PATH, 'img/t_04.png'))
    assert len(self.tiles) == \
        N_TILE_TYPES, 'Program error: incorrect number of tiles'

  ###
  #
  ###
  def generate_background(self):
    tile_back = pygame.image.load_extended(os.path.join(self.PATH, 'img/t_00.png'))
    self.background = pygame.Surface((SCR_W, SCR_H))

    for i in range(0, COLS):
      for j in range(0, ROWS):
        self.background.blit(tile_back, (TILE_SZ*i, TILE_SZ*j))  
    
  ###
  #
  ###
  def draw_shape(self, piece, shift_x = 0):
    shape = piece.shape[piece.rotation]
    x = piece.left * TILE_SZ + BOARD_L
    y = piece.top * TILE_SZ + BOARD_TOP
    dy = 0
    
    for row in shape:
      for col in range(0, len(row)):
        tile_type = row[col]
        if tile_type != 0:
          self.screen.blit(self.tiles[tile_type], 
                           (x + (col*TILE_SZ) + shift_x,
                           (y + dy*TILE_SZ)))
      dy += 1

  ###
  #
  ###
  def draw_board_tiles(self, board):
    dy = 0
    for row in board:
      for col in range(0, len(row)):
        tile_type = row[col]
        if tile_type != 0:
          self.screen.blit(self.tiles[tile_type],
                            (BOARD_L + col*TILE_SZ, 
                            BOARD_TOP + dy*TILE_SZ))
      dy += 1

  ###
  #
  ###
  def draw_board(self, piece, next_piece, landed):
    self.screen.fill(BLACK)
    self.screen.blit(self.background, (BOARD_L, BOARD_TOP))
    
    if piece != None:
      self.draw_shape(piece)
    
    self.draw_board_tiles(landed)
    
    if next_piece != None:
      self.draw_shape(next_piece, BOARD_R_SHIFT)
      
    self.screen.blit(self.info_txt, (TILE_SZ, TILE_SZ))  
    self.screen.blit(self.counter_txt,
        (BOARD_R_SHIFT, BOARD_T_SHIFT_5))
    self.screen.blit(self.score_txt, 
        (BOARD_R_SHIFT, BOARD_T_SHIFT_6))
    self.screen.blit(self.speed_txt, 
        (BOARD_R_SHIFT, BOARD_T_SHIFT_7))

  ###
  #
  ###
  def set_info_txt(self, text):
    self.info_txt = self.myfont.render(text, True, WHITE)

  ###
  #
  ###
  def set_counter_txt(self, counter):
    self.counter_txt = self.myfont.render(
        'Round: ' + str(counter), True, WHITE)

  ###
  #
  ###
  def set_score_txt(self, score):
    self.score_txt = self.myfont.render(
        'Score: ' + str(score), True, WHITE)

  ###
  #
  ###
  def set_speed_txt(self, speed):
    self.speed_txt = self.myfont.render(
        'Speed: ' + str(speed), True, WHITE)

  PATH = os.path.dirname(os.path.abspath(__file__))

