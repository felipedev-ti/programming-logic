# Additional Exercise 04 - Animal Identification

first_word = input("Enter the first word: ")
second_word = input("Enter the second word: ")
third_word = input("Enter the third word: ")

if first_word == "vertebrado":
    if second_word == "ave":
        if third_word == "carnivoro":
            print("Águia")
        else:
            print("Pomba")

    elif second_word == "mamifero":
        if third_word == "onivoro":
            print("Homem")
        else:
            print("Vaca")

elif first_word == "invertebrado":
    if second_word == "inseto":
        if third_word == "hematofago":
            print("Pulga")
        else:
            print("Lagarta")

    elif second_word == "anelideo":
        if third_word == "hematofago":
            print("Sanguessuga")
        else:
            print("Minhoca")