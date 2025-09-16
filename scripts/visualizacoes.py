"""
Módulo de Visualizações para Análise COMPAS - NC104
Disciplina: Introdução à Ciência dos Dados e à Informação
Professor: Dr. Eduardo Moura

Este módulo contém funções especializadas para criar visualizações
críticas e informativas dos dados COMPAS, com foco pedagógico.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from matplotlib.patches import Rectangle
import warnings

warnings.filterwarnings('ignore')

# Configurações globais de estilo
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Cores para consistência visual
CORES = {
    'afroamericano': '#2E8B57',  # Verde mar
    'branco': '#FF6B6B',        # Coral
    'hispanico': '#4ECDC4',     # Turquesa
    'baixo': '#90EE90',         # Verde claro
    'medio': '#FFD700',         # Dourado
    'alto': '#FF6347',          # Vermelho tomate
    'background': '#F8F8FF',    # Branco fantasma
    'texto': '#2F2F2F'          # Cinza escuro
}

def configurar_estilo_grafico():
    """Configura estilo padrão para todos os gráficos."""
    plt.rcParams.update({
        'figure.figsize': (12, 8),
        'font.size': 12,
        'axes.titlesize': 16,
        'axes.labelsize': 14,
        'xtick.labelsize': 12,
        'ytick.labelsize': 12,
        'legend.fontsize': 12,
        'figure.titlesize': 18,
        'axes.spines.top': False,
        'axes.spines.right': False,
        'axes.grid': True,
        'grid.alpha': 0.3
    })


def grafico_disparidades_raciais(dados, salvar=None):
    """
    Cria visualização das disparidades raciais nos escores COMPAS.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS
    salvar : str, opcional
        Caminho para salvar o gráfico
    
    Retorna:
    --------
    matplotlib.figure.Figure
        Figura com os gráficos
    """
    
    configurar_estilo_grafico()
    
    # Filtrando para grupos principais
    dados_principais = dados[dados['race'].isin(['African-American', 'Caucasian'])]
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Disparidades Raciais no Algoritmo COMPAS\nCondado de Broward, FL (2013-2014)', 
                 fontsize=20, fontweight='bold', y=0.95)
    
    # Gráfico 1: Distribuição de escores categóricos
    score_por_raca = pd.crosstab(dados_principais['race'], dados_principais['score_text'], 
                                normalize='index') * 100
    
    ax1 = axes[0, 0]
    score_por_raca.plot(kind='bar', ax=ax1, 
                       color=[CORES['baixo'], CORES['medio'], CORES['alto']], 
                       width=0.7)
    ax1.set_title('Classificação de Risco por Raça', fontweight='bold')
    ax1.set_xlabel('Raça')
    ax1.set_ylabel('Percentual (%)')
    ax1.legend(title='Classificação COMPAS', bbox_to_anchor=(1.05, 1), loc='upper left')
    ax1.tick_params(axis='x', rotation=45)
    
    # Adicionando anotações com as diferenças
    alto_afro = score_por_raca.loc['African-American', 'High']
    alto_branco = score_por_raca.loc['Caucasian', 'High']
    diferenca = alto_afro - alto_branco
    
    ax1.annotate(f'Diferença: +{diferenca:.1f} p.p.', 
                xy=(0.5, max(alto_afro, alto_branco) + 5),
                ha='center', fontweight='bold', color='red', fontsize=12)
    
    # Gráfico 2: Histograma de escores decis
    ax2 = axes[0, 1]
    dados_afro = dados_principais[dados_principais['race'] == 'African-American']['decile_score']
    dados_branco = dados_principais[dados_principais['race'] == 'Caucasian']['decile_score']
    
    ax2.hist([dados_afro, dados_branco], bins=range(1, 12), alpha=0.7, 
            label=['Afro-americanos', 'Brancos'], 
            color=[CORES['afroamericano'], CORES['branco']], density=True)
    ax2.set_title('Distribuição dos Escores Decis', fontweight='bold')
    ax2.set_xlabel('Escore COMPAS (1-10)')
    ax2.set_ylabel('Densidade')
    ax2.legend()
    ax2.set_xticks(range(1, 11))
    
    # Gráfico 3: Taxa de reincidência por escore
    ax3 = axes[1, 0]
    
    recid_por_score_raca = dados_principais.groupby(['race', 'score_text'])['two_year_recid'].mean() * 100
    recid_por_score_raca = recid_por_score_raca.unstack(level=0)
    
    recid_por_score_raca.plot(kind='bar', ax=ax3, 
                             color=[CORES['afroamericano'], CORES['branco']], width=0.7)
    ax3.set_title('Taxa de Reincidência Real por Classificação', fontweight='bold')
    ax3.set_xlabel('Classificação COMPAS')
    ax3.set_ylabel('Taxa de Reincidência (%)')
    ax3.legend(title='Raça')
    ax3.tick_params(axis='x', rotation=0)
    
    # Gráfico 4: Matriz de confusão visual
    ax4 = axes[1, 1]
    
    # Calculando métricas de confusão
    def calcular_metricas_grupo(dados_grupo):
        alto_risco = dados_grupo['score_text'] == 'High'
        reincidiu = dados_grupo['two_year_recid'] == 1
        
        tp = (alto_risco & reincidiu).sum()
        tn = (~alto_risco & ~reincidiu).sum()
        fp = (alto_risco & ~reincidiu).sum()
        fn = (~alto_risco & reincidiu).sum()
        
        total = len(dados_grupo)
        return {
            'tp_rate': tp/total*100,
            'tn_rate': tn/total*100, 
            'fp_rate': fp/total*100,
            'fn_rate': fn/total*100
        }
    
    metricas_afro = calcular_metricas_grupo(dados_principais[dados_principais['race'] == 'African-American'])
    metricas_branco = calcular_metricas_grupo(dados_principais[dados_principais['race'] == 'Caucasian'])
    
    # Criando gráfico de barras para falsos positivos/negativos
    categorias = ['Falsos Positivos', 'Falsos Negativos']
    afro_valores = [metricas_afro['fp_rate'], metricas_afro['fn_rate']]
    branco_valores = [metricas_branco['fp_rate'], metricas_branco['fn_rate']]
    
    x = np.arange(len(categorias))
    width = 0.35
    
    ax4.bar(x - width/2, afro_valores, width, label='Afro-americanos', 
           color=CORES['afroamericano'], alpha=0.8)
    ax4.bar(x + width/2, branco_valores, width, label='Brancos', 
           color=CORES['branco'], alpha=0.8)
    
    ax4.set_title('Taxas de Erro por Grupo Racial', fontweight='bold')
    ax4.set_ylabel('Taxa (%)')
    ax4.set_xticks(x)
    ax4.set_xticklabels(categorias)
    ax4.legend()
    
    # Adicionando anotações com as razões
    fp_ratio = metricas_afro['fp_rate'] / metricas_branco['fp_rate']
    fn_ratio = metricas_branco['fn_rate'] / metricas_afro['fn_rate']
    
    ax4.annotate(f'{fp_ratio:.1f}x', xy=(0, max(afro_valores[0], branco_valores[0]) + 1),
                ha='center', fontweight='bold', color='red')
    ax4.annotate(f'{fn_ratio:.1f}x', xy=(1, max(afro_valores[1], branco_valores[1]) + 1),
                ha='center', fontweight='bold', color='red')
    
    plt.tight_layout()
    
    # Adicionando nota de rodapé
    fig.text(0.5, 0.02, 
             'Fonte: ProPublica (2016) | Análise: NC104 - Prof. Eduardo Moura\n'
             'Falsos Positivos: Alto risco, mas não reincidiu | Falsos Negativos: Baixo risco, mas reincidiu',
             ha='center', fontsize=10, style='italic')
    
    if salvar:
        plt.savefig(salvar, dpi=300, bbox_inches='tight')
        print(f"📊 Gráfico salvo em: {salvar}")
    
    return fig


def grafico_timeline_impacto(dados, salvar=None):
    """
    Cria visualização do impacto temporal das classificações COMPAS.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS
    salvar : str, opcional
        Caminho para salvar o gráfico
    """
    
    configurar_estilo_grafico()
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Convertendo datas
    dados_temp = dados.copy()
    dados_temp['c_jail_in'] = pd.to_datetime(dados_temp['c_jail_in'])
    dados_temp['c_jail_out'] = pd.to_datetime(dados_temp['c_jail_out'])
    
    # Agrupando por mês
    dados_temp['mes_prisao'] = dados_temp['c_jail_in'].dt.to_period('M')
    
    # Calculando médias mensais por raça
    timeline_data = dados_temp.groupby(['mes_prisao', 'race'])['decile_score'].mean().unstack(fill_value=0)
    
    # Plotando apenas grupos principais
    if 'African-American' in timeline_data.columns:
        ax.plot(timeline_data.index.astype(str), timeline_data['African-American'], 
               color=CORES['afroamericano'], linewidth=3, label='Afro-americanos', marker='o')
    
    if 'Caucasian' in timeline_data.columns:
        ax.plot(timeline_data.index.astype(str), timeline_data['Caucasian'], 
               color=CORES['branco'], linewidth=3, label='Brancos', marker='s')
    
    ax.set_title('Evolução Temporal dos Escores COMPAS por Raça\n'
                'Condado de Broward, FL (2013-2014)', fontweight='bold', fontsize=16)
    ax.set_xlabel('Período', fontsize=14)
    ax.set_ylabel('Escore Médio COMPAS', fontsize=14)
    ax.legend(fontsize=12)
    ax.grid(True, alpha=0.3)
    
    # Rotacionando labels do eixo x
    plt.xticks(rotation=45)
    
    # Adicionando linha de referência
    ax.axhline(y=dados['decile_score'].mean(), color='gray', linestyle='--', alpha=0.7, 
              label=f'Média Geral ({dados["decile_score"].mean():.1f})')
    
    plt.tight_layout()
    
    if salvar:
        plt.savefig(salvar, dpi=300, bbox_inches='tight')
        print(f"📈 Timeline salva em: {salvar}")
    
    return fig


def heatmap_correlacoes_critico(dados, salvar=None):
    """
    Cria heatmap de correlações com interpretação crítica.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS
    salvar : str, opcional
        Caminho para salvar o gráfico
    """
    
    configurar_estilo_grafico()
    
    # Selecionando variáveis numéricas relevantes
    vars_numericas = ['age', 'priors_count', 'decile_score', 'two_year_recid', 'tempo_prisao']
    dados_corr = dados[vars_numericas].copy()
    
    # Calculando matriz de correlação
    matriz_corr = dados_corr.corr()
    
    # Criando heatmap
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Máscara para triângulo superior
    mask = np.triu(np.ones_like(matriz_corr, dtype=bool))
    
    heatmap = sns.heatmap(matriz_corr, mask=mask, annot=True, cmap='RdBu_r', center=0,
                         square=True, fmt='.3f', cbar_kws={"shrink": .8}, ax=ax)
    
    ax.set_title('Matriz de Correlações - Variáveis COMPAS\n'
                'Perspectiva Crítica sobre Interdependências', fontweight='bold', fontsize=16)
    
    # Renomeando labels para português
    labels_pt = {
        'age': 'Idade',
        'priors_count': 'Prisões Anteriores',
        'decile_score': 'Escore COMPAS',
        'two_year_recid': 'Reincidência',
        'tempo_prisao': 'Tempo na Prisão'
    }
    
    ax.set_xticklabels([labels_pt.get(label.get_text(), label.get_text()) 
                       for label in ax.get_xticklabels()])
    ax.set_yticklabels([labels_pt.get(label.get_text(), label.get_text()) 
                       for label in ax.get_yticklabels()])
    
    # Adicionando interpretações críticas
    interpretacoes = [
        "Correlação Escore-Idade: Jovens penalizados?",
        "Prisões Anteriores-Escore: Ciclo de criminalização?", 
        "Tempo Prisão-Escore: Punição desproporcional?"
    ]
    
    for i, texto in enumerate(interpretacoes):
        fig.text(0.02, 0.15 - i*0.03, f"• {texto}", fontsize=10, 
                style='italic', color='darkred')
    
    plt.tight_layout()
    
    if salvar:
        plt.savefig(salvar, dpi=300, bbox_inches='tight')
        print(f"🔥 Heatmap salvo em: {salvar}")
    
    return fig


def dashboard_metricas_fairness(dados, salvar=None):
    """
    Cria dashboard completo com métricas de equidade algorítmica.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS
    salvar : str, opcional
        Caminho para salvar o gráfico
    """
    
    configurar_estilo_grafico()
    
    fig = plt.figure(figsize=(20, 12))
    
    # Layout em grid
    gs = fig.add_gridspec(3, 4, hspace=0.3, wspace=0.3)
    
    # Título principal
    fig.suptitle('Dashboard de Equidade Algorítmica - COMPAS\n'
                'Análise Multidimensional de Viés Racial', 
                fontsize=24, fontweight='bold', y=0.95)
    
    # Filtrando dados principais
    dados_principais = dados[dados['race'].isin(['African-American', 'Caucasian'])]
    
    # Gráfico 1: Paridade Demográfica
    ax1 = fig.add_subplot(gs[0, 0])
    
    taxa_alto_risco = dados_principais.groupby('race')['score_text'].apply(
        lambda x: (x == 'High').mean() * 100
    )
    
    bars1 = ax1.bar(taxa_alto_risco.index, taxa_alto_risco.values, 
                   color=[CORES['afroamericano'], CORES['branco']], alpha=0.8)
    ax1.set_title('Paridade Demográfica\n(Taxa Alto Risco)', fontweight='bold')
    ax1.set_ylabel('Percentual (%)')
    ax1.tick_params(axis='x', rotation=45)
    
    # Adicionando valores nas barras
    for bar, valor in zip(bars1, taxa_alto_risco.values):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{valor:.1f}%', ha='center', fontweight='bold')
    
    # Gráfico 2: Igualdade de Oportunidades
    ax2 = fig.add_subplot(gs[0, 1])
    
    # Taxa de verdadeiros positivos por grupo
    def calcular_tpr(grupo_dados):
        alto_risco = grupo_dados['score_text'] == 'High'
        reincidiu = grupo_dados['two_year_recid'] == 1
        tp = (alto_risco & reincidiu).sum()
        p = reincidiu.sum()
        return tp / p * 100 if p > 0 else 0
    
    tpr_por_raca = dados_principais.groupby('race').apply(calcular_tpr)
    
    bars2 = ax2.bar(tpr_por_raca.index, tpr_por_raca.values,
                   color=[CORES['afroamericano'], CORES['branco']], alpha=0.8)
    ax2.set_title('Igualdade de Oportunidades\n(Taxa Verdadeiros Positivos)', fontweight='bold')
    ax2.set_ylabel('Percentual (%)')
    ax2.tick_params(axis='x', rotation=45)
    
    for bar, valor in zip(bars2, tpr_por_raca.values):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{valor:.1f}%', ha='center', fontweight='bold')
    
    # Gráfico 3: Calibração
    ax3 = fig.add_subplot(gs[0, 2])
    
    # Taxa de reincidência por escore para cada grupo
    calibracao_data = dados_principais.groupby(['race', 'decile_score'])['two_year_recid'].mean() * 100
    calibracao_data = calibracao_data.unstack(level=0, fill_value=0)
    
    if 'African-American' in calibracao_data.columns:
        ax3.plot(calibracao_data.index, calibracao_data['African-American'], 
                'o-', color=CORES['afroamericano'], linewidth=2, label='Afro-americanos')
    if 'Caucasian' in calibracao_data.columns:
        ax3.plot(calibracao_data.index, calibracao_data['Caucasian'], 
                's-', color=CORES['branco'], linewidth=2, label='Brancos')
    
    ax3.set_title('Calibração\n(Reincidência por Escore)', fontweight='bold')
    ax3.set_xlabel('Escore COMPAS')
    ax3.set_ylabel('Taxa Reincidência (%)')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # Gráfico 4: Odds Ratios
    ax4 = fig.add_subplot(gs[0, 3])
    
    # Calculando odds ratios para diferentes métricas
    metricas_odds = []
    labels_odds = []
    
    # OR para classificação alto risco
    alto_afro = (dados_principais[dados_principais['race'] == 'African-American']['score_text'] == 'High').mean()
    alto_branco = (dados_principais[dados_principais['race'] == 'Caucasian']['score_text'] == 'High').mean()
    or_alto = (alto_afro / (1-alto_afro)) / (alto_branco / (1-alto_branco))
    metricas_odds.append(or_alto)
    labels_odds.append('Alto Risco')
    
    # OR para reincidência
    recid_afro = dados_principais[dados_principais['race'] == 'African-American']['two_year_recid'].mean()
    recid_branco = dados_principais[dados_principais['race'] == 'Caucasian']['two_year_recid'].mean()
    or_recid = (recid_afro / (1-recid_afro)) / (recid_branco / (1-recid_branco))
    metricas_odds.append(or_recid)
    labels_odds.append('Reincidência')
    
    bars4 = ax4.barh(labels_odds, metricas_odds, color=['red', 'blue'], alpha=0.7)
    ax4.axvline(x=1, color='black', linestyle='--', alpha=0.7, label='Sem Disparidade')
    ax4.set_title('Odds Ratios\n(Afro-americanos vs Brancos)', fontweight='bold')
    ax4.set_xlabel('Odds Ratio')
    ax4.legend()
    
    for bar, valor in zip(bars4, metricas_odds):
        ax4.text(valor + 0.05, bar.get_y() + bar.get_height()/2, 
                f'{valor:.2f}', va='center', fontweight='bold')
    
    # Seção inferior: Gráficos mais detalhados
    
    # Gráfico 5: Distribuição de escores (grande)
    ax5 = fig.add_subplot(gs[1, :2])
    
    for i, (raca, cor) in enumerate([('African-American', CORES['afroamericano']), 
                                   ('Caucasian', CORES['branco'])]):
        dados_raca = dados_principais[dados_principais['race'] == raca]['decile_score']
        ax5.hist(dados_raca, bins=range(1, 12), alpha=0.6, label=raca, color=cor, 
                density=True, edgecolor='black', linewidth=0.5)
    
    ax5.set_title('Distribuição Detalhada dos Escores COMPAS', fontweight='bold', fontsize=14)
    ax5.set_xlabel('Escore COMPAS (1-10)')
    ax5.set_ylabel('Densidade')
    ax5.legend()
    ax5.set_xticks(range(1, 11))
    ax5.grid(True, alpha=0.3)
    
    # Gráfico 6: Matriz de Confusão Visual
    ax6 = fig.add_subplot(gs[1, 2:])
    
    # Calculando matriz de confusão para cada grupo
    def matriz_confusao_grupo(dados_grupo):
        alto_risco = dados_grupo['score_text'] == 'High'
        reincidiu = dados_grupo['two_year_recid'] == 1
        
        tp = (alto_risco & reincidiu).sum()
        tn = (~alto_risco & ~reincidiu).sum()
        fp = (alto_risco & ~reincidiu).sum()
        fn = (~alto_risco & reincidiu).sum()
        
        total = len(dados_grupo)
        return np.array([[tn/total*100, fp/total*100], [fn/total*100, tp/total*100]])
    
    matriz_afro = matriz_confusao_grupo(dados_principais[dados_principais['race'] == 'African-American'])
    matriz_branco = matriz_confusao_grupo(dados_principais[dados_principais['race'] == 'Caucasian'])
    
    # Plotando lado a lado
    im1 = ax6.imshow(matriz_afro, cmap='Reds', alpha=0.7, extent=[0, 1, 0, 1])
    im2 = ax6.imshow(matriz_branco, cmap='Blues', alpha=0.7, extent=[1.1, 2.1, 0, 1])
    
    # Adicionando textos
    labels_matriz = [['TN', 'FP'], ['FN', 'TP']]
    for i in range(2):
        for j in range(2):
            ax6.text(j+0.5, 0.5-i+0.5, f'{labels_matriz[i][j]}\n{matriz_afro[i,j]:.1f}%', 
                    ha='center', va='center', fontweight='bold', fontsize=10)
            ax6.text(j+1.6, 0.5-i+0.5, f'{labels_matriz[i][j]}\n{matriz_branco[i,j]:.1f}%', 
                    ha='center', va='center', fontweight='bold', fontsize=10)
    
    ax6.set_title('Matrizes de Confusão por Grupo Racial', fontweight='bold')
    ax6.set_xlim(-0.1, 2.2)
    ax6.set_ylim(-0.1, 1.1)
    ax6.set_xticks([0.5, 1.6])
    ax6.set_xticklabels(['Afro-americanos', 'Brancos'])
    ax6.set_yticks([])
    
    # Seção inferior: Resumo executivo
    ax7 = fig.add_subplot(gs[2, :])
    ax7.axis('off')
    
    # Calculando estatísticas resumo
    disparidade_alto = alto_afro - alto_branco
    razao_fp = (matriz_afro[0,1] / matriz_branco[0,1]) if matriz_branco[0,1] > 0 else float('inf')
    razao_fn = (matriz_branco[1,0] / matriz_afro[1,0]) if matriz_afro[1,0] > 0 else float('inf')
    
    resumo_texto = f"""
RESUMO EXECUTIVO - ANÁLISE DE EQUIDADE ALGORÍTMICA

• DISPARIDADE DEMOGRÁFICA: Réus afro-americanos têm {disparidade_alto:.1f} pontos percentuais a mais de chance de serem 
  classificados como "alto risco" comparado a réus brancos.

• FALSOS POSITIVOS: Afro-americanos têm {razao_fp:.1f}x mais probabilidade de serem incorretamente classificados como 
  alto risco (não reincidiram, mas receberam escore alto).

• FALSOS NEGATIVOS: Brancos têm {razao_fn:.1f}x mais probabilidade de serem incorretamente classificados como baixo 
  risco (reincidiram, mas receberam escore baixo).

• IMPLICAÇÃO PRÁTICA: O algoritmo COMPAS perpetua disparidades raciais históricas do sistema de justiça criminal,
  resultando em encarceramento desproporcional de afro-americanos e tratamento mais leniente para brancos.

• CONCLUSÃO CRÍTICA: Estes padrões demonstram que "objetividade algorítmica" pode mascarar e amplificar injustiças
  sociais, transformando discriminação histórica em aparente neutralidade matemática.
    """
    
    ax7.text(0.05, 0.95, resumo_texto, transform=ax7.transAxes, fontsize=12,
            verticalalignment='top', bbox=dict(boxstyle="round,pad=0.5", facecolor="lightgray", alpha=0.8))
    
    # Rodapé
    fig.text(0.5, 0.01, 
             'Fonte: ProPublica (2016) - Machine Bias Investigation | Análise: NC104 - Prof. Eduardo Moura\n'
             'Dashboard criado para fins educacionais - Disciplina: Introdução à Ciência dos Dados e à Informação',
             ha='center', fontsize=10, style='italic')
    
    if salvar:
        plt.savefig(salvar, dpi=300, bbox_inches='tight')
        print(f"📊 Dashboard salvo em: {salvar}")
    
    return fig


def grafico_impacto_social(dados, salvar=None):
    """
    Visualização do impacto social das classificações COMPAS.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS
    salvar : str, opcional
        Caminho para salvar o gráfico
    """
    
    configurar_estilo_grafico()
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Impacto Social das Classificações COMPAS\n'
                'Consequências Humanas dos Algoritmos', fontsize=18, fontweight='bold')
    
    # Dados principais
    dados_principais = dados[dados['race'].isin(['African-American', 'Caucasian'])]
    
    # Gráfico 1: Tempo médio na prisão por classificação e raça
    ax1 = axes[0, 0]
    tempo_prisao = dados_principais.groupby(['race', 'score_text'])['tempo_prisao'].mean()
    tempo_prisao = tempo_prisao.unstack(level=1)
    
    tempo_prisao.plot(kind='bar', ax=ax1, color=[CORES['baixo'], CORES['medio'], CORES['alto']])
    ax1.set_title('Tempo Médio na Prisão\npor Classificação e Raça', fontweight='bold')
    ax1.set_ylabel('Dias na Prisão')
    ax1.legend(title='Classificação COMPAS')
    ax1.tick_params(axis='x', rotation=45)
    
    # Gráfico 2: Distribuição de idades por classificação
    ax2 = axes[0, 1]
    
    for score, cor in zip(['Low', 'Medium', 'High'], [CORES['baixo'], CORES['medio'], CORES['alto']]):
        idades = dados_principais[dados_principais['score_text'] == score]['age']
        ax2.hist(idades, bins=15, alpha=0.6, label=score, color=cor, density=True)
    
    ax2.set_title('Distribuição de Idades\npor Classificação de Risco', fontweight='bold')
    ax2.set_xlabel('Idade')
    ax2.set_ylabel('Densidade')
    ax2.legend()
    
    # Gráfico 3: Histórico criminal por raça
    ax3 = axes[1, 0]
    
    hist_criminal = dados_principais.groupby(['race', 'priors_count']).size().unstack(level=0, fill_value=0)
    hist_criminal = hist_criminal.div(hist_criminal.sum()) * 100  # Percentuais
    
    hist_criminal.plot(kind='bar', ax=ax3, color=[CORES['afroamericano'], CORES['branco']])
    ax3.set_title('Distribuição do Histórico Criminal\npor Raça', fontweight='bold')
    ax3.set_xlabel('Número de Prisões Anteriores')
    ax3.set_ylabel('Percentual (%)')
    ax3.legend(title='Raça')
    ax3.tick_params(axis='x', rotation=0)
    
    # Gráfico 4: "Custo humano" - pessoas afetadas por falsos positivos
    ax4 = axes[1, 1]
    
    # Calculando números absolutos de falsos positivos
    def contar_fp(dados_grupo):
        alto_risco = dados_grupo['score_text'] == 'High'
        nao_reincidiu = dados_grupo['two_year_recid'] == 0
        return (alto_risco & nao_reincidiu).sum()
    
    fp_por_raca = dados_principais.groupby('race').apply(contar_fp)
    
    # Criando gráfico de pessoas (usando símbolos)
    y_pos = [0, 1]
    colors = [CORES['afroamericano'], CORES['branco']]
    
    bars = ax4.barh(y_pos, fp_por_raca.values, color=colors, alpha=0.8)
    ax4.set_yticks(y_pos)
    ax4.set_yticklabels(fp_por_raca.index)
    ax4.set_xlabel('Número de Pessoas')
    ax4.set_title('Pessoas Prejudicadas por\nFalsos Positivos', fontweight='bold')
    
    # Adicionando números nas barras
    for i, (bar, valor) in enumerate(zip(bars, fp_por_raca.values)):
        ax4.text(valor + 20, bar.get_y() + bar.get_height()/2, 
                f'{valor:,} pessoas', va='center', fontweight='bold')
    
    # Adicionando texto explicativo
    diferenca_fp = fp_por_raca['African-American'] - fp_por_raca['Caucasian']
    ax4.text(0.02, 0.98, 
            f'Diferença: {diferenca_fp:,} pessoas\n'
            f'afro-americanas a mais\nincorretamente classificadas\ncomo alto risco',
            transform=ax4.transAxes, fontsize=10, fontweight='bold',
            bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7),
            verticalalignment='top')
    
    plt.tight_layout()
    
    # Adicionando reflexão crítica
    fig.text(0.5, 0.02, 
             'Reflexão: Cada barra representa vidas humanas reais afetadas por viés algorítmico.\n'
             'Por trás de cada estatística há pessoas, famílias e comunidades impactadas pela injustiça sistêmica.',
             ha='center', fontsize=11, style='italic', color='darkred',
             bbox=dict(boxstyle="round,pad=0.5", facecolor="lightyellow", alpha=0.8))
    
    if salvar:
        plt.savefig(salvar, dpi=300, bbox_inches='tight')
        print(f"👥 Gráfico de impacto social salvo em: {salvar}")
    
    return fig


# Exemplo de uso
if __name__ == "__main__":
    print("🎨 Módulo de Visualizações COMPAS Carregado!")
    print("📊 Funções disponíveis:")
    print("  • grafico_disparidades_raciais()")
    print("  • grafico_timeline_impacto()")
    print("  • heatmap_correlacoes_critico()")
    print("  • dashboard_metricas_fairness()")
    print("  • grafico_impacto_social()")
    print("\n💡 Use help(nome_da_funcao) para documentação detalhada")
