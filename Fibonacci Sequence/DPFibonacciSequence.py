FibArray = [0,1]

def fibonacci(n):
    #check if n is less than o
    if n <0:
        print("Incorrect Input")
    #check if n is less than len(FibArray)
    elif n <len(FibArray):
        return FibArray[n]
    else:
        FibArray.append(fibonacci(n-1)+ fibonacci(n-2))
        return FibArray[n]
    
print(fibonacci(9))