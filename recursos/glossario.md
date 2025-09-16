# Glossário - Análise COMPAS

## Termos Técnicos e Conceitos Fundamentais

---

## 📊 **Estatística e Análise de Dados**

### **Acurácia (Accuracy)**
Proporção de predições corretas em relação ao total de predições. No contexto COMPAS: (verdadeiros positivos + verdadeiros negativos) / total de casos.

### **Análise de Sobrevivência**
Conjunto de técnicas estatísticas para analisar o tempo até a ocorrência de um evento (no caso, reincidência). Inclui modelos como Kaplan-Meier e Cox.

### **AUC (Area Under the Curve)**
Métrica que varia de 0 a 1, medindo a capacidade de um modelo distinguir entre classes. AUC = 0.5 indica performance aleatória; AUC = 1.0 indica performance perfeita.

### **Concordância (C-index)**
Métrica usada em análise de sobrevivência. Mede a proporção de pares de observações onde o modelo prediz corretamente qual evento ocorrerá primeiro.

### **Correlação**
Medida de associação linear entre duas variáveis, variando de -1 a +1. **Importante**: correlação não implica causalidade.

### **Decil**
Divisão de dados em 10 grupos iguais. No COMPAS, escores de 1-10 onde 1 = menor risco, 10 = maior risco.

### **Especificidade**
Proporção de casos negativos corretamente identificados. No COMPAS: verdadeiros negativos / (verdadeiros negativos + falsos positivos).

### **Falso Negativo (Erro Tipo II)**
Caso onde o modelo prediz "baixo risco" mas a pessoa reincide. No contexto judicial: pessoa perigosa liberada incorretamente.

### **Falso Positivo (Erro Tipo I)**
Caso onde o modelo prediz "alto risco" mas a pessoa não reincide. No contexto judicial: pessoa inofensiva presa incorretamente.

### **Hazard Ratio**
Razão entre as taxas de risco de dois grupos. HR = 2 significa que um grupo tem duas vezes mais risco que o outro.

### **Modelo Cox (Regressão de Cox)**
Modelo estatístico que estima como diferentes fatores afetam a taxa de ocorrência de um evento ao longo do tempo.

### **p-valor**
Probabilidade de observar um resultado tão extremo quanto o observado, assumindo que não há efeito real. Convencionalmente, p < 0.05 é considerado estatisticamente significativo.

### **Regressão Logística**
Técnica estatística para modelar a probabilidade de um evento binário (sim/não) com base em variáveis preditoras.

### **Sensibilidade (Recall)**
Proporção de casos positivos corretamente identificados. No COMPAS: verdadeiros positivos / (verdadeiros positivos + falsos negativos).

### **Valor Preditivo Negativo (NPV)**
Probabilidade de que uma predição negativa esteja correta. NPV = verdadeiros negativos / (verdadeiros negativos + falsos negativos).

### **Valor Preditivo Positivo (PPV)**
Probabilidade de que uma predição positiva esteja correta. PPV = verdadeiros positivos / (verdadeiros positivos + falsos positivos).

---

## ⚖️ **Justiça Algorítmica e Equidade**

### **Algorithmic Accountability**
Princípio de que sistemas algorítmicos devem ser transparentes, auditáveis e seus desenvolvedores responsabilizáveis pelos impactos sociais.

### **Bias (Viés)**
Tendência sistemática que favorece certos grupos em detrimento de outros. Pode ocorrer nos dados, no modelo ou na implementação.

### **Calibração**
Propriedade de um modelo onde as probabilidades preditas correspondem às frequências observadas. Um modelo calibrado prediz corretamente não apenas o ranking, mas as probabilidades absolutas.

### **Demographic Parity (Paridade Demográfica)**
Critério de equidade onde diferentes grupos demográficos recebem resultados positivos na mesma proporção.

### **Disparate Impact**
Quando uma política ou prática aparentemente neutra afeta desproporcionalmente um grupo protegido.

### **Equal Opportunity**
Critério de equidade onde diferentes grupos têm a mesma taxa de verdadeiros positivos (mesma sensibilidade).

### **Equalized Odds**
Critério de equidade onde diferentes grupos têm as mesmas taxas de verdadeiros positivos e falsos positivos.

### **Fairness Through Unawareness**
Abordagem ingênua de "equidade" que ignora características protegidas, mas falha porque outras variáveis podem servir como proxies.

### **Individual Fairness**
Princípio de que indivíduos similares devem receber tratamento similar.

### **Protected Attributes**
Características como raça, sexo, religião que são legalmente protegidas contra discriminação.

### **Proxy Variables**
Variáveis que indiretamente capturam informações sobre características protegidas (ex: CEP como proxy para raça).

---

## 🏛️ **Sistema de Justiça Criminal**

### **COMPAS**
*Correctional Offender Management Profiling for Alternative Sanctions*. Algoritmo proprietário da Northpointe/Equivant usado para avaliar risco de reincidência.

### **Fiança (Bail)**
Quantia paga para garantir que um réu compareça ao julgamento. Frequentemente influenciada por avaliações de risco.

### **Liberdade Condicional (Parole)**
Liberação antecipada de prisioneiros sob supervisão. Decisões frequentemente baseadas em avaliações de risco.

### **Prisão Preventiva**
Detenção de um réu antes do julgamento. Pode ser influenciada por escores de risco como o COMPAS.

### **Reincidência**
Cometimento de novo crime após condenação anterior. Pode ser medida de diferentes formas (qualquer crime, crimes violentos, etc.).

### **Risk Assessment Tools**
Instrumentos usados no sistema de justiça para avaliar a probabilidade de um réu cometer novos crimes.

### **Sentenciamento (Sentencing)**
Processo de determinar a punição após condenação. Pode considerar avaliações de risco.

---

## 🧠 **Conceitos Teóricos Críticos**

### **Algoritmic Governmentality (Governamentalidade Algorítmica)**
Conceito de Antoinette Rouvroy sobre como algoritmos exercem poder através da modulação de comportamentos, dispensando conhecimento dos sujeitos.

### **Capitalismo de Vigilância**
Conceito de Shoshana Zuboff sobre extração de dados comportamentais para criar produtos preditivos que influenciam comportamentos futuros.

### **Construção Social dos Dados**
Perspectiva que reconhece que dados não são "brutos" ou neutros, mas são produzidos em contextos sociais específicos que influenciam sua interpretação.

### **Dialogismo (Bakhtin)**
Conceito de que todos os enunciados (incluindo dados e algoritmos) são dialógicos, ou seja, respondem a enunciados anteriores e antecipam respostas futuras.

### **Enunciado**
No sentido bakhtiniano, unidade real da comunicação que sempre carrega posicionamentos ideológicos e sociais.

### **Interseccionalidade**
Conceito desenvolvido por Kimberlé Crenshaw sobre como diferentes formas de opressão (raça, classe, gênero) se intersectam e criam experiências únicas.

### **Letramento Crítico de Dados**
Capacidade de não apenas usar dados tecnicamente, mas compreender criticamente como são produzidos, interpretados e usados em relações de poder.

### **Racismo Algorítmico**
Discriminação racial perpetrada ou amplificada por sistemas algorítmicos, frequentemente de forma menos visível que formas tradicionais de racismo.

### **Racismo Estrutural**
Sistema de opressão racial incorporado nas estruturas sociais, econômicas e políticas da sociedade.

---

## 🔢 **Variáveis do Dataset COMPAS**

### **age / age_cat**
Idade do réu no momento da avaliação / Categorizada em faixas etárias.

### **c_charge_degree**
Grau da acusação atual: F (Felony/Crime grave), M (Misdemeanor/Contravenção), O (Ordinance/Infração).

### **days_b_screening_arrest**
Dias entre a avaliação COMPAS e a prisão. Usado para filtrar casos com timing adequado.

### **decile_score**
Escore COMPAS em escala de 1-10, onde 1 = menor risco e 10 = maior risco de reincidência.

### **is_recid**
Indicador se o réu reincidiu (qualquer crime): 1=Sim, 0=Não, -1=Dados insuficientes.

### **priors_count**
Número de prisões anteriores do réu.

### **race**
Raça/etnia autodeclarada: African-American, Caucasian, Hispanic, Asian, Native American, Other.

### **score_text**
Classificação categórica do risco: Low, Medium, High.

### **sex**
Sexo do réu: Male, Female.

### **two_year_recid**
Indicador se o réu reincidiu em até dois anos após a avaliação: 1=Sim, 0=Não.

### **v_decile_score / v_score_text**
Escores específicos para risco de reincidência violenta (numérico 1-10 e categórico Low/Medium/High).

---

## 📚 **Siglas e Abreviações**

- **AI/IA**: Artificial Intelligence / Inteligência Artificial
- **AUC**: Area Under the Curve
- **COMPAS**: Correctional Offender Management Profiling for Alternative Sanctions
- **ML**: Machine Learning / Aprendizado de Máquina
- **NPV**: Negative Predictive Value
- **PPV**: Positive Predictive Value
- **ROC**: Receiver Operating Characteristic

---

## 💡 **Dicas de Interpretação**

### **Ao Ler Estatísticas:**
- Sempre questione: quem coletou os dados e por quê?
- Considere o que não está sendo medido
- Lembre-se de que correlação ≠ causalidade
- Atente para o tamanho da amostra e representatividade

### **Ao Interpretar Gráficos:**
- Observe as escalas dos eixos
- Questione as escolhas de visualização
- Considere narrativas alternativas para os mesmos dados
- Pense em quem se beneficia de cada interpretação

### **Ao Avaliar Modelos:**
- Nenhuma métrica única captura toda a complexidade
- Diferentes métricas de "fairness" podem ser contraditórias
- Considere sempre o contexto social de aplicação
- Questione quem define o que é "justo"

---

*"A estatística é uma ferramenta poderosa, mas como toda ferramenta, pode ser usada para construir pontes ou para erguer muros. Nossa responsabilidade é escolher conscientemente."*

**— Prof. Eduardo Moura**
