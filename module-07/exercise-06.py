# Exercise 06 - Splitting Positive and Negative Numbers

numeros = [-5, 10, -8, -3, 5, 10, 11, 8, -9, 10]

positivos = []
negativos = []

index = 0

while index < len(numeros):
    if numeros[index] >= 0:
        positivos.append(numeros[index])
    else:
        negativos.append(numeros[index])
    index = index + 1

print(f"Positive numbers: {positivos}")
print(f"Negative numbers: {negativos}")