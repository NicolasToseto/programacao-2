numeros = []
tamanho = 0

while tamanho < 5:
    print("Digite um número: ")
    x = int(input())
    numeros.append(x)
    tamanho = tamanho + 1
    
print("Busque um valor: ")
a = int(input())

if a in numeros:
    print("O valor está na lista")

else:
    print("O valor não esta na lista")
    
print("Exclua um valor")

print("digite um número que vc quer excluir da Lista: ")
b = int(input())
if b in numeros:
    numeros.remove(b)
    print(numeros)
    
else:
    print("Esse número não esta na lista")
    print(numeros)
