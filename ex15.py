lista_compras = []
while True:
    print("\n1 Adicionar item\n2 Remover item\n3 Mostrar lista\n4 Sair")
    opcao = input("Escolha uma opção: ")
    if opcao == "1":
        item = input("Digite o item a adicionar: ")
        lista_compras.append(item)
    elif opcao == "2":
        item = input("Digite o item a remover: ")
        if item in lista_compras:
            lista_compras.remove(item)
        else:
            print("Item não encontrado.")
    elif opcao == "3":
        print("Lista de compras:", lista_compras)
    elif opcao == "4":
        print("Saindo...")
        break
    else:
        print("Opção inválida.")
