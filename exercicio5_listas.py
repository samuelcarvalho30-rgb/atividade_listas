import random 
nomes=[]
quantidade = int(input("Quantas pessoas compraram a rifa?"))
for i in range(quantidade):
        nome= input("Nome da pessoa que comprou:")
        nomes.append(nome)
ganhador=random.choice(nomes)
print(f"O ganhador foi: {ganhador}")
