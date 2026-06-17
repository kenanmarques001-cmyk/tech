# o whille repete um bloco enquanto uma condiçao for verdadeira.
motos = []
while True:
    print("\n=== REVENDA DE MOTOS ===")
    print("1 - Adicionar moto")
    print("2 - Listar motos")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")
# verifica uma condicao.se for verdadeira, ele executa a açao.
    if opcao == "1":
        marca = input("Marca: ")
        modelo = input("Modelo: ")
        preco = input("Preço: R$ ")

        moto = {
            "marca": marca,
            "modelo": modelo,
            "preco": preco
        }

        motos.append(moto)
        print("Moto cadastrada!")
# verifica outra condiçao caso a anterior seja falsa.
    elif opcao == "2":
        print("\n=== ESTOQUE ===")
        for moto in motos:
            print(f"{moto['marca']} - {moto['modelo']} - R$ {moto['preco']}")

    elif opcao == "3":
        print("Programa encerrado.")
        break
#verificado quando nenhuma condiçao anterior for verdadeira
    else:
        print("Opção inválida.")
