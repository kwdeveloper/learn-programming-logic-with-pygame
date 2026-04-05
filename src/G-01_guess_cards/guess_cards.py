import random
import os, sys
import pygame
from pygame.locals import *

# Constants
BLACK = pygame.Color(0, 0, 0, 255)
GREEN_1 = pygame.Color(0, 126, 0, 255)
WHITE = pygame.Color(255, 255, 255, 255)
SCR_W = 1159
SCR_H = 615
IMG_W = 83
IMG_H = 130
FPS = 10
ST_BEGIN = 1
ST_RUN   = 2
ST_WAIT  = 3
ST_END   = 4
ST_QUIT  = 5

###
# Returns a list of 52 tuples (rank, suit).
###
def get_full_deck():
  deck = []

  # Rank: 2 ... 10, (J)oker, (Q)ueen, (K)ing, (A)ce
  for r in ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J',
            'Q', 'K', 'A']:
    # Suits: (C)lubs; (H)earts; (S)pades; (D)iamonds
    for s in ['C', 'H', 'S', 'D']:
      deck.append((r, s))

  return deck

###
# Returns a list of 52 dictionaries. Each entry holds
# the attributes for a card in the deck.
###
def get_cards(deck):
  cards = []
  column = 0
  left = 10
  top = 70

  for (rank, suit) in deck:
    # The cards are:
    # rank: A (ace), 2, 3, 4, 5, 6, 7, 8, 9, 10,
    #       J (jack), Q (queen) and K (king)
    # suit: C (clubs), H (hearts), S (spades), D (diamonds)
    # image: 83 x 130 pixels
    filename = 'img/cards/' + str(rank) + suit + '.png'
    img = pygame.image.load_extended(os.path.join(PATH, filename))
    cards.append({'rank': rank,
                  'suit': suit,
                  'img': img,
                  'left': left,
                  'top': top,
                  'hide': False,
                  'selected': False})
    column += 1
    left += IMG_W + 5

    if (column % 13) == 0:
      top += IMG_H + 5
      left = 10
      column = 0

  return cards

###
# Initializes the screen and the random number generator
###
def init():
  random.seed()
  pygame.init()
  pygame.display.set_caption("Guessing the cards")
  return pygame.display.set_mode((SCR_W, SCR_H))

##
# Returns the card the player clicked.
###
def get_clicked_card(cards, clicked, pos):
  for card in cards:
    left = card['left']
    top = card['top']
    rect = pygame.Rect(left, top, IMG_W, IMG_H)
    if rect.collidepoint(pos):
      if card['selected']:
        return None

      same_card = False
      if len(clicked) != 0:
        same_rank = clicked[0]['rank'] == card['rank']
        same_suit = clicked[0]['suit'] == card['suit']
        same_card = same_rank and same_suit
      if not same_card:
        return card
      return None
  
  return None

##
# If both clicked cards are of the same rank, sets the attribute
# 'selected' to true (marks them)
# Returns true if that happens.
###
def mark_selected(clicked):
  if len(clicked) < 2:
    return False
  if clicked[0]['rank'] == clicked[1]['rank']:
    clicked[0]['hide'] = False
    clicked[0]['selected'] = True
    clicked[1]['hide'] = False
    clicked[1]['selected'] = True
    return True
  return False 

###
# Checks if a card was clicked.
# Changes the parameter clicked: adds the clicked card.
# Returns ST_WAIT (card selected) or the current state.
###
def mouse_button_up(st, cards, clicked):
  pos = pygame.mouse.get_pos()
  card = get_clicked_card(cards, clicked, pos)
  if card != None:
    clicked.append(card)
    card['hide'] = False
    return ST_WAIT
  return st

###
# Changes cards
###
def key_up(st, deck, cards, key):
  if key == K_ESCAPE:
    return ST_QUIT, cards
  elif key == K_RETURN:
    if st == ST_BEGIN or st == ST_END:
      cards = []
      random.shuffle(deck)
      cards = get_cards(deck)
      return ST_WAIT, cards
  return st, cards

###
#
###
def show_info(screen, info_time, info_msg):
  screen.fill(GREEN_1)
  screen.blit(info_time, (10, 5))
  screen.blit(info_msg, (100, 5))

###
#
###
def show_deck(screen, cards, card_back):
  for card in cards:
    if card['hide']:
      screen.blit(card_back, (card['left'], card['top']))
    else:
      screen.blit(card['img'], (card['left'], card['top']))

###
#
###
def set_screen_msg(st, myfont, len_selected = -1):
  msg = ''
  if st == ST_BEGIN:
    msg = 'Press Enter to start, Esc to quit.'
  elif st == ST_RUN:
    if len_selected == 0:
      msg = 'Select the first card'
    elif len_selected == 1:
      msg = 'Now select the second card'
  elif st == ST_WAIT:
    msg = ''
  elif st == ST_END:
    msg = 'Press Enter to start, Esc to quit.'
 
  return myfont.render(msg, True, WHITE) 

###
#
###
def hide_unselected_cards(cards):
  for card in cards:
    if not card['selected']:
      card['hide'] = True

###
"""
States: 
- start: before the first run
- running: game running, waiting for the player to select a card
- waiting: after the player selects a card until dt > dt_limit. 
  Shows the selected card during this period
- end: all cards guessed correctly
- quit: quit the game
"""
###
def run():
  # Pygame initialization
  screen = init()
  
  # Timing
  clock = pygame.time.Clock()
  dt_timer = 0
  time_s = 0
  dt_wait = 0
  wait_time = 0
  st = ST_BEGIN
  
  # Graphics
  myfont = pygame.font.SysFont('Impact', 30)
  info_msg = myfont.render('', True, WHITE)
  info_time = myfont.render('', True, WHITE)

  # Card data control
  deck = get_full_deck()
  deck_half_size = len(deck) / 2  # len(deck) must be even
  cards = get_cards(deck)
  clicked = []
  matches = 0
  card_back = pygame.image.load_extended(os.path.join(PATH, 
      'img/cards/card_back.png'))

  while st != ST_QUIT:
    for event in pygame.event.get():
      if event.type == QUIT:
        st = ST_QUIT
      elif event.type == pygame.MOUSEBUTTONUP:
        if st == ST_RUN:
          st = mouse_button_up(st, cards, clicked)
          if st == ST_WAIT:
            dt_wait = 0 
            wait_time = 500

          if len(clicked) == 2:
            if mark_selected(clicked):
              matches += 1 
            clicked = []
      elif event.type == pygame.KEYUP:
        st, cards = key_up(st, deck, cards, event.key)
        if st == ST_WAIT:
          dt_wait = 0 
          wait_time = 3000
    # end for event ...

    show_info(screen, info_time, info_msg)
    if st != ST_BEGIN:
      show_deck(screen, cards, card_back)

    tick = clock.tick(FPS)
    dt_timer += tick

    # Game baheavior driven by its current state
    if st == ST_BEGIN:
      info_msg = set_screen_msg(st, myfont)
    elif st == ST_RUN:
      if dt_timer >= 1000:
        time_s += 1
        dt_timer = 0 
        info_time = myfont.render(str(time_s), True, WHITE)
        info_msg = set_screen_msg(st, myfont, len(clicked))
        
      if matches >= deck_half_size:
        matches = 0
        # TODO: play task completed sound
        st = ST_END
    elif st == ST_WAIT:
      info_msg = set_screen_msg(st, myfont)
      dt_wait += tick
      if dt_wait > wait_time:
        dt_wait = 0
        st = ST_RUN
        hide_unselected_cards(cards)
    elif st == ST_END:
      info_msg = set_screen_msg(st, myfont)
      time_s = 0

    pygame.display.update()

  pygame.quit()
  sys.exit()   
    
###
#
###
PATH = os.path.dirname(os.path.abspath(__file__))

if (__name__ == "__main__"):
  run()

