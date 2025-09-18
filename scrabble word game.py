import random
with open("random words.txt") as rf:
    words = rf.read().split()  #makes the words in the file a list without \n
print("welcome to the scrabble word game")
random_word = random.choice(words)
list_word_letters = list(random_word)  #creates a list of letters
random.shuffle(list_word_letters)  #randomizing the letter list
print(f"the letters are {list_word_letters}")

while True:  #the game starts
    user_choice = input("enter the word u think: ")
    if user_choice == random_word:  #chacking if the word was correct
        print(f"you win! the word is {random_word}")
        break
    else:
        print("try again this isn't the word")
    continue
