import time
import sys

LOGO = r"""
888b     d888  .d88888b.   .d8888b.   d888   
8888b   d8888 d88P" "Y88b d88P  Y88b d8888   
88888b.d88888 888     888 Y88b.        888   
888Y88888P888 888     888  "Y888b.     888   
888 Y888P 888 888     888     "Y88b.   888   
888  Y8P  888 888     888       "888   888   
888   "   888 Y88b. .d88P Y88b  d88P   888   
888       888  "Y88888P"   "Y8888P"  8888888 
"""

def animate_logo():

    GREEN = "\033[92m"
    RESET = "\033[0m"

    sys.stdout.write("\033[H\033[J")
    
    for char in LOGO:
        sys.stdout.write(GREEN + char + RESET)
        sys.stdout.flush()
        
        time.sleep(0.005) 
    

if __name__ == "__main__":
    try:
        animate_logo()
    except KeyboardInterrupt:
        sys.exit()