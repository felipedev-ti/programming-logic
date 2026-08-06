# Exercise 05 - Word List with Replacement

words = []

word = input("Enter a word (or 'sair' to stop): ")

while word != "sair":
    words.append(word)
    word = input("Enter a word (or 'sair' to stop): ")

word_to_replace = input("\nEnter a word to replace with 'ELIMINADA': ")

found_count = 0
index = 0

while index < len(words):
    if words[index] == word_to_replace:
        words[index] = "ELIMINADA"
        found_count = found_count + 1
    else:
        found_count = found_count
    index = index + 1

if found_count > 0:
    print(f"\nWord replaced {found_count} time(s)")
    print(f"Updated list: {words}")
else:
    print(f"\nThe word '{word_to_replace}' was not found in the list")