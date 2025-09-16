"""
Utilitários para Análise COMPAS - NC104
Disciplina: Introdução à Ciência dos Dados e à Informação
Professor: Dr. Eduardo Moura

Este módulo contém funções auxiliares para análise dos dados COMPAS,
desenvolvidas com perspectiva crítica e educacional.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import chi2_contingency
import warnings

warnings.filterwarnings('ignore')


def carregar_dados_limpos(caminho_arquivo='../dados/compas-scores-two-years.csv'):
    """
    Carrega e aplica filtros de qualidade aos dados COMPAS seguindo
    a metodologia da ProPublica.
    
    Parâmetros:
    -----------
    caminho_arquivo : str
        Caminho para o arquivo CSV dos dados COMPAS
    
    Retorna:
    --------
    pandas.DataFrame
        DataFrame com dados filtrados e limpos
    
    Exemplo:
    --------
    >>> dados = carregar_dados_limpos()
    >>> print(f"Dataset limpo: {dados.shape[0]} observações")
    """
    
    print("🔄 Carregando dados COMPAS...")
    dados_brutos = pd.read_csv(caminho_arquivo)
    print(f"📊 Dados brutos: {dados_brutos.shape[0]:,} observações")
    
    # Selecionando colunas de interesse
    colunas_interesse = [
        'age', 'c_charge_degree', 'race', 'age_cat', 'score_text', 'sex', 
        'priors_count', 'days_b_screening_arrest', 'decile_score', 'is_recid', 
        'two_year_recid', 'c_jail_in', 'c_jail_out'
    ]
    
    dados = dados_brutos[colunas_interesse].copy()
    
    # Aplicando filtros de qualidade
    print("🧹 Aplicando filtros de qualidade...")
    
    # Filtros sequenciais
    filtros = {
        'temporal': (dados['days_b_screening_arrest'] <= 30) & (dados['days_b_screening_arrest'] >= -30),
        'recid_valido': dados['is_recid'] != -1,
        'crime_relevante': dados['c_charge_degree'] != 'O',
        'score_valido': dados['score_text'] != 'N/A'
    }
    
    # Aplicando filtros e reportando
    dados_limpos = dados.copy()
    for nome, filtro in filtros.items():
        dados_limpos = dados_limpos[filtro]
        print(f"  • Após filtro {nome}: {dados_limpos.shape[0]:,} casos")
    
    # Criando variáveis derivadas úteis
    dados_limpos['c_jail_in'] = pd.to_datetime(dados_limpos['c_jail_in'])
    dados_limpos['c_jail_out'] = pd.to_datetime(dados_limpos['c_jail_out'])
    dados_limpos['tempo_prisao'] = (dados_limpos['c_jail_out'] - dados_limpos['c_jail_in']).dt.days
    
    print(f"✅ Dataset final: {dados_limpos.shape[0]:,} observações válidas")
    print(f"📉 Redução: {(1 - dados_limpos.shape[0]/dados_brutos.shape[0]):.1%}")
    
    return dados_limpos


def estatisticas_por_grupo(dados, variavel_grupo='race', variavel_analise='decile_score'):
    """
    Calcula estatísticas descritivas por grupo demográfico.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS
    variavel_grupo : str
        Nome da variável para agrupamento (default: 'race')
    variavel_analise : str
        Nome da variável para análise (default: 'decile_score')
    
    Retorna:
    --------
    pandas.DataFrame
        Estatísticas descritivas por grupo
    """
    
    stats_grupo = dados.groupby(variavel_grupo)[variavel_analise].agg([
        'count', 'mean', 'median', 'std', 'min', 'max'
    ]).round(2)
    
    stats_grupo.columns = ['N', 'Média', 'Mediana', 'Desvio Padrão', 'Mínimo', 'Máximo']
    
    return stats_grupo


def tabela_contingencia_critica(dados, var1='race', var2='score_text', 
                               grupos_foco=['African-American', 'Caucasian']):
    """
    Cria tabela de contingência focando em disparidades raciais.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS
    var1, var2 : str
        Variáveis para análise cruzada
    grupos_foco : list
        Grupos demográficos para destacar
    
    Retorna:
    --------
    dict
        Dicionário com tabelas e estatísticas de teste
    """
    
    # Filtrando para grupos de interesse
    dados_foco = dados[dados[var1].isin(grupos_foco)]
    
    # Tabela de contingência
    tabela_abs = pd.crosstab(dados_foco[var1], dados_foco[var2])
    tabela_pct = pd.crosstab(dados_foco[var1], dados_foco[var2], normalize='index') * 100
    
    # Teste qui-quadrado
    chi2, p_valor, _, _ = chi2_contingency(tabela_abs)
    
    # Calculando disparidades específicas
    if 'High' in tabela_pct.columns:
        disparidade_alto = tabela_pct.loc['African-American', 'High'] - tabela_pct.loc['Caucasian', 'High']
    else:
        disparidade_alto = None
        
    if 'Low' in tabela_pct.columns:
        disparidade_baixo = tabela_pct.loc['Caucasian', 'Low'] - tabela_pct.loc['African-American', 'Low']
    else:
        disparidade_baixo = None
    
    return {
        'tabela_absoluta': tabela_abs,
        'tabela_percentual': tabela_pct.round(1),
        'chi2': chi2,
        'p_valor': p_valor,
        'disparidade_alto_risco': disparidade_alto,
        'disparidade_baixo_risco': disparidade_baixo
    }


def calcular_metricas_fairness(dados, grupo_protegido='African-American', 
                              grupo_referencia='Caucasian'):
    """
    Calcula métricas de equidade algorítmica para os grupos especificados.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS
    grupo_protegido : str
        Grupo minoritário para análise
    grupo_referencia : str
        Grupo majoritário para comparação
    
    Retorna:
    --------
    dict
        Dicionário com métricas de fairness
    """
    
    # Filtrando dados
    dados_protegido = dados[dados['race'] == grupo_protegido]
    dados_referencia = dados[dados['race'] == grupo_referencia]
    
    # Criando variável binária para "alto risco"
    dados_protegido_bin = dados_protegido.copy()
    dados_referencia_bin = dados_referencia.copy()
    
    dados_protegido_bin['alto_risco'] = (dados_protegido_bin['score_text'] == 'High').astype(int)
    dados_referencia_bin['alto_risco'] = (dados_referencia_bin['score_text'] == 'High').astype(int)
    
    # Calculando métricas
    metricas = {}
    
    # Taxa de classificação como alto risco
    metricas['taxa_alto_risco_protegido'] = dados_protegido_bin['alto_risco'].mean()
    metricas['taxa_alto_risco_referencia'] = dados_referencia_bin['alto_risco'].mean()
    
    # Paridade demográfica (diferença nas taxas)
    metricas['disparidade_demografica'] = (
        metricas['taxa_alto_risco_protegido'] - metricas['taxa_alto_risco_referencia']
    )
    
    # Taxa de reincidência por grupo
    metricas['taxa_recid_protegido'] = dados_protegido['two_year_recid'].mean()
    metricas['taxa_recid_referencia'] = dados_referencia['two_year_recid'].mean()
    
    # Calculando falsos positivos e negativos para cada grupo
    for nome, dados_grupo in [('protegido', dados_protegido_bin), ('referencia', dados_referencia_bin)]:
        
        # Matriz de confusão
        tp = ((dados_grupo['alto_risco'] == 1) & (dados_grupo['two_year_recid'] == 1)).sum()
        tn = ((dados_grupo['alto_risco'] == 0) & (dados_grupo['two_year_recid'] == 0)).sum()
        fp = ((dados_grupo['alto_risco'] == 1) & (dados_grupo['two_year_recid'] == 0)).sum()
        fn = ((dados_grupo['alto_risco'] == 0) & (dados_grupo['two_year_recid'] == 1)).sum()
        
        # Métricas de performance
        metricas[f'fpr_{nome}'] = fp / (fp + tn) if (fp + tn) > 0 else 0  # Taxa de falsos positivos
        metricas[f'fnr_{nome}'] = fn / (fn + tp) if (fn + tp) > 0 else 0  # Taxa de falsos negativos
        metricas[f'precisao_{nome}'] = tp / (tp + fp) if (tp + fp) > 0 else 0
        metricas[f'recall_{nome}'] = tp / (tp + fn) if (tp + fn) > 0 else 0
    
    # Disparidades em falsos positivos e negativos
    metricas['disparidade_fpr'] = metricas['fpr_protegido'] - metricas['fpr_referencia']
    metricas['disparidade_fnr'] = metricas['fnr_protegido'] - metricas['fnr_referencia']
    
    return metricas


def relatorio_disparidades(dados, salvar_arquivo=None):
    """
    Gera relatório completo sobre disparidades raciais nos dados COMPAS.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS limpos
    salvar_arquivo : str, opcional
        Caminho para salvar o relatório
    
    Retorna:
    --------
    str
        Relatório formatado em texto
    """
    
    relatorio = []
    relatorio.append("=" * 60)
    relatorio.append("RELATÓRIO DE DISPARIDADES RACIAIS - ALGORITMO COMPAS")
    relatorio.append("=" * 60)
    relatorio.append("")
    
    # Estatísticas gerais
    total_casos = len(dados)
    taxa_recid_geral = dados['two_year_recid'].mean() * 100
    
    relatorio.append(f"📊 ESTATÍSTICAS GERAIS")
    relatorio.append(f"Total de casos analisados: {total_casos:,}")
    relatorio.append(f"Taxa geral de reincidência: {taxa_recid_geral:.1f}%")
    relatorio.append("")
    
    # Distribuição demográfica
    dist_racial = dados['race'].value_counts(normalize=True) * 100
    relatorio.append(f"👥 DISTRIBUIÇÃO RACIAL")
    for raca, pct in dist_racial.items():
        relatorio.append(f"{raca}: {pct:.1f}%")
    relatorio.append("")
    
    # Análise de disparidades
    contingencia = tabela_contingencia_critica(dados)
    metricas = calcular_metricas_fairness(dados)
    
    relatorio.append(f"🚨 PRINCIPAIS DISPARIDADES IDENTIFICADAS")
    relatorio.append("")
    
    relatorio.append(f"1. CLASSIFICAÇÃO COMO ALTO RISCO:")
    relatorio.append(f"   • Afro-americanos: {metricas['taxa_alto_risco_protegido']*100:.1f}%")
    relatorio.append(f"   • Brancos: {metricas['taxa_alto_risco_referencia']*100:.1f}%")
    relatorio.append(f"   • Disparidade: {metricas['disparidade_demografica']*100:.1f} pontos percentuais")
    relatorio.append("")
    
    relatorio.append(f"2. FALSOS POSITIVOS (Alto risco, mas não reincidiu):")
    relatorio.append(f"   • Afro-americanos: {metricas['fpr_protegido']*100:.1f}%")
    relatorio.append(f"   • Brancos: {metricas['fpr_referencia']*100:.1f}%")
    relatorio.append(f"   • Razão: {metricas['fpr_protegido']/metricas['fpr_referencia']:.2f}x mais provável")
    relatorio.append("")
    
    relatorio.append(f"3. FALSOS NEGATIVOS (Baixo risco, mas reincidiu):")
    relatorio.append(f"   • Afro-americanos: {metricas['fnr_protegido']*100:.1f}%")
    relatorio.append(f"   • Brancos: {metricas['fnr_referencia']*100:.1f}%")
    relatorio.append(f"   • Razão: {metricas['fnr_referencia']/metricas['fnr_protegido']:.2f}x mais provável")
    relatorio.append("")
    
    # Teste estatístico
    relatorio.append(f"📈 SIGNIFICÂNCIA ESTATÍSTICA")
    relatorio.append(f"Chi-quadrado: {contingencia['chi2']:.2f}")
    relatorio.append(f"p-valor: {contingencia['p_valor']:.2e}")
    significativo = "Sim" if contingencia['p_valor'] < 0.05 else "Não"
    relatorio.append(f"Estatisticamente significativo: {significativo}")
    relatorio.append("")
    
    # Interpretação crítica
    relatorio.append(f"💭 INTERPRETAÇÃO CRÍTICA")
    relatorio.append(f"Os dados revelam disparidades sistemáticas na aplicação do algoritmo COMPAS,")
    relatorio.append(f"com réus afro-americanos sendo classificados como alto risco de forma")
    relatorio.append(f"desproporcional. Essas disparidades não podem ser explicadas apenas por")
    relatorio.append(f"diferenças individuais, sugerindo a presença de viés sistêmico no algoritmo.")
    relatorio.append("")
    
    relatorio.append(f"Essas descobertas ecoam a análise original da ProPublica e demonstram como")
    relatorio.append(f"algoritmos aparentemente neutros podem perpetuar e amplificar desigualdades")
    relatorio.append(f"históricas do sistema de justiça criminal.")
    relatorio.append("")
    
    relatorio.append("=" * 60)
    
    texto_relatorio = "\n".join(relatorio)
    
    if salvar_arquivo:
        with open(salvar_arquivo, 'w', encoding='utf-8') as f:
            f.write(texto_relatorio)
        print(f"📄 Relatório salvo em: {salvar_arquivo}")
    
    return texto_relatorio


def teste_significancia_grupos(dados, variavel='decile_score', grupo1='African-American', grupo2='Caucasian'):
    """
    Realiza teste de significância entre dois grupos.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS
    variavel : str
        Variável numérica para comparação
    grupo1, grupo2 : str
        Grupos para comparação
    
    Retorna:
    --------
    dict
        Resultados do teste estatístico
    """
    
    # Extraindo dados dos grupos
    dados_grupo1 = dados[dados['race'] == grupo1][variavel].dropna()
    dados_grupo2 = dados[dados['race'] == grupo2][variavel].dropna()
    
    # Teste t de Student
    t_stat, p_valor = stats.ttest_ind(dados_grupo1, dados_grupo2)
    
    # Tamanho do efeito (Cohen's d)
    pooled_std = np.sqrt(((len(dados_grupo1) - 1) * dados_grupo1.var() + 
                         (len(dados_grupo2) - 1) * dados_grupo2.var()) / 
                        (len(dados_grupo1) + len(dados_grupo2) - 2))
    cohens_d = (dados_grupo1.mean() - dados_grupo2.mean()) / pooled_std
    
    return {
        'grupo1': grupo1,
        'grupo2': grupo2,
        'media_grupo1': dados_grupo1.mean(),
        'media_grupo2': dados_grupo2.mean(),
        'diferenca_medias': dados_grupo1.mean() - dados_grupo2.mean(),
        't_statistic': t_stat,
        'p_valor': p_valor,
        'cohens_d': cohens_d,
        'tamanho_efeito': 'pequeno' if abs(cohens_d) < 0.5 else 'médio' if abs(cohens_d) < 0.8 else 'grande'
    }


def resumo_dataset(dados):
    """
    Gera resumo executivo do dataset COMPAS.
    
    Parâmetros:
    -----------
    dados : pandas.DataFrame
        DataFrame com dados COMPAS
    
    Retorna:
    --------
    None
        Imprime resumo formatado
    """
    
    print("📊 RESUMO EXECUTIVO - DATASET COMPAS")
    print("=" * 45)
    print()
    
    # Informações básicas
    print(f"🔢 Dimensões: {dados.shape[0]:,} observações × {dados.shape[1]} variáveis")
    print(f"📅 Período: 2013-2014 (Condado de Broward, FL)")
    print()
    
    # Distribuição demográfica
    print("👥 COMPOSIÇÃO DEMOGRÁFICA:")
    for raca, count in dados['race'].value_counts().items():
        pct = count / len(dados) * 100
        print(f"   • {raca}: {count:,} ({pct:.1f}%)")
    print()
    
    # Distribuição por sexo
    print("⚥ DISTRIBUIÇÃO POR SEXO:")
    for sexo, count in dados['sex'].value_counts().items():
        pct = count / len(dados) * 100
        print(f"   • {sexo}: {count:,} ({pct:.1f}%)")
    print()
    
    # Escores COMPAS
    print("🎯 ESCORES COMPAS:")
    for score, count in dados['score_text'].value_counts().items():
        pct = count / len(dados) * 100
        print(f"   • {score} Risk: {count:,} ({pct:.1f}%)")
    print()
    
    # Reincidência
    total_recid = dados['two_year_recid'].sum()
    taxa_recid = dados['two_year_recid'].mean() * 100
    print(f"🔄 REINCIDÊNCIA:")
    print(f"   • Total de reincidentes: {total_recid:,}")
    print(f"   • Taxa de reincidência: {taxa_recid:.1f}%")
    print()
    
    # Estatísticas dos escores
    print(f"📈 ESTATÍSTICAS DOS ESCORES DECIS:")
    print(f"   • Média: {dados['decile_score'].mean():.2f}")
    print(f"   • Mediana: {dados['decile_score'].median():.1f}")
    print(f"   • Desvio padrão: {dados['decile_score'].std():.2f}")
    print(f"   • Amplitude: {dados['decile_score'].min()}-{dados['decile_score'].max()}")
    print()
    
    print("✅ Dataset pronto para análise crítica!")


# Exemplo de uso
if __name__ == "__main__":
    # Demonstração das funções
    print("🚀 Demonstração das Funções Utilitárias COMPAS")
    print("=" * 50)
    
    # Carregar dados (descomente para testar)
    # dados = carregar_dados_limpos()
    # resumo_dataset(dados)
    # relatorio = relatorio_disparidades(dados)
    # print(relatorio)
    
    print("\n✅ Módulo carregado com sucesso!")
    print("📖 Use help(nome_da_funcao) para documentação detalhada")
