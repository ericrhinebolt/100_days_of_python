import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

password = []

pass_string = ""

# for char in range(0, nr_letters):
#     pass_string += random.choice(letters)
#
# for char in range(0, nr_symbols):
#     pass_string += random.choice(symbols)
#
# for char in range(0, nr_numbers):
#     pass_string += random.choice(numbers)

for number in range(1, nr_letters +1):
    position = random.randint(0, len(letters) -1)
    password.append(letters[position])

for number in range(1, nr_symbols + 1):
    position = random.randint(0, len(symbols) -1)
    password.append(symbols[position])

for number in range(1, nr_numbers + 1):
    position = random.randint(0, len(numbers) -1)
    password.append(numbers[position])

print(password)

for char in password:
    # pass_string = f"{pass_string}{char}"
    pass_string += char

print(pass_string)

random.shuffle(password)

pass_string_shuffle = ""
for char in password:
    pass_string_shuffle += char

print(pass_string_shuffle)
# counter = 0
# randomizer = []
# for num in range(1, len(password)+1):
#     if num == 1:
#         randomizer.append(0)
#     else:
#         counter += 1
#         randomizer.append(counter)
#
# rand_pass = ""
# for char in password:
#     position = random.randint(0, len(randomizer)-1)
#     rand_pass = f"{rand_pass}{password[randomizer[position]]}"
#     if len(randomizer)!=1:
#         randomizer.remove(randomizer[position])

# print(f"Your password is: {rand_pass}")

