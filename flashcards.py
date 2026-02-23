class Flashcards:
    def __init__(self, word, meaning):
        self.word= word
        self.meaning= meaning
    def __str__(self):
        return self.word+ "("+self.meaning+")"
    
flash = []

while (True):
    word= input("Enter a word: ")
    meaning= input("Enter the meaning: ")

    flash.append(Flashcards(word,meaning))
    option = int(input("Enter a 0 if u want to add more cards otherwise 1: "))

    if option==1:
        break

print("Your flashcards")
for i in flash:
    print ("-", i)