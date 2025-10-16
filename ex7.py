produtos = ["Arroz", "Feijão", "Macarrão", "Óleo", "Sal"]
precos = [5.99, 4.50, 3.75, 6.20, 2.10]
for i in range(len(produtos)):
    
    print(f"Produto: {produtos[i]} - Preço: R${precos[i]:.2f}")
