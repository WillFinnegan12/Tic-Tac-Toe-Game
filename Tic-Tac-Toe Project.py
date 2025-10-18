import pygame, sys     # Imports pygame and system
import numpy as np     # Import numpy to help create game board

pygame.init()      # Initializes pygame


#Constants

# Screen Constants
LENGTH=600
HEIGHT=600
ROWS=3
COLUMNS=3
LINE_WIDTH=10

#Colors
RED=(255,0,0)
BLUE=(0,0,255)
BLACK=(0,0,0)
BG_COLOR=(192,192,192)   # Silver



screen = pygame.display.set_mode( (LENGTH,HEIGHT) )   # Creates pygame display of 600x600
pygame.display.set_caption( "TIC TAC TOE" )           # Creates Title for display
screen.fill( BG_COLOR )                                      # Fills display with color

board=np.zeros( (ROWS,COLUMNS) )                     # Creates 2D list containing rows and columns of 0s

def drawlines():
    # Vert Lines
    pygame.draw.line( screen , BLACK , (200,50) , (200,550) , LINE_WIDTH )
    pygame.draw.line( screen , BLACK , (400,50) , (400,550) , LINE_WIDTH )
    # Horiz Line
    pygame.draw.line( screen , BLACK , (50,200) , (550,200) , LINE_WIDTH )
    pygame.draw.line( screen , BLACK , (50,400) , (550,400) , LINE_WIDTH )

def mark_square(row,col,player):
    board[row][col]=player

def available_square(row,col):
    return board[row][col]==0

def is_board_full():
    for row in range(ROWS):
        for col in range(COLUMNS):
            if board[row][col]==0:
                return False
    return True


        

drawlines()

# Main loop to keep game running
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:          # Closes system if user wants to quit/Also keep game open until quit
            sys.exit()

    pygame.display.update()                   # Allows for us to change game
