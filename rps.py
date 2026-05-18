#This is a rock paper scissors game with computer

import random

def get_choices():
    player_choice = input('Enter a choice (rock, paper or scissors: ')
    options = ['rock', 'paper', 'scissors']
    computer_choice = random.choice(options)
    choices = {
        'player': player_choice,
        'computer': computer_choice
    }
    return choices

def check_win(player, computer):
    print(f'You chose {player} and computer chose {computer}')
    if player == computer:
        return("It's a tie, try again!")
    elif player == 'rock':
        if computer == 'scissors':
            return('Rock beats scissors! You win!')
        else:
            return('Paper covers rock! Try again!')
    elif player == 'paper':
        if computer == 'rock':
            return('Paper covers rock, you win!!')
        else:
            return('Scissors cut paper, you lost!')
    elif player == 'scissors':
        if computer == 'paper':
            return('Scissors cut paper, well done you win!')
        else:
            return('Rock smashes scissors, you lost!')
choices = get_choices()
p_choice = choices['player']
c_choice = choices['computer']
result = check_win(p_choice, c_choice)
print(result)