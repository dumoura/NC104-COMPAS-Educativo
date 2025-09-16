# Contexto Histórico: O Caso COMPAS e o Racismo Algorítmico

## Introdução: Quando os Algoritmos Reproduzem Injustiças

Em maio de 2016, a organização jornalística **ProPublica** publicou uma investigação que abalou o mundo da justiça criminal e da ciência de dados: "Machine Bias" (*Viés de Máquina*). A reportagem revelou como o algoritmo COMPAS, amplamente usado no sistema judiciário americano, reproduzia e amplificava preconceitos raciais de forma sistemática.

Este caso tornou-se um marco nos estudos sobre **justiça algorítmica** e **racismo algorítmico**, demonstrando que a aparente neutralidade matemática pode mascarar profundas injustiças sociais.

## O que é o COMPAS?

### Definição e Funcionamento

O **COMPAS** (*Correctional Offender Management Profiling for Alternative Sanctions*) é um algoritmo desenvolvido pela empresa Northpointe (posteriormente Equivant) para avaliar o risco de reincidência criminal. O sistema:

- Analiza mais de 130 variáveis sobre o réu
- Gera um escore de 1 a 10 indicando probabilidade de reincidência
- Classifica réus em categorias: "Baixo", "Médio" ou "Alto" risco
- É usado por juízes para decisões sobre fiança, sentença e liberdade condicional

### Contexto de Uso

O COMPAS é utilizado em diversos momentos do processo judicial:

1. **Pré-julgamento:** Decisões sobre fiança e prisão preventiva
2. **Sentenciamento:** Influência na duração e tipo de pena
3. **Liberdade condicional:** Avaliação para concessão de benefícios
4. **Gestão prisional:** Classificação de presos e programas de reabilitação

## A Investigação da ProPublica

### Metodologia

A equipe da ProPublica, liderada por **Julia Angwin**, analisou mais de 10.000 avaliações COMPAS do Condado de Broward, Flórida, entre 2013-2014. A investigação:

- Coletou dados públicos através de pedidos de transparência
- Acompanhou réus por dois anos após a avaliação
- Comparou as predições do algoritmo com a reincidência real
- Analisou disparidades raciais nas classificações

### Principais Descobertas

A investigação revelou padrões sistemáticos de discriminação racial:

#### Falsos Positivos (Erro Tipo I)
- **Réus negros:** 44.85% classificados incorretamente como alto risco
- **Réus brancos:** 23.45% classificados incorretamente como alto risco
- **Disparidade:** Réus negros têm quase 2x mais chances de falso positivo

#### Falsos Negativos (Erro Tipo II)
- **Réus negros:** 27.99% classificados incorretamente como baixo risco
- **Réus brancos:** 47.72% classificados incorretamente como baixo risco
- **Disparidade:** Réus brancos têm 70% mais chances de falso negativo

#### Implicações Práticas
- Réus negros são mais frequentemente mantidos presos desnecessariamente
- Réus brancos recebem mais frequentemente benefícios indevidos
- O algoritmo perpetua e amplifica desigualdades históricas

## Dimensões do Racismo Algorítmico

### 1. Racismo nos Dados (*Data Bias*)

Os dados históricos refletem séculos de discriminação:
- **Policiamento desproporcional** em comunidades negras
- **Disparidades no sistema judicial** (sentenças mais severas para negros)
- **Criminalização seletiva** de comportamentos associados a minorias
- **Sub-representação** de crimes de "colarinho branco"

### 2. Racismo no Modelo (*Model Bias*)

As variáveis utilizadas podem ser proxies para raça:
- **Código postal** (segregação residencial)
- **Educação e emprego** (desigualdades socioeconômicas)
- **Histórico familiar** (encarceramento desproporcional)
- **Rede social** (associações criminalizadas)

### 3. Racismo na Implementação (*Implementation Bias*)

A aplicação do algoritmo reproduz preconceitos:
- **Interpretação subjetiva** dos escores pelos juízes
- **Diferentes padrões** de aplicação por jurisdição
- **Feedback loops** que reforçam disparidades
- **Falta de transparência** no processo decisório

## Perspectivas Teóricas Críticas

### Governamentalidade Algorítmica (Foucault/Rouvroy)

O COMPAS exemplifica a **governamentalidade algorítmica** descrita por Antoinette Rouvroy:
- **Governo sem sujeito:** Decisões automatizadas dispensam conhecimento individual
- **Modulação comportamental:** Algoritmos moldam condutas através de classificações
- **Neutralização política:** Questões sociais tornam-se problemas técnicos

### Capitalismo de Vigilância (Zuboff)

Shoshana Zuboff identifica no COMPAS características do **capitalismo de vigilância**:
- **Extração de dados** comportamentais para predição
- **Mercantilização** da justiça através de produtos algorítmicos
- **Assimetria de poder** entre desenvolvedores e usuários

### Racismo Estrutural (Benjamin)

Ruha Benjamin, em "Race After Technology", analisa como o COMPAS:
- **Codifica** hierarquias raciais em linguagem técnica
- **Naturaliza** desigualdades através da autoridade científica
- **Invisibiliza** processos discriminatórios sob aparente objetividade

## Respostas e Controvérsias

### Defesa da Northpointe

A empresa defendeu o COMPAS argumentando:
- **Paridade estatística:** Taxas de acerto similares entre grupos raciais
- **Predição válida:** Correlação significativa com reincidência
- **Melhoria do sistema:** Substituição de decisões puramente subjetivas

### Críticas Acadêmicas

Pesquisadores contestaram essas defesas:
- **Impossibilidade matemática** de satisfazer todas as métricas de equidade simultaneamente
- **Definição limitada** de fairness baseada apenas em acurácia
- **Ignorância** do contexto histórico e social

### Impacto Legal e Regulatório

O caso COMPAS influenciou:
- **Decisões judiciais** sobre uso de algoritmos (caso Loomis vs. Wisconsin)
- **Legislação** sobre transparência algorítmica
- **Diretrizes** para desenvolvimento de IA responsável

## Conexões com o Brasil

### Sistemas Similares

No Brasil, observamos tendências semelhantes:
- **Sistema Nacional de Políticas Criminais e Penitenciárias (SISDEPEN)**
- **Análise de risco** em decisões judiciais
- **Monitoramento eletrônico** baseado em algoritmos

### Desigualdades Estruturais

O contexto brasileiro apresenta paralelos preocupantes:
- **Encarceramento em massa** com viés racial (64% da população carcerária é negra)
- **Seletividade penal** histórica
- **Desigualdades socioeconômicas** extremas
- **Racismo institucional** no sistema de justiça

## Lições para a Ciência de Dados

### Responsabilidade Técnica

O caso COMPAS ensina que cientistas de dados devem:
- **Questionar** a neutralidade dos dados
- **Examinar** vieses nos modelos
- **Considerar** impactos sociais das predições
- **Colaborar** com especialistas em questões sociais

### Ética Algorítmica

Princípios fundamentais emergem desta análise:
- **Transparência:** Algoritmos devem ser auditáveis
- **Equidade:** Múltiplas definições de fairness devem ser consideradas
- **Prestação de contas:** Responsabilidade clara pelos impactos
- **Participação:** Envolvimento das comunidades afetadas

### Justiça Social

A análise crítica do COMPAS demonstra que:
- **Tecnologia não é neutra:** Reflete e amplifica estruturas de poder
- **Dados são políticos:** Carregam histórias de opressão e resistência
- **Algoritmos são enunciados:** No sentido bakhtiniano, dialogam com contextos sociais
- **Ciência de dados é ação social:** Tem potencial transformador ou reprodutor

## Questões para Reflexão

1. **Epistemológicas:** Como dados "objetivos" carregam subjetividades históricas?

2. **Metodológicas:** É possível criar métricas de fairness que contemplem justiça social?

3. **Éticas:** Devemos usar algoritmos preditivos no sistema de justiça?

4. **Políticas:** Como regular o desenvolvimento e uso de IA no setor público?

5. **Pedagógicas:** Como formar cientistas de dados socialmente conscientes?

## Conclusão: Por uma Ciência de Dados Crítica

O caso COMPAS não é apenas um exemplo de "algoritmo mal projetado" - é uma janela para compreendermos como a tecnologia pode perpetuar injustiças seculares sob nova roupagem. 

Como futuros cientistas de dados, devemos nos posicionar não como técnicos neutros, mas como intelectuais engajados na construção de uma sociedade mais justa. Isso significa:

- **Desnaturalizar** a aparente objetividade dos dados
- **Historicizar** os contextos que produzem desigualdades
- **Politizar** as escolhas técnicas que fazemos
- **Humanizar** as pessoas por trás dos números

O COMPAS nos ensina que **algoritmos são enunciados políticos** - e como tal, devem ser submetidos ao escrutínio crítico e ao debate democrático.

---

## Bibliografia Complementar

### Artigos Fundamentais
- **ANGWIN, J. et al.** Machine Bias. ProPublica, 2016.
- **LARSON, J. et al.** How We Analyzed the COMPAS Recidivism Algorithm. ProPublica, 2016.
- **CHOULDECHOVA, A.** Fair prediction with disparate impact. Big Data, 2017.

### Livros Essenciais
- **BENJAMIN, R.** Race After Technology. Polity Press, 2019.
- **O'NEIL, C.** Weapons of Math Destruction. Crown, 2016.
- **NOBLE, S.** Algorithms of Oppression. NYU Press, 2018.

### Contexto Brasileiro
- **SINHORETTO, J.** Seletividade penal e acesso à justiça. 2014.
- **BORGES, J.** O que é encarceramento em massa? Letramento, 2018.
- **SILVEIRA, S.A.** Tudo sobre tod@s. Edições Sesc, 2017.

---

*"Não existe imparcialidade. Todos são orientados por uma base ideológica. A questão é: sua base ideológica é inclusiva ou excludente?"*

**— Paulo Freire**
