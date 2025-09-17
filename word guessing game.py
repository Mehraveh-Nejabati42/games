import random as rd
with open("random words.txt") as rf:
    words = rf.read().split()
print("hello and welcome to the word guessing game")
random_word = rd.choice(words)  #selecting the word
print("ur word has been selected")
word_letters = set(random_word)
print(f"the word has {len(word_letters)} letters")  #showing the words length


wrong_letters = []
correct_letters = set()
entered_letters = []
while True:  #the game starts
    letter = str(input("enter a letter: "))
    if len(letter) != 1 or not letter.isalpha():  #checking if the user entered a letter
        print("Please enter only a single letter!")
        continue
    if letter in entered_letters:  #checking if the user has already entered this letter
        print("You have already entered the letter!")
        continue
    entered_letters.append(letter)

    if letter in random_word:
        s = 1
        for char in random_word:  #showing the letter position in the word
            if char == letter:
                print(f"{letter} is the {s}th letter")
                correct_letters.add(letter)
            s +=1
        print("the letters u have entered until now letters are: ", entered_letters)

    else:
        print(f"{letter} is not in the word")
        wrong_letters.append(letter)
        print("the wrong letters are: ", wrong_letters)
        print("the letters u have entered until now letters are: ", entered_letters)

    if correct_letters == word_letters:  #checking if the user has guessed the word
        print(f"you win, {random_word} is the correct word")
        print(f"it took you {len(entered_letters)} guesses")
        break