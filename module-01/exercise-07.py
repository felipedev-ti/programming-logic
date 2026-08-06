# Exercise 07 - Pencil and Pen Purchase

pacotes_lapis = int(input("Digite a quantidade de pacotes de lápis: "))
pacotes_canetas = int(input("Digite a quantidade de pacotes de canetas: "))

valor_lapis = pacotes_lapis * 8.00
valor_canetas = pacotes_canetas * 6.50
valor_total = valor_lapis + valor_canetas

print("O valor total a pagar é: R$ {:.2f}".format(valor_total))