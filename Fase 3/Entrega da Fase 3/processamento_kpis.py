"""
Módulo responsável pela carga de dados, persistência e análise temporal de KPIs.
"""
import json
from datetime import datetime

def carregar_dados(caminho_arquivo: str) -> list:
    """Carrega a base de dados de vendas a partir de um arquivo JSON."""
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"⚠️ Arquivo {caminho_arquivo} não encontrado. Iniciando base vazia.")
        return []

def salvar_dados(caminho_arquivo: str, dados: list) -> None:
    """Persiste a lista atualizada de vendas em um arquivo JSON."""
    with open(caminho_arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)

def calcular_faturamento_por_mes(lista_vendas: list) -> dict:
    """
    Agrupa e calcula o faturamento total indexado pelo ano-mês (YYYY-MM).
    Complexidade de Tempo: O(n)
    """
    faturamento_mensal = {}
    for venda in lista_vendas:
        data_obj = datetime.strptime(venda['data'], "%Y-%m-%d")
        mes_chave = data_obj.strftime("%Y-%m")
        total_venda = venda['quantidade'] * venda['valor_unitario']
        
        faturamento_mensal[mes_chave] = faturamento_mensal.get(mes_chave, 0.0) + total_venda
    return faturamento_mensal

def calcular_variacao_temporal(faturamento_mensal: dict, mes_anterior: str, mes_atual: str) -> float:
    """
    Calcula a variação percentual de faturamento entre dois meses (Análise Temporal).
    Complexidade de Tempo: O(1)
    """
    fat_antigo = faturamento_mensal.get(mes_anterior, 0.0)
    fat_novo = faturamento_mensal.get(mes_atual, 0.0)
    
    if fat_antigo == 0:
        return 0.0
    return ((fat_novo - fat_antigo) / fat_antigo) * 100
