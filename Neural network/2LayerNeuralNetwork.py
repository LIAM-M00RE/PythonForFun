#2 layer neural network in numpy

import numpy as np

#x = input of our 3 input XOR gate
#setup the inputs of the neural network
X = np.array(([0,0,0],[0,0,1],[0,1,0],\
              [0,1,1],[1,0,0],[1,0,1],[1,1,0],[1,1,1]), dtype = float)
# y = output of neural network
y=np.array(([0],[1],[1],[0],[1],\
            [0],[0],[1]), dtype =float)

#what value we want to predict
xPredicted = np.array([0,0,1], dtype=float)
X = X/np.amax(X, axis=0)#maximum of X input array
xPredicted = xPredicted/np.amax(xPredicted, axis=0)#maximum of xPredicted

#set up loss file for graphing
lossFile = open("SumSquaredLossList.csv","w")

class Neural_Network(object):
    def __init__(self):
        #parameters
        self.inputLayerSize = 3 #x1,x2,x3
        self.outputLayerSize = 1 #y1
        self.hiddenLayerSize = 4 #size of hidden layer

        #build weights of each layer
        #set to random values
        #3*4 matrix for input to be hidden

        self.w1 =\
                np.random.randn(self.inputLayerSize, self.hiddenLayerSize)
        #4*1 matrix for hidden layer to output
        self.w2 =\
                np.random.randn(self.hiddenLayerSize, self.outputLayerSize)
    def feedForward(self, x):
        #feed forward propagation through our network
        #dot product of X(input) and first set of 3*4 weights
        self.z = np.dot(x, self.w1)

        #the activationSigmoid activation function - neural magic
        self.z2 = self.activationSigmoid(self.z)

        #dot production of hidden layer(z2) and second set of 4*1 weights
        self.z3 = np.dot(self.z2, self.w2)

        #final activation function - more neural magic
        o = self.activationSigmoid(self.z3)
        return o
    
    def backwardPropagate(self, X, y, o):
        #backwards propagate through the network
        #calculate the error in output
        self.o_error = y-o

        #apply derivative of activation sigmoid to error
        self.o_delta = self.o_error*self.activationSigmoidPrime(o)

        #z2error:How much our hidden layer weights contributed to outputs
        #error
        self.z2_error = self.o_delta.dot(self.w2.T)

        #applying derivative of activation sigmoid to z2 error
        self.z2_delta = self.z2_error*self.activationSigmoidPrime(self.z2)

        #adjusting first set(input layer --> hidden layer) weights
        self.w1 += X.T.dot(self.z2_delta)
        #adjusting second set(hidden layer --> output layer) weights
        self.w2 += self.z2.T.dot(self.o_delta)

    def trainNetwork(self, X, y):
        #feed forward the loop
        o = self.feedForward(X)
        #and then backpropagate the values(feedback)
        self.backwardPropagate(X, y,o)

    def activationSigmoid(self, s):
            #activation function
            #simple activation sigmoid curve
            return 1/(1+np.exp(-s))
    def activationSigmoidPrime(self, s):
            #first derivative of activationSigmoid
            #calculus time
            return s *(1-s)
            
    def saveSumSquaredLossList(self,i,error):
        lossFile.write(str(i) +"," +str(error.tolist())+'\n')

    def saveWeights(self):
            #save this to reproduce our cool network
            np.savetxt("WeightsLayer1.txt",self.w1, fmt="%s")
            np.savetxt("WeightsLayer2.txt",self.w2, fmt="%s")

    def predictedOutput(self):
        print("Predicted XOR output data based on training weights")
        print("Expected(x1-x3): \n " +str(xPredicted))
        print("output (y1): \n" +str(self.feedForward(xPredicted)))

myNeuralNetwork = Neural_Network()
trainingEpochs = 1000
#training epochs = 100000

for i in range(trainingEpochs): #train my neural network 1000 times
            print("Epoch # "+str(i) + "\n")
            print("Network input: \n" +str(X))
            print("Expected output of XOR Gate neural network : \n" +str(y))
            print("Actual output from XOR Gate neural network: \n" + \
            str(myNeuralNetwork.feedForward(X)))
            #mean sum squared loss
            loss = np.mean(np.square(y -myNeuralNetwork.feedForward(X)))
            myNeuralNetwork.saveSumSquaredLossList(i, loss)
            print("Sum squared loss: \n" + str(loss))
            print("\n")
            myNeuralNetwork.trainNetwork(X, y)

myNeuralNetwork.saveWeights()
myNeuralNetwork.redictedOutput()