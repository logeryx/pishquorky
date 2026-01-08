
### Pishquorky
# Martin Mensik, I. rocnik
# zimni semestr roku 2024/25
# Programovani NPRG030


from tkinter import *

#region window for choosing grid size
choosingWindow = Tk()
choosingWindow.geometry("465x130+250+150")
choosingWindow.iconbitmap("resources/tictactoe.ico")
choosingWindow.title("Pishquorky - Main menu")

heading = Label(choosingWindow,text="Choose the size of the playing area:",padx=15)
heading.grid(row=1,column=1)

input_width_height = IntVar()
small_radio  = Radiobutton(choosingWindow, text = "Small", variable=input_width_height, value = 10)
medium_radio = Radiobutton(choosingWindow, text = "Medium", variable=input_width_height, value = 20)
large_radio  = Radiobutton(choosingWindow, text = "Large", variable=input_width_height, value = 30)
medium_radio.invoke() # medium is selected by default
small_radio.grid(row=2,column=1)
medium_radio.grid(row=3,column=1)
large_radio.grid(row=4,column=1)

heading = Label(choosingWindow,text="Choose the game mode:",padx=10)
heading.grid(row=1,column=2)

game_mode = IntVar()
pvp_radio = Radiobutton(choosingWindow, text = "Player vs Player (local)", variable=game_mode, value = 0)
pva_radio = Radiobutton(choosingWindow, text = "Player vs Algorithm", variable=game_mode, value = 1)
ava_radio = Radiobutton(choosingWindow, text = "Algorithm vs Algorithm", variable=game_mode, value = 2)
pva_radio.invoke() # Player vs Algorithm is selected by default
pvp_radio.grid(row=2,column=2)
pva_radio.grid(row=3,column=2)
ava_radio.grid(row=4,column=2)

heading = Label(choosingWindow,text="First symbol:",padx=10)
heading.grid(row=1,column=3)

symbol_option = StringVar()
x_radio = Radiobutton(choosingWindow, text = "X", variable=symbol_option, value = 'X')
o_radio = Radiobutton(choosingWindow, text = "O", variable=symbol_option, value = 'O')
x_radio.invoke() # X is selected by default
x_radio.grid(row=2,column=3)
o_radio.grid(row=3,column=3)

# button indexes from 0 to height/width - 1
width = int()
height = int()
# first symbol to be played (X/O)
chosen_symbol = str()
# determines gamemode for functions (0 := PvP, 1 := PvAlgorithm, 2 : simulation of AvA)
gamemode = int()

def submitButton():
    global width, height, chosen_symbol, gamemode
    width = input_width_height.get()
    height = width
    chosen_symbol = symbol_option.get()
    choosingWindow.destroy()
    gamemode = game_mode.get()

submit_button = Button(choosingWindow, text = "Submit", command=submitButton)
submit_button.grid(row=5, column=1, columnspan=3)

choosingWindow.mainloop()
#endregion

#region inicialization of the main window:
window = Tk()
window.geometry(f"{32*width}x{32*height}+200+20") #32, because the size of the image in the button is 28 px plus the button has a padding of 2 px on all sides 
window.iconbitmap("resources/tictactoe.ico")
window.title("Pishquorky")
window.minsize(32*width,32*height)
window.maxsize(32*width,32*height)
#endregion 

import pishquorkyFunctions # root window has to be created first

# 2D list with pointers to all buttons [row][column]
buttonGrid = [None] * (height+2) # +2 := grid is surrounded with dummy buttons, functioning as stoppers
for row in range(height+2):
    buttonGrid[row]= [None] * (width+2) # +2 := grid is surrounded with dummy buttons, functioning as stoppers

# places all playable buttons in buttonGrid (they begin as blanks) ("surrounding" dummy buttons are not visibly placed on the window)
for row in range(1,height+1):
    for column in range(1,width+1):
        buttonGrid[row][column] = pishquorkyFunctions.Button1(window, row, column)

# places all the dummy button pointers
for first_and_last_row in range(width+2):
    buttonGrid[0][first_and_last_row] = pishquorkyFunctions.Button1(window) # first row
    buttonGrid[-1][first_and_last_row] = pishquorkyFunctions.Button1(window) # last row
for sides in range(1,height+1):
    buttonGrid[sides][0] = pishquorkyFunctions.Button1(window) # left side excluding first and last
    buttonGrid[sides][-1] = pishquorkyFunctions.Button1(window) # right side also excluding first and last

# send global variables to separate function file
pishquorkyFunctions.setButtonGrid(buttonGrid,height,width,chosen_symbol,window, gamemode)

if width: # if player has selected at least one of the size options, (width != 0) start the game (isn't true when player closes choosingWindow with [X])
    window.mainloop()