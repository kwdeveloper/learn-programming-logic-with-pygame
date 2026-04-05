###
# Assorted utility functions for Pygame programs
###

###
# Checks if a pygame.Rect object, moving straight from the current
# position to another one would pass through a given "barrier"
# rectangle
#  
# cur: Rect object current position
# fut: Rect object future position
# barrier: Rect object that can sit between cur and future position
#
###
def pass_through(cur, fut, barrier):
  # Horizontal movement
  if cur.top == fut.top:
    # Moving rectangle and barrier rectangle in the same
    # "y-axis region"
    if cur.bottom >= barrier.top and cur.top <= barrier.bottom:
      # Moving from left to right
      if cur.right < barrier.left and fut.left > barrier.right:
        return True
      
      # Moving from right to left
      if cur.left > barrier.right and fut.right < barrier.left:
        return True
        
  # Vertical movement
  if cur.left == fut.left:
    # Moving rectangle and barrier rectangle in the same
    # "x-axis region"
    if cur.right >= barrier.left and cur.left <= barrier.right:
      # Moving from top to bottom
      if cur.bottom < barrier.top and fut.top > barrier.bottom:
        return True
        
      # Moving from bottom to up
      if cur.top > barrier.bottom and fut.bottom < barrier.top:
        return True

  return False

###  
#
###
def collides_or_pass(cur, fut, wall):
  if fut.colliderect(wall) or pass_through(cur, fut, wall):
    return True
    
  return False
  
