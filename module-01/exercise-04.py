# Exercise 04 - Electricity Bill Calculation

salario_minimo = float(input("Digite o valor do salário mínimo: "))
quilowatts = float(input("Digite a quantidade de quilowatts consumidos: "))

valor_quilowatt = salario_minimo / 100
valor_total = valor_quilowatt * quilowatts

print("O valor a pagar é: R$ {:.2f}".format(valor_total))