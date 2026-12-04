lista =
[]
maior_palavra=""

while True :
    palavra = input(" digite uma palavra")
    if palavra == "sair":
        break
    lista.append(palavra)
for palavra in lista:
    if len(palavra)> len (maior_palavra):
        maior_palavra= palavra
print("A maior digitada foi: ", maior_palavra)