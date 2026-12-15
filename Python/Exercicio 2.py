numeros = []

op = None

while op != 5:
    print("Opções:")
    print("1 - Adicionar número")
    print("2 - Buscar valor")
    print("3 - Excluir valor")
    print("4 - Excluir por posição")
    print("5 - Sair")
    print("Lista atual:", numeros)
    print("Escolha uma opção: ")
    op = int(input())

    if op == 1:
        print("Digite um número: ")
        x = int(input())
        numeros.append(x)

    elif op == 2:
        print("Busque um valor: ")
        a = int(input())
        if a in numeros:
            print("O valor está na lista")
        else:
            print("O valor não está na lista")

    elif op == 3:
        print("Digite o número que você quer excluir da lista: ")
        b = int(input())
        if b in numeros:
            numeros.remove(b)
        else:
            print("Esse número não está na lista")

    elif op == 4:
        print("Qual posição do valor que você quer remover?")
        posic = int(input())
        if posic >= 0 and posic < len(numeros):
            removido = numeros.pop(posic)
            print("Valor removido:", removido)
        else:
            print("Essa posição não existe na lista")

    elif op == 5:
        print("Programa encerrado")

    else:
        print("Opção inválida")