"""
Módulo encarregado da renderização gráfica avançada e profissional de indicadores.
"""
import matplotlib.pyplot as plt

def gerar_grafico_faturamento(faturamento_mensal: dict) -> None:
    """
    Gera e salva um gráfico de colunas corporativo, amplo e de alta qualidade.
    """
    if not faturamento_mensal:
        print("⚠️ Sem dados para renderização de gráficos.")
        return

    # Organiza os meses cronologicamente
    meses_ordenados = sorted(faturamento_mensal.keys())
    valores = [faturamento_mensal[m] for m in meses_ordenados]
    
    # Mapeia nomes amigáveis para os meses (Ex: 2026-01 -> Jan/26)
    meses_nomes = []
    meses_map = {
        "01": "Jan", "02": "Fev", "03": "Mar", 
        "04": "Abr", "05": "Mai", "06": "Jun",
        "07": "Jul", "08": "Ago", "09": "Set", 
        "10": "Out", "11": "Nov", "12": "Dez"
    }
    for m in meses_ordenados:
        ano, mes = m.split("-")
        meses_nomes.append(f"{meses_map.get(mes, mes)}/{ano[2:]}")

    # --- CONFIGURAÇÃO VISUAL DO GRÁFICO (DESIGN PREMIUM) ---
    # Define o tamanho da imagem (12 polegadas de largura por 7 de altura) para ficar amplo e legível
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Paleta de cores moderna (Variações de Azul Corporativo e Teal em degradê)
    cores_degrade = ['#1f3a60', '#295284', '#3b6ea5', '#4a8bc1', '#6baad6', '#2ecc71']
    # Garante que temos cores suficientes repetindo a lista se necessário
    cores = (cores_degrade * (len(valores) // len(cores_degrade) + 1))[:len(valores)]

    # Desenha as colunas com largura ajustada e cantos retos corporativos
    barras = ax.bar(meses_nomes, valores, color=cores, width=0.55, edgecolor='#1f3a60', linewidth=1)
    
    # Adiciona linhas de grade horizontais muito suaves para não poluírem o visual
    ax.set_axisbelow(True)
    ax.grid(axis='y', linestyle=':', alpha=0.5, color='#95a5a6')
    
    # Remove as linhas de borda desnecessárias (cima, esquerda e direita) para um visual limpo (estilo Dashboard moderno)
    for borda in ['top', 'right', 'left']:
        ax.spines[borda].set_visible(False)
    ax.spines['bottom'].set_color('#2c3e50') # Deixa apenas a linha da base
    
    # --- CONFIGURAÇÃO DE TEXTOS E FONTES ---
    ax.set_title('Evolução do Faturamento Mensal - 2026', fontsize=18, fontweight='bold', color='#1a252f', pad=25)
    ax.set_xlabel('Período Analisado', fontsize=12, fontweight='semibold', color='#34495e', labelpad=15)
    ax.set_ylabel('Faturamento Realizado (R$)', fontsize=12, fontweight='semibold', color='#34495e', labelpad=15)
    
    # Formata os eixos de texto
    ax.tick_params(axis='x', labelsize=11, labelcolor='#2c3e50')
    ax.tick_params(axis='y', labelsize=11, labelcolor='#2c3e50')
    
    # Define uma folga no topo do eixo Y para os rótulos de preço não cortarem
    if valores:
        ax.set_ylim(0, max(valores) * 1.15)
    
    # Adiciona os rótulos de valores detalhados exatamente no topo de cada coluna
    for barra in barras:
        altura = barra.get_height()
        ax.annotate(
            f"R$ {altura:,.2f}",
            xy=(barra.get_x() + barra.get_width() / 2, altura),
            xytext=(0, 8),  # Deslocamento vertical de 8 pontos para cima da barra
            textcoords="offset points",
            ha='center', va='bottom',
            fontsize=10.5, fontweight='bold', color='#2c3e50'
        )

    # Ajusta o layout para evitar cortes nas margens externas
    plt.tight_layout()
    
    # Salva em alta resolução (300 DPI) para impressão ou anexação perfeita em PDFs
    plt.savefig('grafico_faturamento.png', dpi=300)
    plt.close()
    print("📊 Gráfico executivo de alta resolução 'grafico_faturamento.png' gerado com sucesso!")
