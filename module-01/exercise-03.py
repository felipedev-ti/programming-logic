# Exercise 03 - Meal Cost per Kilogram

peso_prato = float(input("Digite o peso do prato cheio (em Kg): "))

peso_refeicao = peso_prato - 0.1
valor = peso_refeicao * 30

print("O valor a pagar é: R$ {:.2f}".format(valor))