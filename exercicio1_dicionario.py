agenda = {}

while True:
    cpf = input("Digite o CPF (ou pare para encerrar): ")

    if cpf == "pare":
        break

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    telefone = input("Digite o telefone: ")

    agenda[cpf] = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }

print("\n--- AGENDA ---")

for cpf, dados in agenda.items():
    print(f"{cpf}: {dados['nome']}-{dados['idade']}-{dados['telefone']}")
