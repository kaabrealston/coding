# to be able to make a rock paper scissors game you need to have
# logic where rock beats scissors, scissors beats paper and paper beats rock.
# the user inputs their choice and the computer randomly selects rock, paper or scissors,
# then the two choices are compared to determine the winner.






def rpsGame():
    print("Welcome to Rock, Paper, Scissors!")
    print("Please choose: rock, paper, or scissors")
    selection = input("Your choice: ").lower()
    print('enter p to start the game')
    print('eneter r to see the rules')
    if selection == 'p':
        print("Let's play!")
        
        print("Rules: Rock beats Scissors, Scissors beats Paper, Paper beats Rock.")
    else:
        print("Invalid input. Please enter 'p' to play or 'r' to see the rules.")
        choiceUser = input("please make a  selection rock,  paper, scissors: ")
        choiceCPU = random.choice(['rock', 'paper', 'scissors'])
        print(f"Computer chose: {choiceCPU}")
        if choiceUser == choiceCPU:
            print("It's a tie!")
        elif (choiceUser == 'rock' and choiceCPU == 'scissors') or (choiceUser == 'scissors' and choiceCPU == 'paper') or (choiceUser == 'paper' and choiceCPU == 'rock'):
            print("You win!")
        elif:
            print("Computer wins!")   
        else selection == 'r':
rpsGame()
       





































