print('################# Word Guessing Game #################')

import random
class WordGuess:
    def __init__ (self):
        cities = ['ahmedabad', 'banglore', 'chennai', 'delhi', 'mumbai', 'jaipur', 'surat', 'kolkata']

        self.city = random.choice(cities)
        print("*** Guess the City Name ***")

        self.blank = []
        for _ in self.city:               # _ is used as a loop variable, when we dont require value of each iteration (to repeat the loop for every character in city name but the actual character is not needed)
            self.blank.append("_")

        self.chances = len(self.city) * 2
        print("Total Chances:", self.chances)

    def display_blanks (self):

        print(" ".join(self.blank))

    def letter_guess (self):
        guess = input("Enter your guess letter: ")

        for i in range(len(self.city)):
            if guess == self.city[i]:
                self.blank[i] = guess

    def play_game (self):
        while self.chances > 0:   # use while because the number of iterations are unknown

            self.display_blanks()

            self.letter_guess()

            self.chances -= 1
            
            if self.chances == 0:
                print("Game Over")
                print("The city name is: ", self.city)
                break
            elif "_" not in self.blank:
                print("Congrats! Your guess is correct")
                print(f'The city name is: {self.city}')
                break

Game = WordGuess()
Game.play_game()
