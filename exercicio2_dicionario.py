principal = {}
backup = {}

while True:
    chave = input("Digite a chave (ou pare para sair): ")

    if chave == "pare":
        break

    valor = input("Digite o valor: ")

    # Insere o dado no dicionário principal
    principal[chave] = valor

    # Realiza o backup
    backup[chave] = valor

    # Verifica se o dicionário principal atingiu 5 elementos
    if len(principal) == 5:
        print("\nDicionário principal atingiu 5 elementos!")
        print("Dados:", principal)

        # Apaga os dados do dicionário principal
        principal.clear()

print("\nDicionário de backup completo:")
print(backup)

print("\nDados restantes no dicionário principal:")
print(principal)