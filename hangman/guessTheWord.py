import random
from collections import Counter

someWords = '''apple banana mango strawberry 
orange grape pineapple apricot lemon coconut watermelon 
cherry papaya berry peach lychee muskmelon'''

someWords = someWords.split(' ')
#randomly choose a secret word from our list
word = random.choice(someWords)

if __name__ == '__main__':
    print("Guess the word ! Hint: the word is a name of a fruit")

        #for printing the empty spaces for letters of the word
    letterGuessed =""
    chances = len(word) +2
    correct = 0
    flag = 0
    try:
        while (chances !=0) and flag ==0:

            print()
            chances -= 1

            try:
                guess = str(input('Enter a letter to guess: '))
            except:
                print('Enter only a single letter')
                continue
            
            #validation of the guess
            if not guess.isalpha():
                print('Enter only a Letter')
                continue
            elif len(guess) >1:
                print("Enter only a single letter")
                continue
            elif guess in letterGuessed:
                print("You have already guessed that letter")
                continue

            #if letter is guessed correctly
            if guess in word:
                #k stores number of times guessed letter occurs in word
                k = word.count(guess)
                for _ in range(k):
                    letterGuessed += guess

            # print the word
            for char in word:
                if char in letterGuessed and (Counter(letterGuessed) != Counter(word)):
                    print(char, end=' ')
                    correct += 1
                # If user has guessed all the letters
                # Once the correct word is guessed fully,
                elif (Counter(letterGuessed) == Counter(word)):
                    # the game ends, even if chances remain
                    print("The word is: ", end=' ')
                    print(word)
                    flag = 1
                    print('Congratulations, You won!')
                    break  # To break out of the for loop
                else:
                    print('_', end=' ')

        #if user has used all their chances
        if chances <= 0 and (Counter(letterGuessed) != Counter(word)):
            print()
            print("you lost! try again...")
            print("The word was {}".format(word))

    except KeyboardInterrupt:
        print()
        print('bye ! try again')
        exit()  