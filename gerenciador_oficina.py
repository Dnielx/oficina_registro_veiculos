registros = []   

quantidade = 2

print("\nRegrito geral carros da oficina")
for i in range(quantidade):
    print(f"\n--- Registro {i + 1} ---")
    marca= input("Marca: ").strip().lower()
    modelo = input("Modelo: ").strip().lower()
    ano= int(input("Ano: "))
    dono= input("Dono: ").strip().lower()
    codigo_cliente= str(input("Digite o código do cliente: ")).strip().lower()

    registro= {"marca": marca, "modelo": modelo , "ano": ano, "dono": dono , "codigo_cliente": codigo_cliente}
    registros.append(registro)

while True:
    print("\n--- BUSCAR REGISTRO ---")
    print("1 - Código | 2 - Dono | 3 - Modelo | 4 - Ano | 0 - Sair")
    opcao = input("Opção: ").strip()

    if opcao == "0":
        print("Saindo da busca...")
        break
    
    if opcao not in ("1", "2", "3", "4"):
        print("Opção inválida. Digite de 0 a 4.")
        continue

    busca = input("\n Digite o dado do Cliente : ").strip().lower()

    for dado in registros:
        if (
            (opcao == "1" and str(dado["codigo_cliente"]).strip().lower() == busca)
            or (opcao == "2" and str(dado["dono"]).strip().lower() == busca)
            or (opcao == "3" and str(dado["modelo"]).strip().lower() == busca)
            or (opcao == "4" and str(dado["ano"]).strip() == busca)
        ):
            print(f"Código: {dado['codigo_cliente']} | Dono: {dado['dono']} | Marca: {dado['marca']} | Modelo: {dado['modelo']} | Ano: {dado['ano']}")
            break
    else:
        print("Nada encontrado.")



    

