# Exercise 05 - Clip Box Sales

caixas_plastico = int(input("Digite a quantidade de caixas de clips de plástico vendidas: "))
caixas_metal = int(input("Digite a quantidade de caixas de clips de metal vendidas: "))

valor_plastico = caixas_plastico * 5
valor_metal = caixas_metal * 10
valor_total = valor_plastico + valor_metal

print("Valor arrecadado com clips de plástico: R$", valor_plastico)
print("Valor arrecadado com clips de metal: R$", valor_metal)
print("Valor total arrecadado: R$", valor_total)