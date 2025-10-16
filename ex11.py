numeros = []
for i in range(10):
    n = int(input(f"Digite o número {i+1}: "))
    numeros.append(n)
maiores_que_10 = [n for n in numeros if n > 10]

print("Todos os números:", numeros)
print("Números maiores que 10:", maiores_que_10)
