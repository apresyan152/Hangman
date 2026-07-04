# import random 

# from h import word_list
# from h import stages
# from h import logo


# chosen_word = random.choice(word_list)
# word_length = len(chosen_word)
# end_of_game = False
# lives = 6
# d = []


# print(logo)

# for _ in range(word_length):
#   d += "_"
# while lives > 0:
#   print(chosen_word)
#   x = input("Tar: ")
#   if x not in chosen_word:
#     lives -= 1
#     print(stages[lives], d)
#   else:
#     index = chosen_word.index(x)
#     d[index] = x
#     print("Chisht e\n", d)
# print("Dzer kyanqery sparvel en!")


# while not end_of_game:
#   guess = input()
#   if guess in d:
#     print(guess)


#   for i in range(word_length):
#     letter = chosen_word[i]
#     if letter == guess:
#       d[i] = letter


#   if guess not in chosen_word:
#     print(guess)
#     lives -= 1
#     if lives == 0:
#       end_of_game = True 
#       print("You lose.")

#   print("".join(d))


#   if "_" not in d:
#     end_of_game = True
#     print("You win")
#   print(stages[lives])
#   break