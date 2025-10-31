#Write a program to check how many times a character is repeated in a word?

random_word = str(input("Please enter a random word: "))
chosen_character = str(input("Please enter a character in the word you would like to be checked: "))
count = 0
for i in random_word:
    print(i)
    if chosen_character == i:
        count += 1
print(count)