import time
import random


otimizar = input('Gostaria de Ver:\n [1] Ver tempos de execução \n [2] Ver Dados das vendas dos produtos\n [3] Ver faturamento dos produtos\n [4] Sair\n')
# --- 1. IMPLEMENTAÇÃO DAS FUNÇÕES ---
def faturamento_por_produto_v1(lista_vendas):
    """Abordagem eficiente usando tabela Hash (Dicionário)."""
    faturamento = {}
    for data, prod, qtd, valor_unit in lista_vendas:
        total_venda = qtd * valor_unit
        if prod in faturamento:
            faturamento[prod] += total_venda
        else:
            faturamento[prod] = total_venda
    return faturamento
def faturamento_por_produto_v2(lista_vendas):
    """Abordagem ineficiente com loops aninhados propositais."""
    # Cria o conjunto de produtos únicos
    produtos_unicos = set(prod for _, prod, _, _ in lista_vendas)
    faturamento = {}
  # Para cada produto único, varre a lista inteira novamente
    for prod_unico in produtos_unicos:
        soma = 0.0
        for data, prod, qtd, valor_unit in lista_vendas:
            if prod == prod_unico:
                soma += qtd * valor_unit
        faturamento[prod_unico] = soma
    return faturamento
# --- 2. MEDINDO O DESEMPENHO NA PRÁTICA ---
def gerar_dados_vendas(n_registros, n_produtos=50):
    """Função auxiliar para gerar dados randômicos de vendas."""
    produtos = [f"PROD_{i:02d}" for i in range(n_produtos)]
    dados = []
    for _ in range(n_registros):
        data = "2026-06-07"
        prod = random.choice(produtos)
        qtd = random.randint(1, 10)
        valor_unit = round(random.uniform(5.0, 150.0), 2)
        dados.append((data, prod, qtd, valor_unit))
    return dados
# Gerando 10.000 registros

dados_vendas = gerar_dados_vendas(10000, n_produtos=50)
execucao = True
while execucao == True:

# Executando os testes 3 vezes
    if otimizar == '1':
        print("Executando medições de tempo (3 repetições)...")
        for i in range(3):
            print(f"\n--- Rodada {i+1} ---") 
            # Testando Função A (v1)
            inicio_v1 = time.perf_counter()
            faturamento_por_produto_v1(dados_vendas)
            fim_v1 = time.perf_counter()
            tempo_v1 = fim_v1 - inicio_v1
            # Testando Função B (v2)
            inicio_v2 = time.perf_counter()
            faturamento_por_produto_v2(dados_vendas)
            fim_v2 = time.perf_counter()
            tempo_v2 = fim_v2 - inicio_v2
            
            print(f"Função A (v1 - Dicionário Direto): {tempo_v1:.5f} segundos")
            print(f"Função B (v2 - Loops Aninhados) : {tempo_v2:.5f} segundos")
        break
    elif otimizar == '2':
        print(dados_vendas)
        break

    elif otimizar == '3':
        print("\n--- Processando faturamento por produto... ---")
        resultados = faturamento_por_produto_v1(dados_vendas)
    
        print("\n+" + "-"*16 + "+" + "-"*20 + "+")
        print(f"| {'PRODUTO':<14} | {'FATURAMENTO (R$)':>18} |")
        print("+" + "-"*16 + "+" + "-"*20 + "+")
    
         # O sorted() garante que PROD_A venha antes de PROD_B, etc.
        for produto in sorted(resultados.keys()):
            total = resultados[produto]
            print(f"| {produto:<14} | {total:>18,.2f} |")
            
        print("+" + "-"*16 + "+" + "-"*20 + "+")
        break
    elif otimizar == '4':
        break