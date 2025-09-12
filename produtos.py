Produtos = [
    {"Produto":"Arroz","Quantidade":10,"Preço":20.99,},
    {"Produto":"Feijão","Quantidade":32,"Preço":15.90,},
    {"Produto":"Batata", "Quantidade":23, "Preço":8.99},
    {"Produto":"Café", "Quantidade":53, "Preço":40.99},
    {"Produto":"Farofa", "Quantidade":2, "Preço":4.99},
    {"Produto":"Tapioca", "Quantidade":12, "Preço":11.99},
    {"Produto":"Milho", "Quantidade":34, "Preço":9.99},
    {"Produto":"Beterraba", "Quantidade":22, "Preço":15.99},
    {"Produto":"Sabão em pó", "Quantidade":55, "Preço":9.99},
    {"Produto":"Sabão em barra", "Quantidade":29, "Preço":6.99},
    {"Produto":"Vassoura", "Quantidade":14, "Preço":5.99},
 ]

for lista in Produtos:
    print()

while True:
    comandos = input("""
                     Escolha a opção desejada:
                     1.Cadastra Novo Produto
                     2.Remover Produto do estoque
                     3.Lista Produtos estoque atual
                     4.Atualizar informações produto/estoque
                     0.Sair
                     """)
    if comandos == "1":
        Produto = input("Insira o nome do Produto para cadastro: ")
        Quantidade = int(input("Insira a quantidade disponivel: "))
        Preço = float(input("Insira o preço atual: ")) 

        Produtos.append({"Produto":Produto,"Quantidade":Quantidade,"Preço":Preço})

        print("Produto adicionado com sucesso!")

    elif comandos == "2":
        apagar = input("""Digite o produto que deseja apagar:
                       """)
        print(f"O item {apagar} foi removido da lista!")
        for apaga in Produtos:
            if apaga["Produto"] == apagar:
                Produtos.remove(apaga)
    elif comandos == "3":
        for lista in Produtos:
            print(f"Produto: {lista['Produto']} | Quantidade: {lista['Quantidade']} | Preço: {lista['Preço']}")
        input("Pressione enter para voltar...")
    elif comandos =="4":
        modificar = input("Qual produto deseja alterar?: ") 
        escolhe_função = input("""Oque deseja alterar?
                               1.Alterar nome
                               2.Alterar quantidade
                               3.Alterar preço
                               """)
        if escolhe_função == "1":
            modificar_nome = input("Digite nome que deseja alterar: ")   
            for produto in Produtos:
                if produto["Produto"] == modificar:
                    produto["Produto"] = modificar_nome
                    print("Modificado com sucesso!")
        elif escolhe_função == "2":
            modificar_quantidade = int(input("Insira a nova quantidade: "))
            for quantidade in Produtos:
                if quantidade["Produto"] == modificar:
                    quantidade["Quantidade"] = modificar_quantidade
                    print(f"Quantidade do {modificar} modificada para {modificar_quantidade}")
        elif escolhe_função == "3":
            modificar_preço = float(input("Digite o novo preço do produto: "))
            for preço in Produtos:
                if preço["Produto"] == modificar:
                    preço["Preço"] = modificar_preço
                    print[f"Preço do {modificar} alterado para {modificar_preço}"]
    elif comandos == "0":
        break
        


 
        
        