import pygame

# Screen parameters
SCR_W = 540
SCR_H = 630
BLACK = pygame.Color(0, 0, 0, 255)
WHITE = pygame.Color(255, 255, 255, 255)
FPS = 10

# Board
ROWS = 16
COLS = 10
#
TILE_SZ = 30
BOARD_L = TILE_SZ
BOARD_TOP = 2 * TILE_SZ
BOARD_R = BOARD_L + COLS * TILE_SZ
BOARD_R_SHIFT = BOARD_R + TILE_SZ
BOARD_T_SHIFT_5 = BOARD_TOP + 5*TILE_SZ
BOARD_T_SHIFT_6 = BOARD_TOP + 6*TILE_SZ
BOARD_T_SHIFT_7 = BOARD_TOP + 7*TILE_SZ
N_TILE_TYPES = 4

# Message
START_MSG = 'Press Enter to start or Esc to quit.'

# Piece movement control
PIECE_FREE   = 0
PIECE_LANDED = 1 
PIECE_ON_TOP = 2

# Game states
ST_END = 1
ST_RUN = 2
ST_WAIT = 3
ST_PAUSED = 4
ST_QUIT = 5

