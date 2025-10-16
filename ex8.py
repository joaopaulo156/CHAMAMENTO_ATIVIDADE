numeros = []
contador = 0
while contador < 10:
    n = int(input("Digite um número: "))
    numeros.append(n)
    contador += 1

print("Ordem crescente:", sorted(numeros))
print("Ordem decrescente:", sorted(numeros, reverse=True))
