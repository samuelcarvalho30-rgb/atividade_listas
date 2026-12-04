lista = []
lista 2
lisa3=[lista, li]
numero=int(input("diga aquatidade de numeros:"))
for l in range(numero):
    numeros= int( input("digite o numero:"))
    lista.append(numeros)
cont=0
impar=0
par=0
for numeros in lista:
    if numeros%2 ==0:
        par+=1
    else:
        impar+=1
print(f"Quantidade de numeros pares:{par}")
print(f"Quantidade de numeros imparés:{impar}") 

