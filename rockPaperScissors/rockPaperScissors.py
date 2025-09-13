import random

#print multiline instruction
print('Winning rules of the game Rock Paper Scissors are:\n'
      +"rock vs Paper -> Paper wins \n"
      +"Rock vs Scissors -> Rock Wins \n"
      +"Paper vs Scissors -> Scissor wins \n")

while True:
    print("Enter your choice \n 1 - Rock \n 2 - Paper \n 3 - Scissors \n")

    #take the input from user
    choice = int(input("Enter your choice "))

    #looping untill user enters valid input
    while choice > 3 or choice < 1:
        choice = int(input("Enter a valid choice please :"))

    #intialise value of choice_name variable corresponding to the choice value
    if choice == 1:
        choice_name = 'Rock'
    elif choice == 2:
        choice_name = 'Paper'
    else:
        choice_name = 'Scissors'
    
    #print user choice
    print('User choice is:', choice_name)
    print("Now its Computers turn....")

    #computer chooses randomly
    comp_choice = random.randint(1,3)

    #intialise value of comp_choice_name variable corresponding to the choice value
    if comp_choice == 1:
        comp_choice_name = 'Rock'
    elif comp_choice == 2:
        comp_choice_name = 'Paper'
    else:
        comp_choice_name = 'Scissors'
    
    print("Computer choice is:", comp_choice_name)
    print(choice_name, 'vs', comp_choice_name)

    #Determine the winner
    if choice == comp_choice:
        result = "Draw"
    elif(choice ==1 and comp_choice ==2) or (comp_choice == 1 and choice ==2):
        result = 'Paper'
    elif(choice ==1 and comp_choice ==3) or (comp_choice ==1 and choice ==3):
        result = 'Rock'
    elif(choice ==2 and comp_choice ==3) or(comp_choice ==2 and choice ==3):
        result = 'Scissors'

    #Print the result
    if result =="Draw":
        print("Draw")
    elif result == choice_name:
        print("User wins")
    else:
        print("computer wins")
    
    #want to play again
    print("DO you want to play again ? (Y/N)")
    ans = input().lower()
    if ans == 'n':
        break

print("Thanks for playing")