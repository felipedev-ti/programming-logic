# Exercise 01 - Arithmetic Average

nome = input("Digite o nome do aluno: ")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

print(nome, "obteve a média {:.2f}".format(media))