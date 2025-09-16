# NC104 - Introdução à Ciência dos Dados e à Informação
## Material Educativo: Análise Crítica do Algoritmo COMPAS

### Uma Perspectiva Bakhtiniana sobre Racismo Algorítmico e Justiça

---

**Professor:** Dr. Eduardo Moura  
**Disciplina:** NC104 - Introdução à Ciência dos Dados e à Informação  
**Instituição:** Universidade de São Paulo  
**Semestre:** 2º/2025

---

## 📚 Apresentação do Material

Caras e caros estudantes,

Este repositório representa um material educativo complementar desenvolvido especialmente para nossa disciplina NC104. Aqui, mergulharemos em uma análise crítica do algoritmo COMPAS (*Correctional Offender Management Profiling for Alternative Sanctions*), utilizado no sistema de justiça criminal americano para avaliar o risco de reincidência.

### Por que estudar o COMPAS?

O caso COMPAS é um exemplo paradigmático de como os algoritmos não são neutros, mas carregam em si as contradições e desigualdades de nossa sociedade. Como nos ensina Bakhtin, todo enunciado é dialógico - e os algoritmos, enquanto enunciados tecnológicos, dialogam com estruturas de poder, preconceitos históricos e interesses de classe.

Este material nos permitirá:
- **Desmistificar a neutralidade algorítmica**: Compreender como dados "objetivos" são socialmente construídos
- **Analisar o racismo algorítmico**: Investigar como sistemas automatizados perpetuam discriminações raciais
- **Desenvolver letramento crítico de dados**: Formar uma consciência crítica sobre o uso de dados na sociedade
- **Praticar análise de dados em Python**: Aplicar conceitos estatísticos e de programação de forma contextualizada

### Abordagem Pedagógica

Nossa análise seguirá uma perspectiva crítica e dialógica, onde:
- Os dados são compreendidos como construções sociais, não fatos naturais
- A tecnologia é vista em sua dimensão política e social
- O conhecimento é construído coletivamente através do diálogo
- A criticidade precede a técnica

---

## 🎯 Objetivos de Aprendizagem

Ao final deste módulo, você será capaz de:

1. **Compreender criticamente** o funcionamento de algoritmos de classificação de risco
2. **Identificar vieses** em sistemas automatizados de tomada de decisão
3. **Analisar estatisticamente** disparidades raciais em dados judiciais
4. **Programar em Python** análises exploratórias e inferenciais
5. **Interpretar** modelos de regressão logística e análise de sobrevivência
6. **Avaliar** métricas de performance de algoritmos sob uma ótica ética
7. **Articular** conhecimentos técnicos com reflexões sociais críticas

---

## 📁 Estrutura do Repositório

```
📂 NC104-COMPAS-Educativo/
├── 📄 README.md                          # Este arquivo
├── 📂 dados/                            # Datasets originais e processados
│   ├── compas-scores-two-years.csv      # Dados principais de reincidência
│   ├── compas-scores-two-years-violent.csv # Dados de reincidência violenta
│   └── dicionario-dados.md              # Dicionário das variáveis
├── 📂 notebooks/                        # Notebooks educativos em Python
│   ├── 01-introducao-dados-compas.ipynb # Exploração inicial dos dados
│   ├── 02-analise-descritiva.ipynb     # Estatística descritiva e visualizações
│   ├── 03-regressao-logistica.ipynb    # Modelagem de viés racial
│   ├── 04-analise-sobrevivencia.ipynb  # Modelos Cox e Kaplan-Meier
│   └── 05-sintese-critica.ipynb        # Síntese crítica dos resultados
├── 📂 exercicios/                       # Atividades práticas
│   ├── exercicio-01.ipynb              # Exploração guiada
│   ├── exercicio-02.ipynb              # Análise crítica
│   └── projeto-final.md                # Orientações para projeto
├── 📂 recursos/                         # Material de apoio
│   ├── bibliografia.md                 # Leituras complementares
│   ├── glossario.md                    # Termos técnicos e conceitos
│   └── contexto-historico.md           # Contexto do caso COMPAS
└── 📂 scripts/                          # Utilitários Python
    ├── utils_analise.py                # Funções auxiliares
    └── visualizacoes.py                # Funções de plotting
```

---

## 🚀 Como Utilizar Este Material

### Pré-requisitos
- Conhecimentos básicos de Python
- Familiaridade com Jupyter Notebooks
- Acesso ao Google Colab (recomendado)

### Sequência Didática Sugerida

1. **Contextualização** (1 aula)
   - Leitura do contexto histórico
   - Discussão sobre algoritmos e sociedade

2. **Exploração dos Dados** (2 aulas)
   - Notebook 01: Primeiros contatos com os dados
   - Exercício 01: Exploração guiada

3. **Análise Descritiva** (2 aulas)
   - Notebook 02: Estatísticas e visualizações
   - Discussão sobre disparidades encontradas

4. **Modelagem Estatística** (3 aulas)
   - Notebook 03: Regressão logística
   - Notebook 04: Análise de sobrevivência
   - Interpretação crítica dos modelos

5. **Síntese Crítica** (2 aulas)
   - Notebook 05: Articulação teoria-prática
   - Exercício 02: Análise crítica pessoal

6. **Projeto Final** (desenvolvimento ao longo do módulo)
   - Análise crítica de outro algoritmo
   - Apresentação dos resultados

---

## 💡 Questões Norteadoras

Durante nosso percurso, mantenha em mente estas questões fundamentais:

- **Epistemológicas**: O que torna um dado "objetivo"? Como os dados são socialmente construídos?
- **Metodológicas**: Quais métricas devemos usar para avaliar "fairness" algorítmica?
- **Éticas**: É possível criar algoritmos "justos" em uma sociedade desigual?
- **Políticas**: Quem se beneficia e quem é prejudicado por estes sistemas?
- **Técnicas**: Como identificar e mitigar vieses em modelos preditivos?

---

## 🔍 Principais Descobertas (Spoiler Alert!)

Nossa análise revelará que:
- Réus negros têm **77% mais chances** de serem classificados como alto risco para reincidência violenta
- O algoritmo apresenta **44,85% de falsos positivos** para réus negros vs. **23,45%** para réus brancos
- Réus brancos são classificados incorretamente como baixo risco **47,72%** mais frequentemente
- Estes padrões persistem mesmo controlando por idade, sexo, histórico criminal e tipo de crime

---

## 📖 Bibliografia Essencial

### Leituras Obrigatórias
- **ANGWIN, Julia et al.** "Machine Bias". *ProPublica*, 2016.
- **BENJAMIN, Ruha.** "Race After Technology". Cap. 1-2.
- **O'NEIL, Cathy.** "Weapons of Math Destruction". Cap. 5.

### Leituras Complementares
- **NOBLE, Safiya.** "Algorithms of Oppression". Cap. 1.
- **ROUVROY, Antoinette; BERNS, Thomas.** "Governamentalidade algorítmica e perspectivas de emancipação".

---

## 🤝 Metodologia Dialógica

Este material foi pensado para promover o diálogo e a construção coletiva do conhecimento. Encorajamos:

- **Discussões em grupo** sobre os achados
- **Questionamentos** das interpretações apresentadas
- **Conexões** com a realidade brasileira
- **Propostas** de análises alternativas
- **Reflexões críticas** sobre as implicações sociais

---

## 📞 Contato e Suporte

**Prof. Dr. Eduardo Moura**
- Email: dumoura@gmail.com
- WhatsApp: (11) 98361-2954
- Horário de atendimento: Terças e quintas, 14h-16h

---

## ⚖️ Licença e Uso

Este material é disponibilizado sob licença Creative Commons (CC BY-SA 4.0) para uso educacional. Você é livre para:
- Compartilhar e adaptar o material
- Usar para fins educacionais
- Atribuir os devidos créditos

---

## 🙏 Agradecimentos

Este material foi desenvolvido a partir da análise original da **ProPublica** sobre o algoritmo COMPAS. Agradecemos à organização por tornar os dados públicos e contribuir para o debate sobre justiça algorítmica.

---

*"A palavra não é um objeto, mas um meio constantemente ativo, constantemente mutável de comunicação dialógica. Ela nunca basta a uma consciência, a uma voz. Sua vida está na passagem de boca em boca, de um contexto para outro, de um grupo social para outro, de uma geração para outra."*

**— Mikhail Bakhtin**

---

**Última atualização:** Setembro de 2025  
**Versão:** 1.0  
**Disciplina:** NC104 - Introdução à Ciência dos Dados e à Informação
