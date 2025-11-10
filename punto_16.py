numero_a = input("ingrese un numero entero positivo:")
impares = []

for numero in range(1, int(numero_a)+1):
    if numero % 2 == 1:
        impares.append(numero)

print(f"Los números impares hasta {numero_a} son: {impares}")