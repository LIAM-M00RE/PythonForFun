#python code to play 21 number game

#returns the nearest multiple of 4
def nearestMultiple(num):
    if num >= 4:
        near = num +(4-(num % 4))
    else:
        near = 4
    return near

def lose1():
    print("\n\nYOU LOSE !")
    print("Better luck next time !")
    exit(0)

#checks wether the numbers are consecutive
def check(xyz):
    i = 1
    while i < len(xyz):
        if(xyz[i]-xyz[i-1]) != 1:
            return False
        i = i + 1
    return True

#starts the game
def start1():
    xyz = []
    last = 0
    while True:
        print("Enter 'f' to take the first chance")
        print("Enter 's' to take the second chance")
        chance = input('>')
    
        #player takes the first chance
        if chance == "f":
            while True:
                if last == 20:
                    lose1()
                else:
                    print("\nYour turn")
                    print("\nHow many numbers do u wish to enter?")
                    inp = int(input('>'))

                    if inp > 0 and inp <=3:
                        comp = 4 -inp
                    else:
                        print("Wrong input you are disqualified from the game")
                        lose1()

                    i, j = 1, 1

                    print("Now enter the values")
                    while i <= inp:
                        a = input('>')
                        a = int(a)
                        xyz.append(a)
                        i = i +1

                    #store the last element of xyz
                    last = xyz[-1]

                    #checks whether the input numbers are consecutive
                    if check(xyz) == True:
                        if last ==21:
                            lose1()

                        else:
                            #computers turn
                            while j<= comp:
                                xyz.append(last +j)
                                j += 1
                        print("Order of inputs after computers turn is ")
                        print(xyz)
                        last = xyz[-1]
                    else:
                        print("you did not input consecutive intergers")
                        lose1()
                
                
        #player takes the second chance
        elif chance == "s":
            comp = 1
            last = 0
            while last <20:
                #computers turn
                j = 1
                while j <= comp:
                    xyz.append(last +j)
                    j = j+1
                    print("Order of inputs after computers turn is :")
                    print(xyz)
                    if xyz[-1] ==20:
                        lose1()
                    
                    else:
                        print("\nYour turn")
                        print("\n How many numbers do u wish to enter ?" )
                        inp = input('>')
                        inp = int(inp)
                        i = 1
                        print("Enter your values")
                        while i <= inp:
                            xyz.append(int(input('>')))
                            i = i + 1
                        last = xyz[-1]
                        if check(xyz) == True:
                            #print (xyz)
                            near = nearestMultiple(last)
                            comp = near -last
                            if comp == 4:
                                comp = 3
                            else:
                                comp = comp
                        else:
                            #if inputs are not consecutive
                            #Automatically disqualified
                            print("\n you did not input consecutive intergers")
                            #print("You are disquaified")
                            lose1()
        print ("\n\nCONGRATULATIONS !!!")
        print ("YOU WON !")
        exit(0) 

    else :
        print("Wrong Choice") 

game = True
while game == True:
     print ("Player 2 is Computer.")
     print("21, Bagram, or Twenty plus one is a game which progresses by counting up 1 to 21,\n with the player who calls '21' is eliminated.")
     print("Do you want to play the 21 number game? (Yes / No)")
     ans = input('> ')
     if ans =='Yes':
        start1()
     else:
        print ("Do you want quit the game?(Yes / no)")
        nex = input('> ')
        if nex == "Yes":
            print ("You are quitting the game...")
            exit(0)
        elif nex == "no":
            print ("Continuing...")
        else:
            print ("Wrong choice") 

        