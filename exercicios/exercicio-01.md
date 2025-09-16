# Exercício 01: Exploração Crítica dos Dados COMPAS

**Disciplina:** NC104 - Introdução à Ciência dos Dados e à Informação  
**Professor:** Dr. Eduardo Moura  
**Tipo:** Exercício Prático Individual  
**Prazo:** 2 semanas após a aula sobre exploração de dados

---

## 🎯 **Objetivos**

Este exercício visa desenvolver sua capacidade de:
1. **Explorar criticamente** conjuntos de dados reais
2. **Aplicar conceitos** de estatística descritiva
3. **Identificar padrões** e disparidades nos dados
4. **Articular** achados técnicos com reflexões sociais
5. **Comunicar** descobertas de forma clara e contextualizada

---

## 📋 **Instruções Gerais**

### **Formato de Entrega:**
- Notebook Jupyter (.ipynb) com código Python comentado
- Arquivo PDF com reflexões escritas (máximo 3 páginas)
- Nomeação: `NC104_Ex01_[SeuNome]_[SeuSobrenome]`

### **Critérios de Avaliação:**
- **Técnica (40%):** Correção do código e análises estatísticas
- **Crítica (30%):** Profundidade das reflexões sociais
- **Comunicação (20%):** Clareza na apresentação dos resultados
- **Criatividade (10%):** Originalidade nas análises propostas

### **Recursos Permitidos:**
- Notebooks da disciplina
- Bibliografia indicada
- Documentação das bibliotecas Python
- Discussões com colegas (mas entregas individuais)

---

## 📊 **Parte I: Análise Técnica (40 pontos)**

### **1.1 Carregamento e Limpeza (10 pontos)**

**Tarefa:** Reproduza o processo de carregamento e limpeza dos dados COMPAS seguindo os critérios da ProPublica.

**Entregáveis:**
```python
# Seu código deve incluir:
# - Carregamento dos dados brutos
# - Aplicação dos filtros de qualidade
# - Documentação de quantos casos foram excluídos em cada etapa
# - Justificativa para cada filtro aplicado
```

**Reflexão:** Escreva um parágrafo explicando **por que** cada filtro foi aplicado e quais **vieses** podem ter sido introduzidos no processo.

### **1.2 Estatística Descritiva (15 pontos)**

**Tarefa:** Calcule e interprete as seguintes estatísticas:

a) **Distribuição demográfica:**
   - Proporção por raça, sexo e faixa etária
   - Compare com dados censitários do Condado de Broward (pesquise!)

b) **Distribuição dos escores COMPAS:**
   - Médias e medianas dos escores decis por grupo demográfico
   - Proporção de cada classificação (Low/Medium/High) por grupo

c) **Taxa de reincidência:**
   - Taxa geral e por grupo demográfico
   - Tempo médio até reincidência (para quem reincidiu)

**Entregáveis:**
```python
# Tabelas resumo com:
# - Estatísticas descritivas por grupo
# - Testes de diferença entre grupos (qui-quadrado, t-test)
# - Intervalos de confiança para as proporções
```

### **1.3 Visualizações (15 pontos)**

**Tarefa:** Crie visualizações informativas e esteticamente agradáveis:

a) **Gráfico de barras:** Distribuição de escores COMPAS por raça
b) **Histograma:** Distribuição dos escores decis para afro-americanos vs. brancos
c) **Heatmap:** Correlação entre variáveis numéricas
d) **Gráfico de sua escolha:** Uma visualização criativa que revele algum padrão interessante

**Requisitos técnicos:**
- Use cores adequadas e acessíveis
- Inclua títulos, labels e legendas informativas
- Adicione anotações destacando pontos importantes
- Mantenha consistência visual entre gráficos

---

## 🤔 **Parte II: Análise Crítica (30 pontos)**

### **2.1 Contextualização Histórica (10 pontos)**

**Pergunta norteadora:** Como o contexto histórico de Broward County pode explicar os padrões observados nos dados?

**Tarefa:** Pesquise e relate:
- Demografia histórica do condado
- Políticas de policiamento e encarceramento
- Desigualdades socioeconômicas por raça
- Conecte esses fatores com os padrões nos dados COMPAS

### **2.2 Análise de Disparidades (10 pontos)**

**Pergunta norteadora:** Quais disparidades você identifica nos dados e como interpretá-las criticamente?

**Tarefa:** Analise:
- Diferenças nas taxas de classificação "Alto risco" por grupo
- Diferenças nas taxas de reincidência real por grupo
- Relação entre escores COMPAS e reincidência efetiva
- Possíveis explicações para as disparidades (evite explicações individualizantes!)

### **2.3 Reflexão Teórica (10 pontos)**

**Pergunta norteadora:** Como os conceitos teóricos da disciplina ajudam a compreender os achados?

**Tarefa:** Articule seus achados com pelo menos 3 dos seguintes conceitos:
- Governamentalidade algorítmica (Rouvroy)
- Racismo algorítmico (Benjamin)
- Construção social dos dados (Gitelman)
- Dialogismo (Bakhtin)
- Armas de destruição matemática (O'Neil)

---

## 📝 **Parte III: Comunicação (20 pontos)**

### **3.1 Relatório Executivo (15 pontos)**

**Tarefa:** Escreva um relatório de 2-3 páginas dirigido a um **gestor público** que está considerando implementar o COMPAS em sua jurisdição.

**Estrutura sugerida:**
1. **Resumo executivo** (1 parágrafo)
2. **Principais achados** (com gráficos selecionados)
3. **Riscos identificados** (foque em implicações práticas)
4. **Recomendações** (baseadas em evidências)

**Tom:** Profissional, mas acessível. Evite jargão técnico excessivo.

### **3.2 Apresentação dos Resultados (5 pontos)**

**Tarefa:** Prepare uma apresentação de 5 slides que você faria para seus colegas de classe.

**Slides sugeridos:**
1. Pergunta de pesquisa e metodologia
2. Principal achado (com visualização impactante)
3. Interpretação crítica
4. Implicações sociais
5. Próximos passos para investigação

---

## 🚀 **Parte IV: Criatividade (10 pontos)**

### **4.1 Análise Original (10 pontos)**

**Tarefa:** Proponha e execute uma análise **não coberta** nos notebooks da disciplina.

**Sugestões:**
- Análise da variável "tempo na prisão" e sua relação com escores
- Investigação de padrões por tipo de crime
- Análise da distribuição geográfica (se disponível)
- Comparação com outros algoritmos de risk assessment
- Simulação de diferentes critérios de "fairness"

**Critérios:**
- Originalidade da pergunta
- Adequação metodológica
- Relevância social dos achados
- Qualidade da interpretação

---

## 📚 **Recursos de Apoio**

### **Dados:**
- `compas-scores-two-years.csv` (principal)
- `compas-scores-two-years-violent.csv` (violência)
- Dicionário de dados disponível na pasta `dados/`

### **Bibliotecas Python Recomendadas:**
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
from scipy.stats import chi2_contingency, ttest_ind
```

### **Leituras Essenciais:**
- Angwin et al. (2016) - Machine Bias
- Larson et al. (2016) - How We Analyzed COMPAS
- Notebook 01 da disciplina

---

## ❓ **Perguntas Orientadoras**

### **Durante a Análise:**
- O que estes números **realmente** significam?
- Quais histórias estão **ocultas** nos dados?
- Quem se **beneficia** e quem é **prejudicado** por estes padrões?
- Como minha **posição social** influencia minha interpretação?

### **Durante a Escrita:**
- Estou sendo **claro** sem ser simplista?
- Estou **contextualizando** adequadamente os achados?
- Estou evitando **naturalizações** das desigualdades?
- Estou propondo **alternativas** construtivas?

---

## 🎯 **Exemplo de Boa Análise**

### **❌ Análise Problemática:**
*"Os dados mostram que afro-americanos cometem mais crimes, por isso recebem escores mais altos. O algoritmo está funcionando corretamente."*

**Problemas:**
- Naturaliza desigualdades
- Ignora vieses sistêmicos
- Confunde correlação com causalidade
- Não questiona a construção dos dados

### **✅ Análise Crítica:**
*"Os dados revelam que afro-americanos são classificados como alto risco em proporção 77% maior que brancos, mesmo controlando por variáveis relevantes. Isso sugere que o algoritmo pode estar capturando padrões de policiamento desproporcional e desigualdades históricas, transformando discriminação sistêmica em 'objetividade' matemática."*

**Qualidades:**
- Foca em disparidades, não em grupos
- Considera contexto histórico
- Questiona a neutralidade do algoritmo
- Usa linguagem precisa

---

## 📅 **Cronograma Sugerido**

### **Semana 1:**
- **Dias 1-2:** Carregamento e limpeza dos dados
- **Dias 3-4:** Estatísticas descritivas e visualizações
- **Dias 5-7:** Pesquisa de contexto histórico

### **Semana 2:**
- **Dias 1-3:** Análise crítica e reflexão teórica
- **Dias 4-5:** Redação do relatório
- **Dias 6-7:** Revisão e finalização

---

## 🤝 **Colaboração e Integridade**

### **Permitido:**
- Discutir ideias gerais com colegas
- Compartilhar dúvidas técnicas sobre Python
- Usar recursos online para aprender métodos

### **Não Permitido:**
- Copiar código ou texto de colegas
- Compartilhar arquivos de análise
- Usar IA generativa para escrever interpretações

### **Em Caso de Dúvidas:**
- Consulte o professor durante atendimento
- Use o fórum da disciplina para dúvidas técnicas
- Procure a monitoria para apoio metodológico

---

## 🏆 **Critérios de Excelência**

### **Para Nota Máxima, Seu Trabalho Deve:**
- Demonstrar domínio técnico das ferramentas
- Apresentar interpretações originais e bem fundamentadas
- Conectar achados empíricos com teoria social crítica
- Comunicar resultados de forma clara e engajada
- Mostrar consciência das limitações e implicações éticas
- Propor caminhos construtivos para questões identificadas

---

*"A análise de dados é um ato político. Nossa responsabilidade como cientistas sociais é usar essa ferramenta para revelar injustiças, não para legitimá-las."*

**— Prof. Eduardo Moura**

---

**Boa sorte e bom trabalho!**

*Lembre-se: este exercício não é apenas sobre números - é sobre justiça social, ética e nossa responsabilidade como intelectuais críticos.*
