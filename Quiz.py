import random 
class FruitQuiz:
    def __init__(self):
        self.fruits ={"apple":"red", "orange":"orange", "watermelon":"green", "banana":"yellow"}

    def quiz(self):
        while (True):
            fruit, colour= random.choice(list(self.fruits.items()))
            print("What is the colour of ",fruit)
            answ= input()
            if answ.lower()==colour:
                print("Your answer is right")
            else:
                print ("Your answer is wrong")

            option = int(input("Enter 0 if u want to continue or else enter 1 to stop"))
            if option ==1:
                break

print("welcome to the fruit quiz")
fr= FruitQuiz()
fr.quiz()