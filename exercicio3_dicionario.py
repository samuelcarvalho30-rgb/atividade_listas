pessoas = {}
menores = {}

quantidade = int(input("Quantas pessoas deseja cadastrar? "))

for i in range(quantidade):
    print(f"\nCadastro da pessoa {i + 1}")

    cpf = input("Digite o CPF: ")
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    pessoas[cpf] = {
        "nome": nome,
        "idade": idade
    }

# Verifica quem é menor de idade
for cpf, dados in pessoas.copy().items():
    if dados["idade"] < 18:
        menores[cpf] = dados
        del pessoas[cpf]

print("\n--- PESSOAS MAIORES DE 18 ANOS ---")
print(pessoas)

print("\n--- PESSOAS MENORES DE 18 ANOS ---")
print(menores)