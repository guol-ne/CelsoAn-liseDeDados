from collections import deque

# ==============================================================================
# ESTRUTURAS DE DADOS E FUNÇÕES DE SUPORTE
# ==============================================================================

# --- PARTE 1: PILHAS (Métricas e Histórico) ---
def alterar_metrica(metricas_atuais: dict, nome_metrica: str, novo_valor: float, pilha_historico: list) -> None:
    """Armazena o valor atual no histórico (Push) e define o novo valor."""
    if nome_metrica in metricas_atuais:
        valor_atual = metricas_atuais[nome_metrica]
        pilha_historico.append((nome_metrica, valor_atual))  # Push
        metricas_atuais[nome_metrica] = novo_valor
        print(f"\n✅ KPI '{nome_metrica}' atualizado de {valor_atual} para {novo_valor}.")
    else:
        print(f"\n❌ Erro: KPI '{nome_metrica}' não existe.")

def desfazer_ultima_alteracao(metricas_atuais: dict, pilha_historico: list) -> None:
    """Restaura o estado anterior retirando do topo da pilha (Pop)."""
    if pilha_historico:
        nome_metrica, valor_antigo = pilha_historico.pop()  # Pop
        metricas_atuais[nome_metrica] = valor_antigo
        print(f"\n↩️ Desfeito com sucesso! '{nome_metrica}' voltou a ser {valor_antigo}.")
    else:
        print("\n⚠️ Nada a desfazer: O histórico de alterações está vazio.")


# --- PARTE 2: FILAS (Gerenciamento de Alertas) ---
def gerar_alerta(fila_alertas: deque, mensagem_alerta: str) -> None:
    """Insere um novo alerta no final da fila (Enqueue)."""
    fila_alertas.append(mensagem_alerta)
    print(f"\n🔔 Alerta inserido na fila: \"{mensagem_alerta}\"")

def processar_proximo_alerta(fila_alertas: deque) -> None:
    """Remove e processa o alerta mais antigo do início da fila (Dequeue)."""
    if fila_alertas:
        alerta = fila_alertas.popleft()  # Dequeue
        print(f"\n⚙️ Alerta Processado: \"{alerta}\"")
    else:
        print("\n🟢 Nenhum alerta pendente: A fila está limpa.")


# --- PARTE 3: ÁRVORE BINÁRIA (Hierarquia de Metas) ---
class NoMeta:
    """Representa um nó estrutural de metas organizacionais."""
    def __init__(self, descricao_meta: str):
        self.descricao_meta = descricao_meta
        self.submeta_esquerda = None
        self.submeta_direita = None

def exibir_metas_em_pre_ordem(no_meta_atual: NoMeta, nivel: int = 0) -> None:
    """Realiza o percurso Pré-Ordem exibindo a árvore com indentação."""
    if no_meta_atual is None:
        return
    print(f"{'    ' * nivel}🎯 {no_meta_atual.descricao_meta}")
    exibir_metas_em_pre_ordem(no_meta_atual.submeta_esquerda, nivel + 1)
    exibir_metas_em_pre_ordem(no_meta_atual.submeta_direita, nivel + 1)


# ==============================================================================
# MENU INTERATIVO PARA O USUÁRIO
# ==============================================================================
def iniciar_sistema():
    # Inicialização dos estados globais do sistema
    kpis = {"Vendas Totais": 1000.0, "Taxa de Conversão": 0.05}
    historico_pilha = []
    fila_de_alertas = deque()
    
    # Construção inicial fixa da árvore de metas para visualização
    raiz_metas = NoMeta("Aumentar Lucratividade Anual em 15%")
    raiz_metas.submeta_esquerda = NoMeta("Aumentar Receita Total em 10%")
    raiz_metas.submeta_direita = NoMeta("Reduzir Custos Operacionais em 5%")
    raiz_metas.submeta_esquerda.submeta_esquerda = NoMeta("Expandir para Novo Mercado Regional")
    raiz_metas.submeta_esquerda.submeta_direita = NoMeta("Lançar 2 Novos Produtos")

    while True:
        print("\n" + "="*45)
        print("       PAINEL DE ESTRUTURAS DE DADOS         ")
        print("="*45)
        print(" [1] Visualizar KPIs e Histórico (Pilha)")
        print(" [2] Alterar Valor de um KPI")
        print(" [3] Desfazer Última Alteração (Pop)")
        print(" [4] Visualizar Alertas Pendentes (Fila)")
        print(" [5] Gerar Novo Alerta Crítico (Enqueue)")
        print(" [6] Processar Próximo Alerta da Fila (Dequeue)")
        print(" [7] Exibir Hierarquia de Metas (Árvore)")
        print(" [0] Sair do Programa")
        print("="*45)
        
        opcao = input("Escolha uma opção do menu: ").strip()

        if opcao == "1":
            print("\n--- SITUAÇÃO ATUAL DOS KPIS ---")
            for k, v in kpis.items():
                print(f"🔹 {k}: {v}")
            print(f"\nTamanho do Histórico de Desfazer: {len(historico_pilha)} alterações armazenadas.")

        elif opcao == "2":
            print("\n--- ALTERAR MÉTRICA ---")
            print("KPIs disponíveis:")
            chaves = list(kpis.keys())
            for idx, nome in enumerate(chaves, 1):
                print(f" [{idx}] {nome}")
            
            try:
                escolha = int(input("Selecione o número do KPI: ")) - 1
                if 0 <= escolha < len(chaves):
                    kpi_selecionado = chaves[escolha]
                    novo_val = float(input(f"Digite o novo valor para '{kpi_selecionado}': "))
                    alterar_metrica(kpis, kpi_selecionado, novo_val, historico_pilha)
                else:
                    print("\n❌ Seleção inválida.")
            except ValueError:
                print("\n❌ Erro: Insira um valor numérico válido.")

        elif opcao == "3":
            desfazer_ultima_alteracao(kpis, historico_pilha)

        elif opcao == "4":
            print("\n--- FILA DE ALERTAS CRÍTICOS ---")
            if fila_de_alertas:
                for i, alerta in enumerate(fila_de_alertas, 1):
                    print(f" {i}º da fila: {alerta}")
            else:
                print("🟢 NENHUM ALERTA NA FILA.")

        elif opcao == "5":
            print("\n--- GERAR ALERTA ---")
            msg = input("Escreva a mensagem de alerta (Ex: KPI X falhou): ").strip()
            if msg:
                gerar_alerta(fila_de_alertas, msg)
            else:
                print("\n❌ A mensagem não pode ser vazia.")

        elif opcao == "6":
            processar_proximo_alerta(fila_de_alertas)

        elif opcao == "7":
            print("\n--- HIERARQUIA CORPORATIVA DE METAS (PRÉ-ORDEM) ---")
            print("-" * 50)
            exibir_metas_em_pre_ordem(raiz_metas)
            print("-" * 50)

        elif opcao == "0":
            print("\nFinalizando o painel de estruturas de dados. Até mais!")
            break
        else:
            print("\n❌ Opção inválida. Tente novamente.")

# Execução do script
if __name__ == "__main__":
    iniciar_sistema()
