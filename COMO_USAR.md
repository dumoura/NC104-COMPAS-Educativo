# Como Usar Este Repositório Educativo

**NC104 - Introdução à Ciência dos Dados e à Informação**  
**Material Educativo: Análise Crítica do Algoritmo COMPAS**

---

## 🚀 **Início Rápido**

### **Para Estudantes:**

1. **Leia primeiro:**
   - `README.md` - Visão geral do projeto
   - `recursos/contexto-historico.md` - Contexto do caso COMPAS
   - `dados/dicionario-dados.md` - Compreenda as variáveis

2. **Siga a sequência dos notebooks:**
   - `notebooks/01-introducao-dados-compas.ipynb`
   - `notebooks/02-analise-descritiva.ipynb`
   - `notebooks/03-regressao-logistica.ipynb`

3. **Consulte materiais de apoio:**
   - `recursos/glossario.md` - Termos técnicos
   - `recursos/bibliografia.md` - Leituras complementares

### **Para Professores:**

1. **Adapte o conteúdo** para sua realidade institucional
2. **Use os exercícios** como base para avaliações
3. **Customize os notebooks** conforme necessário
4. **Explore os scripts** Python para demonstrações

---

## 📁 **Estrutura Detalhada**

```
📂 NC104-COMPAS-Educativo/
│
├── 📄 README.md                    # Apresentação principal
├── 📄 COMO_USAR.md                # Este arquivo
│
├── 📂 dados/                       # Datasets e documentação
│   ├── compas-scores-two-years.csv         # Dados principais
│   ├── compas-scores-two-years-violent.csv # Dados de violência
│   ├── cox-parsed.csv                      # Dados para análise de sobrevivência
│   └── dicionario-dados.md                 # Documentação das variáveis
│
├── 📂 notebooks/                   # Notebooks educativos
│   ├── 01-introducao-dados-compas.ipynb    # Exploração inicial
│   ├── 02-analise-descritiva.ipynb         # Estatística descritiva
│   └── 03-regressao-logistica.ipynb        # Modelagem inferencial
│
├── 📂 exercicios/                  # Atividades práticas
│   ├── exercicio-01.md                     # Exercício individual
│   └── projeto-final.md                    # Orientações do projeto
│
├── 📂 recursos/                    # Material de apoio
│   ├── contexto-historico.md               # Background do caso
│   ├── glossario.md                        # Termos técnicos
│   └── bibliografia.md                     # Leituras recomendadas
│
└── 📂 scripts/                     # Utilitários Python
    ├── utils_analise.py                    # Funções de análise
    └── visualizacoes.py                    # Funções de plotting
```

---

## 🛠️ **Configuração do Ambiente**

### **Opção 1: Google Colab (Recomendado para iniciantes)**

1. Acesse [Google Colab](https://colab.research.google.com/)
2. Faça upload dos notebooks
3. Instale dependências executando:
```python
!pip install pandas numpy matplotlib seaborn scipy scikit-learn
```

### **Opção 2: Ambiente Local**

**Pré-requisitos:**
- Python 3.8+
- Jupyter Notebook ou JupyterLab

**Instalação:**
```bash
# Clone ou baixe o repositório
git clone [URL_DO_REPOSITORIO]

# Navegue para o diretório
cd NC104-COMPAS-Educativo

# Crie ambiente virtual (recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Instale dependências
pip install pandas numpy matplotlib seaborn scipy scikit-learn jupyter
```

### **Opção 3: Anaconda**
```bash
# Crie ambiente conda
conda create -n nc104 python=3.9
conda activate nc104

# Instale pacotes
conda install pandas numpy matplotlib seaborn scipy scikit-learn jupyter
```

---

## 📚 **Guia de Uso Pedagógico**

### **Sequência Didática Recomendada (10 aulas)**

#### **Aulas 1-2: Contextualização**
- **Leitura prévia:** `recursos/contexto-historico.md`
- **Discussão:** O que são algoritmos? São neutros?
- **Atividade:** Debate sobre casos brasileiros similares

#### **Aulas 3-4: Exploração de Dados**
- **Notebook:** `01-introducao-dados-compas.ipynb`
- **Conceitos:** Limpeza de dados, estatística descritiva
- **Reflexão:** Construção social dos dados

#### **Aulas 5-6: Análise Descritiva**
- **Notebook:** `02-analise-descritiva.ipynb`
- **Conceitos:** Visualizações, correlações, disparidades
- **Atividade:** Interpretação crítica de gráficos

#### **Aulas 7-8: Modelagem Estatística**
- **Notebook:** `03-regressao-logistica.ipynb`
- **Conceitos:** Regressão logística, significância, viés
- **Discussão:** Limitações dos modelos estatísticos

#### **Aulas 9-10: Síntese Crítica**
- **Exercício:** `exercicios/exercicio-01.md`
- **Projeto:** Apresentação dos trabalhos finais
- **Avaliação:** Reflexão coletiva sobre aprendizados

### **Estratégias Pedagógicas**

#### **Abordagem Dialógica**
- **Questione constantemente:** Por que estes padrões existem?
- **Promova debate:** Diferentes interpretações dos dados
- **Conecte com realidade:** Casos brasileiros similares
- **Valorize experiências:** Vivências dos estudantes

#### **Pensamento Crítico**
- **Desnaturalize:** Dados não são neutros ou objetivos
- **Historicize:** Contexto social da produção dos dados
- **Politize:** Implicações de poder das descobertas
- **Humanize:** Pessoas reais por trás dos números

#### **Práxis Freireana**
- **Problematização:** Partir de questões reais dos estudantes
- **Investigação:** Busca coletiva de respostas
- **Tematização:** Articulação teoria-prática
- **Ação:** Propostas de transformação social

---

## 🔧 **Personalização e Adaptação**

### **Para Diferentes Contextos**

#### **Ensino Médio**
- Simplifique conceitos estatísticos
- Foque em interpretação qualitativa
- Use mais visualizações, menos código
- Conecte com questões locais

#### **Graduação**
- Aprofunde aspectos metodológicos
- Inclua mais teoria social crítica
- Desenvolva projetos originais
- Articule com outras disciplinas

#### **Pós-graduação**
- Explore limitações metodológicas
- Desenvolva pesquisas originais
- Articule com literatura internacional
- Produza conhecimento novo

### **Adaptações Técnicas**

#### **Para Diferentes Linguagens**
- **R:** Traduza notebooks para R Markdown
- **Julia:** Explore performance em grandes datasets
- **SPSS:** Use interface gráfica para iniciantes

#### **Para Diferentes Dados**
- **Brasileiros:** INFOPEN, dados do CNJ
- **Educacionais:** ENEM, Censo Escolar
- **Saúde:** DATASUS, vigilância epidemiológica
- **Urbanos:** Dados de mobilidade, segurança pública

---

## 💡 **Dicas para Professores**

### **Preparação das Aulas**

#### **Antes da Aula**
1. **Execute os notebooks** previamente
2. **Teste o ambiente** técnico
3. **Prepare questões** provocativas
4. **Revise bibliografia** indicada
5. **Conecte com atualidades**

#### **Durante a Aula**
1. **Comece com provocação:** Caso real, notícia
2. **Intercale teoria e prática:** Não apenas código
3. **Promova participação:** Perguntas abertas
4. **Sistematize aprendizados:** Sínteses coletivas
5. **Conecte com próxima aula:** Continuidade

#### **Após a Aula**
1. **Disponibilize materiais:** Notebooks executados
2. **Responda dúvidas:** Fórum ou atendimento
3. **Colete feedback:** Melhoria contínua
4. **Documente adaptações:** Para próximas turmas

### **Gestão de Turmas Grandes**
- **Grupos de trabalho:** 4-5 estudantes
- **Monitoria:** Apoio técnico especializado
- **Fóruns online:** Discussões assíncronas
- **Apresentações rotativas:** Socialização de resultados

### **Avaliação Formativa**
- **Portfólios reflexivos:** Processo de aprendizagem
- **Peer review:** Avaliação entre pares
- **Autoavaliação:** Metacognição
- **Projetos aplicados:** Relevância social

---

## 🌍 **Extensão e Impacto Social**

### **Projetos de Extensão**
- **Observatório de dados locais:** Monitoramento contínuo
- **Capacitação de movimentos sociais:** Letramento crítico
- **Assessoria técnica:** ONGs e coletivos
- **Divulgação científica:** Comunicação pública

### **Parcerias Institucionais**
- **Defensoria Pública:** Análise de dados judiciais
- **Ministério Público:** Investigações baseadas em dados
- **Movimentos sociais:** Advocacy baseado em evidências
- **Mídia alternativa:** Jornalismo de dados crítico

### **Disseminação de Resultados**
- **Repositórios abertos:** GitHub, GitLab
- **Publicações acadêmicas:** Artigos, capítulos
- **Eventos científicos:** Congressos, seminários
- **Redes sociais:** Divulgação ampla

---

## 🤝 **Contribuições e Colaboração**

### **Como Contribuir**
1. **Reporte bugs:** Issues no repositório
2. **Sugira melhorias:** Pull requests
3. **Compartilhe adaptações:** Sua versão do material
4. **Documente experiências:** Relatos de uso

### **Licença e Uso**
- **Creative Commons (CC BY-SA 4.0)**
- **Uso educacional livre**
- **Atribuição obrigatória**
- **Compartilhamento sob mesma licença**

### **Código de Conduta**
- **Respeito mútuo:** Diversidade de perspectivas
- **Colaboração construtiva:** Críticas propositivas
- **Compromisso social:** Uso ético do conhecimento
- **Transparência:** Processos abertos e democráticos

---

## 📞 **Suporte e Contato**

### **Suporte Técnico**
- **Documentação:** Este repositório
- **Issues:** GitHub/GitLab
- **Fóruns:** Comunidades de Python/R
- **Tutoriais:** YouTube, Coursera

### **Suporte Pedagógico**
- **Professor responsável:** Dr. Eduardo Moura
- **Email:** dumoura@gmail.com
- **WhatsApp:** (11) 98361-2954
- **Atendimento:** Terças e quintas, 14h-16h

### **Comunidade**
- **Grupo de discussão:** [Link do grupo]
- **Lista de emails:** [Lista da disciplina]
- **Redes sociais:** [Perfis acadêmicos]

---

## 🎯 **Objetivos de Impacto**

### **Curto Prazo (1 semestre)**
- Formar estudantes críticos em ciência de dados
- Desenvolver letramento crítico de dados
- Produzir análises rigorosas e contextualizadas
- Criar rede de colaboração entre turmas

### **Médio Prazo (1-2 anos)**
- Influenciar debates públicos sobre algoritmos
- Formar multiplicadores em outras instituições
- Desenvolver pesquisas originais sobre o tema
- Criar parcerias com organizações sociais

### **Longo Prazo (3-5 anos)**
- Contribuir para políticas públicas de IA ética
- Formar nova geração de cientistas sociais de dados
- Estabelecer referência em educação crítica de dados
- Transformar práticas pedagógicas na área

---

*"Este material é um convite ao diálogo, não um manual a ser seguido rigidamente. Adapte, questione, melhore. O conhecimento verdadeiro nasce da práxis coletiva."*

**— Prof. Eduardo Moura**

---

**Última atualização:** Setembro de 2025  
**Versão:** 1.0  
**Licença:** CC BY-SA 4.0
