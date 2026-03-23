# Simula um banco de dados já existente, seguindo a seguite lógica: ID: {"nome": "Nome do produto", "preco": Valor, "estoque": Quantidade}}
produtos = {
    1: {"nome": "Camisa", "preco": 50.0, "estoque": 10},
    2: {"nome": "Calça", "preco": 100.0, "estoque": 5},
    3: {"nome": "Tênis", "preco": 150.0, "estoque": 3}
}

# Lista que armazena as vendas
vendas = []

#Definindo as ações do menu principal
def exibir_produtos():             #defina a função de exibir os produtos
    print("\n--- Produtos Disponíveis ---")          #exibe os produtos disponíveis e seu estoque
    for id_prod, info in produtos.items():
        print(f"ID: {id_prod} | {info['nome']} - R$ {info['preco']:.2f} (Estoque: {info['estoque']})")
    print("-" * 30)

def realizar_venda():        #define a função que realiza vendas
    exibir_produtos()                              #exibe os produtos disponíveis e seu estoque
    id_venda = int(input("Digite o ID do produto que deseja vender: "))           #identifica o item vendido pelo ID
    
    if id_venda in produtos:          #começa as verificações para a venda
        if produtos[id_venda]['estoque'] > 0:                 #verifica se tem estoque
            qtd = int(input(f"Quantas unidades de {produtos[id_venda]['nome']}? "))    #tendo estoque>0 pergunta quantos deseja vender
            
            if qtd <= produtos[id_venda]['estoque']:     #verifica se a quantidade desejada é maior do que o estoque disponível
                total = qtd * produtos[id_venda]['preco']      #calcula o total da venda, preço de venda x quantidade
                
                
                produtos[id_venda]['estoque'] -= qtd         # Atualiza o estoque removendo a quantidade vendida
                
                # Registra a venda na lista de vendas
                vendas.append({
                    "produto": produtos[id_venda]['nome'],         #nome do produto
                    "quantidade": qtd,                             #quantidade na venda
                    "total": total                                 #valor total da venda
                })
                print(f"Venda realizada! Total: R$ {total:.2f}") 
            else:
                print("Estoque insuficiente.")          #se quantidade desejada > estoque avisa
        else:
            print("Produto esgotado.")                    #se estoque estiver zerado, avisa antes de perguntar quantas o cliente deseja
    else:
        print("Produto não encontrado.")           #se o id não for reconhecido, avisa que o id não foi encontrado

def gerar_relatorio():        #define a função geradora de relatório
    print("\n" + "="*30)
    print("      RELATÓRIO DE VENDAS")
    print("="*30)
    
    total_geral = 0
    if vendas == []:               
        print("Nenhuma venda realizada.")
    else:
        for v in vendas:
            print(f"Produto: {v['produto']} | Qtd: {v['quantidade']} | Total: R$ {v['total']:.2f}")     #exibe as vendas realizadas individualmente
            total_geral += v['total']
        
    print("-" * 30)
    print(f"Total Vendido: R$ {total_geral:.2f}")
    print("="*30 + "\n")

def cadastrar_produto():             #define a função que cadastra novos produtos
    
    print('Digite as informações do produto: ')
    id = int(input('Digite o ID do produto: '))            
    if id in produtos:                              #verifica se o novo id já existe no banco de dados
        print('Id já cadastrado, por favor tente novamente')            #se sim, avisa e volta ao menu
    else:                                           #se não, continua o cadastro
        nome=input('Digite o nome do produto: ')
        preco = float(input('Digite o preço do produto: '))
        estoque = int(input('Digite o estoque do produto: '))
        produtos[id] = {'nome': nome, 'preco': preco, 'estoque': estoque}
        print(f"Produto '{nome}' cadastrado com sucesso!")
        
# define o menu e para exibí-lo até a ordem de saída
def menu():
    while True:
        print("\n1. Ver Produtos")
        print("2. Realizar Venda")
        print("3. Relatório de Vendas")
        print("4. Cadastrar")
        print("5. Sair")
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            exibir_produtos() 
        elif opcao == "2":
            realizar_venda()
        elif opcao == "3":
            gerar_relatorio()
        elif opcao == "5":
            break
        elif opcao == "4":
            cadastrar_produto()
        else:
            print("Opção inválida.")


# Executa o menu
menu()
