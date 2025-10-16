notas = []
contador = 0
while contador < 5:
    nota = float(input("Digite uma nota: "))
    notas.append(nota)
    contador += 1

media = sum(notas) / len(notas)
acima_media = 0
for nota in notas:
    if nota > media:
        acima_media += 1

print("Média das notas:", media)
print("Notas acima da média:", acima_media)

