ST_LOCKED   = 1
ST_UNLOCKED = 2

###
def main():
  state = ST_LOCKED
  
  while True:
    key = ""
    print("Press [C]oin or [P]ass")
    
    if state == ST_LOCKED:
      key = input("Insert a coin to pass. ")
      if key == 'c' or key == 'C':
        state = ST_UNLOCKED
    elif state == ST_UNLOCKED:
      key = input("You can pass now. ")
      if key == 'p' or key == 'P':
        state = ST_LOCKED
      elif key == 'c' or key == 'C':
        print("Returning coin. Turnstyle is already unlocked. ")

    if key == "x" or key == "X":
      return
    
###
#
###
if (__name__ == "__main__"):
  main()
