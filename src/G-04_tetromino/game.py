###
import copy
import random
from pygame.locals import *

from constants import *
from graphics import *
from piece import *
from shapes import *

###
#
###
class Game:
  ###
  def __init__(self):
    self.state = ST_WAIT

    self.graphics = Graphics()
    self.graphics.set_info_txt(START_MSG)
    self.counter = 0
    self.graphics.set_counter_txt(self.counter)
    self.score = 0
    self.graphics.set_score_txt(self.score)
    self.speed = 1
    self.graphics.set_speed_txt(self.speed)

    self.landed = self.get_board()  # TODO: redundant? see start()
    self.piece = None
    self.next_piece = None

    self.clock = pygame.time.Clock()
    self.dt = 0
    self.delay = 1000
  
    random.seed()

  ###
  def update(self, keys):
    if self.state == ST_WAIT:
      if keys[K_RETURN]:
        self.state = self.start()
    elif self.state == ST_RUN:
      self.state = self.run(keys)
    elif self.state == ST_PAUSED:
      if keys[K_p]:
        self.state = ST_RUN
    
    self.dt += self.clock.tick(FPS)
    self.graphics.draw_board(
        self.piece, self.next_piece, self.landed)

  ###
  def start(self):
    self.landed = self.get_board()
    self.piece = self.set_piece(self.get_new_piece())
    self.next_piece = self.get_new_piece()
    self.graphics.set_info_txt('')
    self.counter += 1
    self.graphics.set_counter_txt(self.counter)
    self.score = 0
    return ST_RUN

  ###
  def run(self, keys):
    if keys[K_UP]:
      self.piece.rotate(self.landed)
    elif keys[K_RIGHT]:
      self.piece.go_right(self.landed)
    elif keys[K_LEFT]:
      self.piece.go_left(self.landed)
    elif keys[K_PAGEDOWN]:
      if self.delay > 500:
        self.delay -= 100
        self.speed += 1
        self.graphics.set_speed_txt(self.speed)
    elif keys[K_PAGEUP]:
      if self.delay < 1000:
        self.delay += 100
        self.speed -= 1
        self.graphics.set_speed_txt(self.speed)
    elif keys[K_p]:
      return ST_PAUSED

    new_state = self.state
          
    if self.dt > self.delay:
      self.dt = 0
      status = self.piece.check_collision(self.landed)

      if status == PIECE_LANDED or status == PIECE_ON_TOP:
        self.land(self.piece)
        
        if self.piece.top <= 0:
          new_state = ST_WAIT
          self.graphics.set_info_txt(START_MSG)
        else:
          tmp = self.set_piece(self.next_piece)
          if tmp == None:
            new_state = ST_WAIT
            self.graphics.set_info_txt(START_MSG)
          else:
            self.piece = tmp
            self.next_piece = self.get_new_piece()
      elif status == PIECE_FREE:
        self.piece.go_down()
      else:
        print('Error: unknown piece status', status)
        
      self.score += self.del_full_row()
      self.graphics.set_score_txt(self.score)

    return new_state

  ###
  def get_board(self):
    board = []
    for i in range(0, ROWS):
      board.append([0] * COLS)
    return board
  
  ###
  def set_piece(self, piece):
    piece.left = random.randint(0, COLS - 5)

    # No need to check ... if there are no landed pieces
    if len(self.landed) == 0:
      return piece

    # Test order matters: if the piece is beyond board
    # limits, overlaps() will fail
    if (not piece.side_limits() and 
        not piece.overlaps(self.landed)):
      return piece

    index = list(range (0, COLS - 1))
    random.shuffle(index)

    for i in index:
      piece.left = i
      # Test order matters: if the piece is beyond board
      # limits, overlaps() will fail
      if (not piece.side_limits() and 
          not piece.overlaps(self.landed)):
        return piece
    
    return None

  ###
  def get_new_piece(self):
    rand_shape = random.randint(0, len(ALL_SHAPES) - 1)
    shape = copy.deepcopy(ALL_SHAPES[rand_shape])
    tile_type = random.randint(1, N_TILE_TYPES)
    
    for rotated in shape:
      for row in rotated:
        for col in range(0, len(row)):
          if row[col] == 1:
            row[col] = tile_type

    piece = Piece(shape)
    piece.rotation = random.randint(0, len(shape) - 1)
    return piece

  ###
  def land(self, piece):
    cur_shape = piece.shape[piece.rotation]
    left = piece.left
    top = piece.top

    for i in range(0, len(cur_shape)):
      for j in range(0, len(cur_shape[i])):
        if cur_shape[i][j] != 0:
          self.landed[top + i][left + j] = cur_shape[i][j]

  ###
  def del_full_row(self):
    ind = 0
    counter = 0

    for row in self.landed:
      if not 0 in row:
        del(self.landed[ind])
        self.landed.insert(0, [0] * COLS)
        counter += 1
      ind += 1
      
    return counter
