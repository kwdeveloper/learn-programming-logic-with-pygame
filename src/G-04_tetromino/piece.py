import pygame
from constants import COLS, ROWS, PIECE_FREE, PIECE_LANDED, \
    PIECE_ON_TOP

###
#
###
class Piece:
  ###
  #
  ###
  def __init__(self, shape):
    self.shape = shape
    self.left = 0
    self.top = 0
    self.rotation = 0

  ###
  #
  ###
  def rotate(self, landed):
    rotation = self.rotation

    self.rotation += 1
    if self.rotation >= len(self.shape):
      self.rotation = 0

    # Undo move
    if not self.rotation_valid(landed):
      self.rotation = rotation

  ###
  #
  ###
  def rotation_valid(self, landed):
    # Check if the shape hit the board's bottom
    cur_shape = self.shape[self.rotation]
    rows = len(cur_shape)
    if (self.top + rows) > ROWS:
      return False

    # Test order matters: overlaps() will fail if the
    # piece is beyond board limits.
    if self.side_limits() or self.overlaps(landed):  
      return False
    return True

  ###
  #
  ###
  def overlaps(self, landed):
    cur_shape = self.shape[self.rotation]
    x = self.left
    y = self.top
    rows = len(cur_shape)
    cols = len(cur_shape[0])

    for i in range(0, rows):
      for j in range(0, cols):
        if (cur_shape[i][j] != 0 and 
            landed[i + y][j + x] != 0) :
          return True
          
    return False 

  ###
  #
  ###
  def side_limits(self):
    cur_shape = self.shape[self.rotation]

    rows = len(cur_shape)
    cols = len(cur_shape[0])
    left = self.left

    for i in range(0, rows):
      for j in range(0, cols):
        if cur_shape[i][j] != 0:
          pos = (left + j)
          if pos < 0 or pos >= COLS:
            return True
      
    return False

  ###
  #
  ###
  def go_right(self, landed):
    self.left += 1

    # Undo move.
    # Test order matters: overlaps() will fail if
    # the piece is beyond board limits.
    if self.side_limits() or self.overlaps(landed):  
      self.left -= 1
    
  ###
  #
  ###
  def go_left(self, landed):
    self.left -= 1

    # Test order matters: overlaps() will fail if
    # the piece is beyond board limits.
    if self.side_limits() or self.overlaps(landed):  
      self.left += 1
      
  ###
  #
  ###
  def go_down(self):
    self.top += 1

  ###
  # Collision means the piece touched the board's bottom or
  # another piece's top
  ###
  def check_collision(self, landed):
    left = self.left
    top = self.top
    cur_shape = self.shape[self.rotation]
    rows = len(cur_shape)
    cols = len(cur_shape[0])
    
    for i in range(0, rows):
      y = top + i
      
      for j in range(0, cols):
        if cur_shape[i][j] == 0:
          continue

        # Check if the shape hit the board's bottom
        if y >= (ROWS - 1):  # TODO: BOTTOM = ROWS - 1
          return PIECE_LANDED
        
        x = left + j

        # Checks if the piece hit the top of any of 
        # the already landed pieces
        if landed[y+1][x] != 0:
          return PIECE_ON_TOP
      
    return PIECE_FREE
