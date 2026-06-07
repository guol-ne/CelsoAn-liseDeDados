"""
Módulo que gerencia o fluxo de controle de alertas utilizando a estrutura Fila (FIFO).
"""
from collections import deque

class FilaAlertasKPI:
    """Classe wrapper para simulação de fila de incidentes críticos."""
    def __init__(self):
        # Utiliza o deque para garantir remoções O(1) na ponta esquerda
        self._fila = deque()

    def enqueue_alerta(self, mensagem: str) -> None:
        """Adiciona um alerta de métrica crítica ao final da fila. O(1)"""
        self._fila.append(mensagem)

    def dequeue_alerta(self) -> str | None:
        """Remove e processa o alerta mais antigo da fila. O(1)"""
        if self._fila:
            return self._fila.popleft()
        return None

    def obter_todos(self) -> list:
        """Retorna uma cópia em lista estática dos alertas pendentes."""
        return list(self._fila)
