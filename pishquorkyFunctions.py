from tkinter import *
from tkinter import messagebox

#region load images
blank =         PhotoImage(file = "resources/blank.png", height = 28, width = 28)
cross =         PhotoImage(file = "resources/cross.png", height = 28, width = 28)
circle =        PhotoImage(file = "resources/circle.png", height = 28, width = 28)
last_cross =    PhotoImage(file = "resources/lastCross.png", height = 28, width = 28)
last_circle =   PhotoImage(file = "resources/lastCircle.png", height = 28, width = 28)
winner_X_img =  PhotoImage(file = "resources/winnerCross.png", height = 28, width = 28)
winner_O_img =  PhotoImage(file = "resources/winnerCircle.png", height = 28, width = 28)
#endregion

class Button1():
    """
    Extension of tkinter Button with useful variables and automatic placement on the window grid.
    """
    def __init__(self,window : Tk, row : int = -1, column : int = -1):

        self.row = row 
        self.column = column
        self.symbol = None # can also have values 'X','O'
        self.isBlank = True

        if row == -1:
            self.isDummy = True
        else:
            self.isDummy = False

        self.button = Button(window, image=blank, padx=0, pady=0, borderwidth=1, width=28, height=28)
        self.button["command"] = lambda: symbol(self)

        if row != -1: # when no row, column is inputed, then the button is not placed on the window
            self.button.grid(row=self.row,column=self.column)

#region global variables, which must remain unchanged, they have to be set by setButtonGrid() from main file
# which symbol plays first (human player)
chosen_symbol = str()

# pointer to main window
window = None

# changes if and when algorithmChooseNextTurn() is used 
# values: (0 := PvP, 1 := PvAlgorithm, 2 := simulation of AvA)
game_mode = int()

height = int()
width = int()

# used for adding valid buttons (with proximity offests from last button) to algorithm_possible_moves
proximity = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
#endregion

"the following variables are being changed from inside funcions"
#region global variables
# holds information which symbol will be placed by symbol() function played
last_symbol = 'X'

# true if a symbol is ready to be placed, false if the game is over or if it's the algorithm's turn
ready_to_place = True

# global list with pointers to all buttons, height, width (has to be et in main file)
buttonGrid = list()

# last played button is stored, so it can be highlighted for the player
last_button = None # Dummy; will be assigned value in setButtonGrid()

# depth of minimax search
algorithm_inteligence = 3

# where can algorithm place symbols
algorithm_possible_moves = set()
#endregion
        
def setButtonGrid(grid : list, grid_height : int, grid_width : int, 
                  player_chosen_symbol : str, pointer_to_main_window, gamemode : int) -> None:
    """
    Assignes given values (grid, grid_height, grid_width, player_chosen_symbol, pointer_to_main_window, gamemode) 
    to global variables in file pishquorkyFunctions.py
    and creates a dummy last_symbol for the first turn.
    """
    global buttonGrid, height, width, last_button, chosen_symbol, window, last_symbol, game_mode

    buttonGrid = grid
    height = grid_height
    width = grid_width
    chosen_symbol = player_chosen_symbol
    last_symbol = player_chosen_symbol
    window = pointer_to_main_window
    game_mode = gamemode

    last_button = buttonGrid[0][0] # first of the dummies created in pishquorky.py
    last_button.symbol = 'X'
    last_button.row = 1
    last_button.column = 1 # mustn't be 0,0 for evaluateState() to work
    
#region symbol placement functions
def markWinner(x1_sgn : int, x2_sgn : int, row : int, column : int) -> bool:
    """
    Ends the game by shutting off the symbol() function and displaying where the winning 5 (or longer) is.
    Prints who is the winner to the console.
    Creates a pop-up window with the option to play again.
    """
    global ready_to_place, last_button, last_symbol, algorithm_inteligence
    ready_to_place = False

    # load correct winning image
    if last_symbol == 'X':
        winner_img = winner_X_img
    else:
        winner_img = winner_O_img


    x1 = x1_sgn
    x2 = x2_sgn
    # mark buttons in direction of winning 5
    b = buttonGrid[row][column]

    while b.symbol == last_symbol: 

        b.button.config(image=winner_img) # changes images to highlights
        b = buttonGrid[row+x1][column+x2] # next button in direction
        x1 += x1_sgn
        x2 += x2_sgn


    # continues marking in the opposite direction
    x1 = x1_sgn
    x2 = x2_sgn    
    b = buttonGrid[row-x1][column-x2]

    while b.symbol == last_symbol: 

        b.button.config(image=winner_img)
        x1 += x1_sgn
        x2 += x2_sgn
        b = buttonGrid[row-x1][column-x2]

    print("The winner is:", last_symbol, "\n")


    # pop-up window for optional reset
    if messagebox.askyesno("The game has ended!", f"The winner is: {last_symbol} !\n\nDo you wish to play again?"): 
        ### Prepare for next game:
        # reset all buttons to blanks
        for row in range(1,height+1):
            for column in range(1,width+1):
                buttonGrid[row][column].symbol = None
                buttonGrid[row][column].isBlank = True
                buttonGrid[row][column].button.config(image=blank)

        # reset global variables to initial values
        ready_to_place = True
        last_button = buttonGrid[0][0] # Dummy created in pishquorky.py
        last_symbol = chosen_symbol
        algorithm_possible_moves.clear()
        algorithm_inteligence = 3
        return True

    else: # close game
        window.destroy()
        return False

def checkForWinner(row : int, column : int) -> bool:
    """
    Searches the grid around the button at [row][column] for a uniform (at least) five-long row of the last_symbol type
    and if it finds one, calls the funcion markWinner()
    """
    def checkInDirection(x1_sgn : int, x2_sgn : int) -> bool:
        """
        x_sgn, y_sgn (+1 or 0 or -1) determines the parametric direction of counting
        """
        counter = 1

        x1 = x1_sgn
        x2 = x2_sgn

        while buttonGrid[row+x1][column+x2].symbol == last_symbol: 

            counter += 1
            if counter == 5: # found a winning five
                return markWinner(x1_sgn,x2_sgn,row,column)
            else:
                x1 += x1_sgn
                x2 += x2_sgn

        # continues checking in the opposite direction
        x1 = x1_sgn
        x2 = x2_sgn

        while buttonGrid[row-x1][column-x2].symbol == last_symbol:

            counter += 1
            if counter == 5: 
                return markWinner(x1_sgn,x2_sgn,row,column)
            else:
                x1 += x1_sgn
                x2 += x2_sgn

    ### check in all four axes:
    if checkInDirection(-1,0): # up / down 
        return True
    if checkInDirection(-1,1): # up-right / down-left
        return True
    if checkInDirection(0,1): # right / left
        return True
    if checkInDirection(1,1): # down-right / up-left
        return True

    return False

def updateGrid(row : int, column : int) -> bool:
    """
    Updates the algorithm_possible_moves set.
    Does so based on where the last symbol was placed ([row][column])
    Then calls checkForWinner() function.
    """

    # pressed button is no longer viable option
    algorithm_possible_moves.discard(buttonGrid[row][column])


    for x,y in proximity:

        button = buttonGrid[row+x][column+y]
        if button.symbol == None and button.isDummy == False:
            algorithm_possible_moves.add(button)

    return checkForWinner(row,column)

def symbol(b : Button1) -> None:
    """
    Places the image coresponding to stored symbol in global last_symbol variable into the button b 
    if global ready_to_place variable == True
    Then calls updateGrid() funcion
    """
    global last_symbol, last_button

    if ready_to_place and b.isBlank: # clicked button is blank


        # change image from highlighted to normal for the previous button:
        if last_button.symbol == 'X':
            last_button.button.config(image=cross)
        else:
            last_button.button.config(image=circle)
        last_button = b # set new last_button


        button = b.button
        b.isBlank = False

        if last_symbol == 'X':
            b.symbol = 'X'
            button.config(image=last_cross) # change image to X
            if not updateGrid(b.row, b.column): # dont switch symbol after the end of the game
                last_symbol = 'O' # grid has to be checked before last_symbol is changed
            
        # last symbol == 'O': (symetric code)
        else:
            b.symbol = 'O'
            button.config(image=last_circle) # change image to O
            if not updateGrid(b.row, b.column):
                last_symbol = 'X' # change of last_symbol begins the other player's turn
        

        # finish button visuals before continuing (e.g. force to change button image)
        button.update()


        # gamemode PvA:
        if game_mode == 1 and last_symbol != chosen_symbol:
            algorithmChooseNextTurn(algorithm_inteligence)

        # simulation AvA
        elif game_mode == 2:
            algorithmChooseNextTurn(algorithm_inteligence)

#endregion


#region "algorithm's turn"
def algorithmUpdateGrid(row : int, column : int, current_possible_moves: set) -> set:
    """
    Returns a new possible moves set.
    Does so based on where the last symbol was placed ([row][column])
    """

    new_set = set(current_possible_moves)
    new_set.remove(buttonGrid[row][column])


    for x,y in proximity:
        button = buttonGrid[row+x][column+y]
        if button.symbol == None and button.isDummy == False:
            new_set.add(button)

    return new_set # new set of possible moves
            
def algorithmChooseNextTurn(depth_of_search : int) -> None:
    """
	Makes the best next move based on recursive search to the depth of depth_of_search number of turns (must be positive int)
    (1 := no deep search, 2 := algorithm's turn ~ opponent's, 3 := algorithm's turn ~ opponent's ~ algorithm's, ...)
    and the evaluateState() function.
    Then calles the symbol() function to cement the move.
	"""
    def deepSearch(depth : int, possible_button_choices: set, this_button : Button1 = None, previous_button : Button1 = None, minimax_sgn : int = 1):
        """
	    Finds the best next move based on recursive search to the depth "depth" of number of turns (must be positive int)
        (1 := no deep search, 2 := algorithm's turn ~ opponent's, 3 := algorithm's turn ~ opponent's ~ algorithm's, ...)
        and the evaluateState() function.
        minimax_sgn := 1 or -1 ... determines how evaluateState() will operate
	    """
        global last_symbol, algorithm_inteligence

        if depth == 0: # end of recursion
            return evaluateState(this_button,previous_button, minimax_sgn) , 1


        temp_best_move_score = -6 # initial is used as less than the lowest possible return of evalateState()
        counter_temp_best_score = 1

        ### check if five-long row has been completed (game has ended => no more recursion)
        if depth != depth_of_search: # because on depth == depth_of_search : no hypothetical button has been placed yet.
            five_long_row_checker_score = evaluateState(this_button,previous_button, minimax_sgn)
            if five_long_row_checker_score == 5:
                return  5 , 1000 # has very high weight, because it's acute
            elif five_long_row_checker_score == -5:
                return -5 , 1000


        for button in possible_button_choices:

            # mark button: (has to be backtracked later)
            button.symbol = last_symbol
            if last_symbol == 'X':
                last_symbol = 'O'
            else:
                last_symbol = 'X'


            # recursion:
            temp_minmax, weight_temp_minimax = deepSearch(depth-1,
                                                          algorithmUpdateGrid(button.row,button.column,possible_button_choices),
                                                          button, this_button, minimax_sgn*(-1)
                                                         )
            if depth != depth_of_search:
                # *minimax_sgn := when searching for minimum, 
                # this flips the values' signs -> transforms into searching for maximum
                if temp_minmax*minimax_sgn < temp_best_move_score: 
                    pass
                elif temp_minmax*minimax_sgn == temp_best_move_score: # found the same minimax value again
                    counter_temp_best_score += 1 
                
                else: 
                    temp_best_move_score = temp_minmax*minimax_sgn # found new best minimax value
                    counter_temp_best_score = 1


            else: # most "shallow" level of recusion
                # *minimax_sgn := when searching for minimum, 
                # this flips the values' signs -> transforms into searching for maximum
                if temp_minmax*minimax_sgn < temp_best_move_score: 
                    pass

                # found the same minimax value again:
                # changes best next move if weight is higher (or lower, depends on minimax_sgn)
                elif temp_minmax*minimax_sgn == temp_best_move_score: 
                    if temp_minmax < 0: # not benefitial
                        if weight_temp_minimax < counter_temp_best_score:
                            best_move[0] = button
                            counter_temp_best_score = weight_temp_minimax
                    else: # benefitial
                        if weight_temp_minimax > counter_temp_best_score:
                            best_move[0] = button
                            counter_temp_best_score = weight_temp_minimax

                elif temp_minmax*minimax_sgn > temp_best_move_score: 
                    # found new best minimax value
                    temp_best_move_score = temp_minmax*minimax_sgn
                    best_move[0] = button
                    counter_temp_best_score = weight_temp_minimax
                # debugging print: 
                #print(f"[{button.row}][{button.column}]: {temp_minmax} ({weight_temp_minimax}) \
                #                                       ~> {temp_best_move_score*minimax_sgn}")


            # backtracking
            if last_symbol == 'X':
                last_symbol = 'O'
            else:
                last_symbol = 'X'
            button.symbol = None

        # debugging print:
        #if depth == depth_of_search:
        #    print(f"=> {temp_best_move_score*minimax_sgn}")

        return (temp_best_move_score*minimax_sgn,counter_temp_best_score) # flip value back to original sign


    best_move = [None] # chosen best button

    deepSearch(depth_of_search, set(algorithm_possible_moves), last_button)

    ### make the move
    symbol(best_move[0])

    # debugging print
    #print("%===============================%")
    
def evaluateState(this_button : Button1, opponent_last_button : Button1, minimax_sign : int = 1) -> int:
    """
    Finds the biggest monotone row of X and O in the current state of the grid
    and assigns this grid-state a score, based on how "lucrative" it is to the algorithm
    Score: 1-5 if lucrative for algorithm's turn
           (-5) - (-1) if opponent has advantage
    -> the smaller number the bigger opponent's advantage
    """
    this_symbol = this_button.symbol
    if this_symbol == 'X':
        opponent_symbol = 'O'
    else:
        opponent_symbol = 'X'

    this_row = this_button.row
    this_column = this_button.column
    opponent_row = opponent_last_button.row
    opponent_column = opponent_last_button.column

    def countInDirection(x1_sgn : int, x2_sgn : int, row : int, column : int, symbol = 'X') -> int:
        """
        x_sgn, y_sgn (+1 or -1) determines the angle
        blocked rows shorter than 4 are counted as zero
        """
        counter = 1
        is_blocked = 0
        
        x1 = x1_sgn
        x2 = x2_sgn
        while buttonGrid[row+x1][column+x2].symbol == symbol: 
            counter += 1
            x1 += x1_sgn
            x2 += x2_sgn
            if counter == 5:
                break
        if buttonGrid[row+x1][column+x2].symbol != None: 
        # monotone row is blocked by opponents's symbol on one side
            is_blocked += 1
        
        # continues checking in the opposite direction if not blocked
        x1 = x1_sgn
        x2 = x2_sgn
        while buttonGrid[row-x1][column-x2].symbol == symbol:
            counter += 1
            x1 += x1_sgn
            x2 += x2_sgn
            if counter == 5:
                break
        if buttonGrid[row-x1][column-x2].symbol != None: 
        # monotone row is blocked by opponents's symbol on the other side
            is_blocked += 1
        
        if is_blocked == 1 and counter == 4:
            pass # dont change blocked 4 if blocked from only one side
        elif is_blocked and counter != 5:
            counter = 0

        return counter # how many "unblocked" in a row
	
	# "this" symbol
    this_max = max(
	countInDirection(-1, 0, this_row, this_column, this_symbol), # up / down
	countInDirection(-1, 1, this_row, this_column, this_symbol), # up-right / down-left
	countInDirection(0, 1, this_row, this_column, this_symbol),  # right / left
	countInDirection(1, 1, this_row, this_column, this_symbol)   # down-right / up-left
	)
	# "other" symbol
    opponent_max = max(
	countInDirection(-1, 0, opponent_row, opponent_column, opponent_symbol), # up / down
	countInDirection(-1, 1, opponent_row, opponent_column, opponent_symbol), # up-right / down-left
	countInDirection(0, 1, opponent_row, opponent_column, opponent_symbol),  # right / left
	countInDirection(1, 1, opponent_row, opponent_column, opponent_symbol)   # down-right / up-left
	)

    if minimax_sign == 1: # here it's the other way around 
        if opponent_max < this_max:
            return this_max * (-1)
        else:
            return opponent_max
    else:
        if opponent_max < this_max:
            return this_max
        else:
            return opponent_max * (-1)
   #endregion