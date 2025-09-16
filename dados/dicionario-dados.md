# Dicionário de Dados - Dataset COMPAS

## Sobre os Dados

Os dados utilizados nesta análise foram coletados pelo **ProPublica** em 2016 como parte de sua investigação sobre o algoritmo COMPAS (Correctional Offender Management Profiling for Alternative Sanctions). Os dados incluem informações sobre réus do Condado de Broward, Flórida, entre 2013 e 2014.

## Arquivos Disponíveis

### `compas-scores-two-years.csv`
Dados principais contendo escores COMPAS e informações de reincidência em dois anos.
- **Registros:** 7,214 (após filtragem)
- **Período:** 2013-2014
- **Uso:** Análise principal de viés racial

### `compas-scores-two-years-violent.csv`
Dados específicos para reincidência violenta.
- **Registros:** 4,020 (após filtragem)
- **Período:** 2013-2014
- **Uso:** Análise de crimes violentos

### `cox-parsed.csv`
Dados preparados para análise de sobrevivência.
- **Registros:** 13,334
- **Formato:** Dados longitudinais (múltiplas observações por indivíduo)
- **Uso:** Modelos Cox de risco proporcional

## Variáveis Principais

### Identificação e Demografia
| Variável | Tipo | Descrição |
|----------|------|-----------|
| `id` | Inteiro | Identificador único do réu |
| `name` | String | Nome do réu (removido por privacidade) |
| `age` | Inteiro | Idade no momento da avaliação COMPAS |
| `age_cat` | Categórica | Faixa etária: "Less than 25", "25 - 45", "Greater than 45" |
| `sex` | Categórica | Sexo: "Male", "Female" |
| `race` | Categórica | Raça: "African-American", "Caucasian", "Hispanic", "Asian", "Native American", "Other" |

### Histórico Criminal
| Variável | Tipo | Descrição |
|----------|------|-----------|
| `priors_count` | Inteiro | Número de prisões anteriores |
| `c_charge_degree` | Categórica | Grau da acusação atual: "F" (Felony), "M" (Misdemeanor), "O" (Ordinance) |
| `c_charge_desc` | String | Descrição da acusação atual |
| `c_jail_in` | Data | Data de entrada na prisão |
| `c_jail_out` | Data | Data de saída da prisão |

### Escores COMPAS
| Variável | Tipo | Descrição |
|----------|------|-----------|
| `score_text` | Categórica | Classificação de risco: "Low", "Medium", "High" |
| `decile_score` | Inteiro | Escore em escala de 1-10 (1=menor risco, 10=maior risco) |
| `v_score_text` | Categórica | Classificação de risco violento: "Low", "Medium", "High" |
| `v_decile_score` | Inteiro | Escore violento em escala de 1-10 |

### Reincidência
| Variável | Tipo | Descrição |
|----------|------|-----------|
| `is_recid` | Binária | Se o réu reincidiu (qualquer crime): 1=Sim, 0=Não, -1=Dados insuficientes |
| `two_year_recid` | Binária | Se reincidiu em 2 anos: 1=Sim, 0=Não |
| `is_violent_recid` | Binária | Se reincidiu com crime violento: 1=Sim, 0=Não |
| `violent_recid` | Binária | Reincidência violenta (variável alternativa) |

### Variáveis Temporais
| Variável | Tipo | Descrição |
|----------|------|-----------|
| `days_b_screening_arrest` | Inteiro | Dias entre avaliação COMPAS e prisão (-30 a +30) |
| `c_days_from_compas` | Inteiro | Dias desde a avaliação COMPAS |
| `r_days_from_arrest` | Inteiro | Dias desde a prisão até reincidência |

### Análise de Sobrevivência (cox-parsed.csv)
| Variável | Tipo | Descrição |
|----------|------|-----------|
| `start` | Inteiro | Tempo de início do período de observação (dias) |
| `end` | Inteiro | Tempo de fim do período de observação (dias) |
| `event` | Binária | Se ocorreu reincidência no período: 1=Sim, 0=Não |
| `lifetime` | Inteiro | Tempo total de observação (dias) |

## Critérios de Filtragem

Para garantir a qualidade da análise, os seguintes filtros foram aplicados:

### Filtros Temporais
- **Janela de avaliação:** Apenas casos onde a avaliação COMPAS ocorreu entre 30 dias antes e 30 dias depois da prisão
- **Período de acompanhamento:** Mínimo de 2 anos fora do sistema prisional para casos sem reincidência

### Filtros de Qualidade
- **Dados válidos:** Remoção de casos com `is_recid = -1` (dados insuficientes)
- **Crimes relevantes:** Exclusão de infrações de trânsito (`c_charge_degree = "O"`)
- **Escores válidos:** Exclusão de casos com `score_text = "N/A"`

## Distribuição Demográfica (Após Filtragem)

### Por Raça
- **Afro-americanos:** 3,175 (51.44%)
- **Brancos:** 2,103 (34.07%)
- **Hispânicos:** 509 (8.25%)
- **Asiáticos:** 31 (0.50%)
- **Nativos Americanos:** 11 (0.18%)

### Por Sexo
- **Homens:** 4,997 (80.96%)
- **Mulheres:** 1,175 (19.04%)

### Por Faixa Etária
- **Menos de 25 anos:** 2,991 (48.5%)
- **25-45 anos:** 2,639 (42.8%)
- **Mais de 45 anos:** 542 (8.8%)

## Taxa de Reincidência

- **Taxa geral de reincidência em 2 anos:** 45.1%
- **Reincidência violenta:** 11.2%

## Considerações Éticas e Limitações

### Limitações dos Dados
1. **Viés de seleção:** Dados apenas do Condado de Broward
2. **Período limitado:** Apenas 2013-2014
3. **Subnotificação:** Crimes não detectados não são capturados
4. **Variabilidade judicial:** Diferentes juízes podem usar os escores de forma distinta

### Questões Éticas
1. **Privacidade:** Nomes foram removidos, mas dados podem ser re-identificáveis
2. **Representatividade:** População do condado pode não representar outras jurisdições
3. **Uso responsável:** Dados devem ser usados apenas para pesquisa e educação

## Referências

- **Angwin, J., Larson, J., Mattu, S., & Kirchner, L.** (2016). Machine Bias. ProPublica.
- **Larson, J., Mattu, S., Kirchner, L., & Angwin, J.** (2016). How We Analyzed the COMPAS Recidivism Algorithm. ProPublica.
- **Northpointe Inc.** (2012). COMPAS Risk & Need Assessment System: Selected Questions Posed by the Pennsylvania Board of Probation and Parole.

---

**Nota Pedagógica:** Este dicionário deve ser consultado durante toda a análise. Compreender as variáveis e suas limitações é fundamental para uma interpretação crítica dos resultados.
