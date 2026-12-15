matriz = [[0] * 3 for i in range(3)]
while True:
    print("1 - Ver")
    print("2 - Mudar")
    print("3 - Buscar")
    print("0 - Sair")
    op = input("Opção: ")
    if op == "1":
        for linha in matriz:
            print(linha)
    elif op == "2":
        i = int(input("Linha: "))
        j = int(input("Coluna: "))
        matriz[i][j] = int(input("Valor: "))
    elif op == "3":
        i = int(input("Linha: "))
        j = int(input("Coluna: "))
        print(matriz[i][j])
    elif op == "0":
        break
    
    else:
        print("Essa opção não é válida!")