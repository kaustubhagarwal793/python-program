import random
low=1
high=100
guessess=0
ans=random.randint(low,high)
is_running=True
while is_running:
    guess=input(f"Guess a number between {low} and {high}: ")
    if guess.isdigit():
        guess=int(guess)
        if guess<low or guess>high:
            print("Invalid input")
        else:
            if guess>ans:
                print("guess is higher than ans")
                guessess+=1
            elif guess<ans:
                print("guess is lower than ans")
                guessess+=1
            else:
                print("Correct answer!")
                guessess+=1
                is_running=False
    else:
        print("Invalid input")
print(f"answer is {ans}, it took {guessess} guesses")