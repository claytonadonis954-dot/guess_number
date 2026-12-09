# import random

# def guess(x):
#     random_number = random.randint(1, x)
#     guess = 0
#     while guess != random_number:
#         try:
#             guess = int(input(f'Guess a number between 1 and {x}: '))
#         except ValueError:
#             print('Invalid input. Please enter a whole number.')
#             continue  # Skips the rest of the loop and asks again

#         if guess < random_number:
#             print('Sorry, guess again. Too low.')
#         elif guess > random_number:
#             print('Sorry, guess again. Too high.')

#     # Un-indented so this only prints after the loop ends
#     print(f'Yay, congrats. You have guessed the number {random_number} correctly!!')

#     guess(10)

# import random


# def computer_guess(x):
#     low = 1
#     high = x
#     feedback = ''

#     while feedback != 'c':
#         if low != high:
#             guess = random.randint(low, high)
#         else:
#             guess = low  # or high, since they are equal

#         feedback = input(f'Is {guess} too high (H), too low (L), or correct (C)? ').lower()

#         if feedback == 'h':
#             high = guess - 1
#         elif feedback == 'l':
#             low = guess + 1

#     print(f'Yay! The computer guessed your number, {guess}, correctly!')


# computer_guess(10)