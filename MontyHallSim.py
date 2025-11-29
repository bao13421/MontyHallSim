#Ben Oswalt

import numpy as np
import random


#Function for the Monty Hall problem
#Choice from 0 to 2, switch 'yes' or 'no'
def monty(choice,switch):
    
    #Initializing list of doors and choosing one to be the winner (=1)
    doors = [0,0,0]
    doors[random.choice(range(0,3))] = 1

    #Examines each door to find a list of indices for where the emnpty doors are(=0)
    emptys = []
    for i in range(0,3):
        if doors[i] == 0 and choice != i:
            #Adds to the list of emptys but doesn't include the player's guess
            emptys.append(i)

    #Pull back the curtain, show the doors and where at least one empty is
    print(doors)
    print('emptys at ', emptys)

    #Randomly choose one of the emptys to reveal
    rev = emptys[random.choice(range(0,len(emptys)))]

    #"Reveal" which door is empty
    print('Door at index ', rev, ' is empty')


    #Check if player is switching then scroll to the next door option
    if switch == 'yes':
        choice = (choice + 1) % 3
    #If previous line had the choice now land on what was revealed, scroll to next door again
    if choice == rev:
        choice = (choice + 1) % 3

    #Check if guess is correct
    if doors[choice] == 1:
        print('You win')
        return 1
    else:
        print('You lose')
        return 0


#Function for iterating the Monty Hall Problem many times for statistics
#Takes number of iterations, player's door choice, and whether to switch or not
def data(runs,choice, switch):
    #Win and loss trackers
    wins = 0
    losses = 0

    for i in range(runs):
        if monty(choice, switch) == 1:
            wins+= 1
        else:
            losses += 1
        print (wins,losses)

#Calling data here
data(500,0, 'no')

#Should win 2/3 of time if you switch, win 1/3 time if no switch