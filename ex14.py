nomes = []
contador = 0
while contador < 5:
    nome = input("Digite um nome: ")
    nomes.append(nome)
    contador += 1

nomes_inverso = sorted(nomes, reverse=True)

print("Original:", nomes)
print("Ordem alfabética inversa:", nomes_inverso)
