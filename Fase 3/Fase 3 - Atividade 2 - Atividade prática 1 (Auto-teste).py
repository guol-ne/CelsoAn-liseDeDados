from collections import deque

# ==============================================================================
# PARTE 1: SISTEMA DE "DESFAZER" PARA EDIÇÃO DE MÉTRICAS (PILHAS - LIFO)
# ==============================================================================

def alterar_metrica(metricas_atuais: dict, nome_metrica: str, novo_valor: float, pilha_historico: list) -> None:
    """
    Altera o valor de um indicador e armazena o estado anterior na pilha de histórico.
    
    Aplica o conceito de 'Push' inserindo o elemento no topo/final da lista.
    """
    if nome_metrica in metricas_atuais:
        valor_atual = metricas_atuais[nome_metrica]
        # Push: Armazena o estado anterior (tupla) no topo da pilha
        pilha_historico.append((nome_metrica, valor_atual))
        # Atualiza o valor atual no dicionário
        metricas_atuais[nome_metrica] = novo_valor
        print(f"✅ KPI '{nome_metrica}' atualizado com sucesso de {valor_atual} para {novo_valor}.")
    else:
        print(f"❌ Erro: KPI '{nome_metrica}' não encontrado no sistema.")


def desfazer_ultima_alteracao(metricas_atuais: dict, pilha_historico: list) -> None:
    """
    Remove a última alteração realizada do histórico e restaura o KPI associado.
    
    Aplica o conceito de 'Pop' removendo e retornando o último elemento da lista.
    """
    # Verifica se a pilha não está vazia
    if pilha_historico:
        # Pop: Remove o último estado inserido (topo da pilha)
        nome_metrica, valor_antigo = pilha_historico.pop()
        # Restaura o valor antigo no dicionário de métricas atuais
        metricas_atuais[nome_metrica] = valor_antigo
        print(f"↩️ Desfeito com sucesso! '{nome_metrica}' voltou a ser {valor_antigo}.")
    else:
        print("⚠️ Nada a desfazer: O histórico de alterações está vazio.")


# ==============================================================================
# PARTE 2: FILA DE PROCESSAMENTO DE ALERTAS DE INDICADORES (FILAS - FIFO)
# ==============================================================================

def gerar_alerta(fila_alertas: deque, mensagem_alerta: str) -> None:
    """
    Adiciona uma nova mensagem de alerta crítico ao final da fila para processamento.
    
    Aplica o conceito de 'Enqueue' adicionando o elemento na ponta direita da estrutura.
    """
    fila_alertas.append(mensagem_alerta)
    print(f"🔔 Novo Alerta Gerado: \"{mensagem_alerta}\"")


def processar_proximo_alerta(fila_alertas: deque) -> str | None:
    """
    Remove e retorna o alerta mais antigo que está aguardando no início da fila.
    
    Aplica o conceito de 'Dequeue' retirando o elemento da ponta esquerda.
    """
    # Verifica se a fila possui elementos
    if fila_alertas:
        # Dequeue: Remove e retorna o item do início da fila (Lado esquerdo)
        alerta = fila_alertas.popleft()
        return alerta
    else:
        print("🟢 Nenhum alerta para processar: A fila está limpa.")
        return None


# ==============================================================================
# PARTE 3: REPRESENTAÇÃO HIERÁRQUICA DE METAS (ÁRVORES BINÁRIAS)
# ==============================================================================

class NoMeta:
    """Classe que representa um Nó individual dentro de uma Árvore Binária de Metas."""
    def __init__(self, descricao_meta: str):
        self.descricao_meta = descricao_meta
        self.submeta_esquerda = None  # Referência ao filho da esquerda
        self.submeta_direita = None   # Referência ao filho da direita


def exibir_metas_em_pre_ordem(no_meta_atual: NoMeta, nivel: int = 0) -> None:
    """
    Exibe a hierarquia de metas no terminal usando o percurso Pré-ordem (Raiz-Esq-Dir).
    
    A indentação visual é controlada proporcionalmente pelo nível de profundidade da árvore.
    """
    if no_meta_atual is None:
        return
    
    # Processa a Raiz (Imprime o nó atual com recuo baseado no nível)
    espacamento = "    " * nivel
    print(f"{espacamento}🎯 {no_meta_atual.descricao_meta}")
    
    # Percorre recursivamente o lado esquerdo incrementando o nível
    exibir_metas_em_pre_ordem(no_meta_atual.submeta_esquerda, nivel + 1)
    
    # Percorre recursivamente o lado direito incrementando o nível
    exibir_metas_em_pre_ordem(no_meta_atual.submeta_direita, nivel + 1)


# ==============================================================================
# BLOCOS DE TESTE DA ROTINA DO PROGRAMA
# ==============================================================================
if __name__ == "__main__":
    
    print("=" * 60)
    print("🧪 EXECUTANDO TESTE - PARTE 1 (PILHA DE HISTÓRICO)")
    print("=" * 60)
    
    # Inicialização das variáveis
    kpis = {"Vendas Totais": 1000.0, "Taxa de Conversão": 0.05}
    historico = []
    
    print(f"Estado Inicial KPIs: {kpis}\n")
    
    # Efetuando 3 alterações consecutivas
    alterar_metrica(kpis, "Vendas Totais", 1250.0, historico)
    print(f"KPIs Atuais: {kpis} | Pilha: {historico}\n")
    
    alterar_metrica(kpis, "Taxa de Conversão", 0.08, historico)
    print(f"KPIs Atuais: {kpis} | Pilha: {historico}\n")
    
    alterar_metrica(kpis, "Vendas Totais", 1500.0, historico)
    print(f"KPIs Atuais: {kpis} | Pilha: {historico}\n")
    
    # Desfazendo as alterações consecutivamente (LIFO)
    print("--- Acionando comando Desfazer ---")
    desfazer_ultima_alteracao(kpis, historico)
    print(f"KPIs Atuais: {kpis} | Pilha: {historico}\n")
    
    desfazer_ultima_alteracao(kpis, historico)
    print(f"KPIs Atuais: {kpis} | Pilha: {historico}\n")
    
    desfazer_ultima_alteracao(kpis, historico)
    print(f"KPIs Atuais: {kpis} | Pilha: {historico}\n")
    
    # Testando o caso de erro: Desfazer com histórico já zerado
    desfazer_ultima_alteracao(kpis, historico)

    
    print("\n" + "=" * 60)
    print("🧪 EXECUTANDO TESTE - PARTE 2 (FILA DE ALERTAS)")
    print("=" * 60)
    
    # Inicializando o deque para simular a fila FIFO
    fila_de_alertas = deque()
    
    # Gerando os alertas críticos em sequência
    gerar_alerta(fila_de_alertas, "KPI 'Taxa de Rejeição' acima de 10%")
    gerar_alerta(fila_de_alertas, "KPI 'Faturamento Diário' abaixo da meta crítica")
    gerar_alerta(fila_de_alertas, "KPI 'Tempo de Resposta' disparou no servidor")
    
    print(f"\nEstado Inicial da Fila ({len(fila_de_alertas)} itens): {list(fila_de_alertas)}\n")
    
    # Processando os alertas na ordem de chegada (FIFO)
    for i in range(3):
        alerta_em_tratamento = processar_proximo_alerta(fila_de_alertas)
        print(f"⚙️ Processando: \"{alerta_em_tratamento}\"")
        print(f"📋 Fila Restante: {list(fila_de_alertas)}\n")
        
    # Testando tratamento de erro de fila vazia
    processar_proximo_alerta(fila_de_alertas)

    
    print("\n" + "=" * 60)
    print("🧪 EXECUTANDO TESTE - PARTE 3 (ÁRVORE BINÁRIA DE METAS)")
    print("=" * 60)
    
    # Construção Manual da Hierarquia de Metas (Nível 1 - Raiz)
    raiz_metas = NoMeta("Aumentar Lucratividade Anual em 15%")
    
    # Alocação das submetas de Nível 2
    raiz_metas.submeta_esquerda = NoMeta("Aumentar Receita Total em 10%")
    raiz_metas.submeta_direita = NoMeta("Reduzir Custos Operacionais em 5%")
    
    # Alocação das submetas de Nível 3 (Filhos do nó da esquerda da Receita)
    raiz_metas.submeta_esquerda.submeta_esquerda = NoMeta("Expandir para Novo Mercado Regional")
    raiz_metas.submeta_esquerda.submeta_direita = NoMeta("Lançar 2 Novos Produtos")
    
    print("Visualização estruturada da árvore (Percurso Pré-Ordem):\n")
    exibir_metas_em_pre_ordem(raiz_metas)
    print("=" * 60)
