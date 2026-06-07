"""
Orquestrador Principal do Protótipo Funcional de Dashboard de Métricas.
"""
import os
from processamento_kpis import (carregar_dados, salvar_dados, 
                                calcular_faturamento_por_mes, calcular_variacao_temporal)
from estruturas_metricas import FilaAlertasKPI
from visualizador import gerar_grafico_faturamento
from pathlib import Path

# 1. Descobre a pasta exata onde o seu script 'dashboard_metricas.py' está salvo
DIRETORIO_ATUAL = os.path.dirname(os.path.abspath(__file__))

# 2. Junta a pasta atual com o nome do arquivo JSON de forma segura
ARQUIVO_BASE = os.path.join(DIRETORIO_ATUAL, "dados_vendas.json")

print(f"O Python está procurando o arquivo em: {ARQUIVO_BASE}")

def main():
    # 1. Coleta e Persistência (Carga inicial)
    vendas = carregar_dados(ARQUIVO_BASE)
    
    # 2. Inicialização da Estrutura de Dados Avançada (Fila)
    gerenciador_alertas = FilaAlertasKPI()
    
    # 3. Processamento de KPIs e Análise Temporal
    faturamento = calcular_faturamento_por_mes(vendas)
    
    mes_anterior = "2026-05"
    mes_atual = "2026-06"
    variacao = calcular_variacao_temporal(faturamento, mes_anterior, mes_atual)
    
    # Regra de negócio S.M.A.R.T: Alerta se o crescimento for menor que 20%
    if variacao < 20.0:
        gerenciador_alertas.enqueue_alerta(
            f"Alerta Crítico: Crescimento de {variacao:.1f}% entre {mes_anterior} e {mes_atual} ficou abaixo da meta de 20%."
        )

    # --- MENU INTERATIVO DO PROTÓTIPO ---
    while True:
        print("\n" + "="*50)
        print("       PROTÓTIPO INTERATIVO - DASHBOARD KPI  ")
        print("="*50)
        print(" [1] Exibir Indicadores Técnicos & Análise Temporal")
        print(" [2] Gerar Gráfico de Linhas/Barras (Matplotlib)")
        print(" [3] Visualizar Fila de Alertas Críticos")
        print(" [4] Processar/Limpar Próximo Alerta (FIFO)")
        print(" [5] Simular Entrada de Nova Venda Coletada")
        print(" [0] Sair do Sistema")
        print("="*50)
        
        opcao = input("Selecione uma opção: ").strip()
        
        if opcao == "1":
            print("\n📈 --- INDICADORES PROCESSADOS ---")
            for mes, total in sorted(faturamento.items()):
                print(f"📅 Mês {mes}: R$ {total:,.2f}")
            print(f"🔄 Variação Temporal ({mes_anterior} vs {mes_atual}): {variacao:+.2f}%")
            
        elif opcao == "2":
            gerar_grafico_faturamento(faturamento)
            
        elif opcao == "3":
            alertas = gerenciador_alertas.obter_todos()
            print("\n📋 --- FILA DE INCIDENTES CRÍTICOS (ORDEM DE CHEGADA) ---")
            if alertas:
                for i, msg in enumerate(alertas, 1):
                    print(f" {i}. {msg}")
            else:
                print("🟢 Fila vazia. Todos os indicadores estão estáveis.")
                
        elif opcao == "4":
            removido = gerenciador_alertas.dequeue_alerta()
            if removido:
                print(f"\n✅ Alerta mitigado e removido: \n\"{removido}\"")
            else:
                print("\n🟢 Sem alertas para processar.")
                
        elif opcao == "5":
            print("\n📥 --- ENTRADA DE DADOS ---")
            try:
                prod = input("Código do Produto: ").strip().upper()
                qtd = int(input("Quantidade: "))
                preco = float(input("Valor Unitário: R$ "))
                data_venda = input("Data (AAAA-MM-DD): ").strip()
                
                # Registra e persiste dinamicamente
                vendas.append({"data": data_venda, "produto": prod, "quantidade": qtd, "valor_unitario": preco})
                salvar_dados(ARQUIVO_BASE, vendas)
                
                # Recalcula o estado do sistema instantaneamente
                faturamento = calcular_faturamento_por_mes(vendas)
                variacao = calcular_variacao_temporal(faturamento, mes_anterior, mes_atual)
                print("\n✅ Dados persistidos no arquivo JSON e métricas atualizadas!")
            except ValueError:
                print("\n❌ Erro de digitação. Operação cancelada.")
                
        elif opcao == "0":
            print("\nEncerrando o protótipo do Dashboard.")
            break
        else:
            print("\n❌ Opção inválida.")

if __name__ == "__main__":
    main()
