import random
import time

# ==========================================
# 1. FUNÇÕES DE DETECÇÃO DE DUPLICADAS
# ==========================================

def encontrar_transacoes_duplicadas_v1(lista_ids_transacao):
    """Versão original usando listas comuns - Complexidade de Tempo: O(n²)"""
    duplicadas = []
    vistos = []  # Armazena todos os IDs já vistos
    for id_transacao in lista_ids_transacao:
        if id_transacao in vistos:  # O(k) onde k é o tamanho de 'vistos'
            if id_transacao not in duplicadas:  # O(m) onde m é o tamanho de 'duplicadas'
                duplicadas.append(id_transacao)
        else:
            vistos.append(id_transacao)
    return duplicadas


def encontrar_transacoes_duplicadas_v2(lista_ids_transacao):
    """Versão otimizada usando conjuntos (sets) - Complexidade de Tempo: O(n)"""
    vistos = set()
    duplicadas = set()
    for id_transacao in lista_ids_transacao:
        if id_transacao in vistos:  # O(1) médio em tabelas Hash
            duplicadas.add(id_transacao)  # O(1) médio
        else:
            vistos.add(id_transacao)  # O(1) médio
    return list(duplicadas)


# ==========================================
# 2. GERADOR DE BANCO DE DADOS ALEATÓRIOS
# ==========================================

def gerar_banco_transacoes_aleatorias(total_transacoes=25000, taxa_duplicadas=0.15):
    """
    Gera uma lista simulada de IDs de transação com um percentual de duplicadas.
    
    :param total_transacoes: Número total de registros a serem gerados.
    :param taxa_duplicadas: Proporção aproximada de IDs repetidos na base.
    """
    # Define um teto menor de IDs únicos para forçar a ocorrência de repetições
    limite_ids_unicos = int(total_transacoes * (1 - taxa_duplicadas))
    
    print(f"⚙️ Gerando {total_transacoes:,} IDs de transações aleatórias...")
    print(f"📊 Configuração: Esperado aprox. {limite_ids_unicos:,} IDs únicos.")
    
    # Gera IDs aleatórios dentro do intervalo configurado
    banco_dados_ids = [f"TX_{random.randint(1, limite_ids_unicos)}" for _ in range(total_transacoes)]
    return banco_dados_ids


# ==========================================
# 3. ROTINA DE TESTE E MEDIÇÃO DE DESEMPENHO
# ==========================================

if __name__ == "__main__":
    # Gerando um lote de 25.000 transações
    # (25 mil é um bom tamanho para ver a lentidão da v1 sem travar o computador)
    transacoes_simuladas = gerar_banco_transacoes_aleatorias(total_transacoes=25000)
    
    print("\n" + "="*50)
    print(" INICIANDO BENCHMARK DE DESEMPENHO ")
    print("="*50)
    
    # --- TESTANDO A VERSÃO 1 (LISTAS) ---
    print("⏳ Executando Versão 1 (Listas - O(n²))... Por favor, aguarde.")
    inicio_v1 = time.perf_counter()
    resultado_v1 = encontrar_transacoes_duplicadas_v1(transacoes_simuladas)
    fim_v1 = time.perf_counter()
    tempo_v1 = fim_v1 - inicio_v1
    
    # --- TESTANDO A VERSÃO 2 (SETS) ---
    print("⚡ Executando Versão 2 (Sets - O(n))... Instantâneo.")
    inicio_v2 = time.perf_counter()
    resultado_v2 = encontrar_transacoes_duplicadas_v2(transacoes_simuladas)
    fim_v2 = time.perf_counter()
    tempo_v2 = fim_v2 - inicio_v2
    
    # --- RESULTADOS COMPARTILHADOS ---
    print("\n" + "="*50)
    print("             RESULTADOS FINAIS              ")
    print("="*50)
    print(f"Total de duplicadas encontradas (v1): {len(resultado_v1):,}")
    print(f"Total de duplicadas encontradas (v2): {len(resultado_v2):,}")
    print("-" * 50)
    print(f"⏱️ Tempo da Versão 1 (Listas): {tempo_v1:.5f} segundos")
    print(f"⏱️ Tempo da Versão 2 (Sets)  : {tempo_v2:.5f} segundos")
    print("-" * 50)
    
    if tempo_v2 > 0:
        fator_velocidade = tempo_v1 / tempo_v2
        print(f"🚀 A versão otimizada com SETS foi {fator_velocidade:.1f}x mais rápida!")
    print("="*50)
