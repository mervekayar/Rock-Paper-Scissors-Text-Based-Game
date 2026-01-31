import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

elements = [rock, paper, scissors]

my_choice = int(input("Type 0 for Rock, 1 for Paper or 2 for Scissors: "))

if my_choice < 0 or my_choice > 2:
    print("Invalid choice.")
    exit()

print("Your choice:")
print(elements[my_choice])

computer_choice = random.randint(0, 2)
print("Computer choice:")
print(elements[computer_choice])

if my_choice == computer_choice:
    print("It's a draw.")
elif (
    (my_choice == 0 and computer_choice == 2) or
    (my_choice == 1 and computer_choice == 0) or
    (my_choice == 2 and computer_choice == 1)
):
    print("🎉 You win!")
else:
    print("💀 Computer wins.")
