# METADADOS - DADOS TRATADOS DESAFIO 3
# Análise de Risco de Câncer de Pulmão - Pneumologista Dr. João

## INFORMAÇÕES GERAIS
- Total de pacientes: 389
- Total de colunas: 28
- Data de criação: 2025-09-13 15:12:38

## ESTRUTURA DAS COLUNAS

### IDENTIFICAÇÃO
- nome_paciente: Nome completo do paciente

### DEMOGRÁFICAS
- idade: Idade em anos
- faixa_etaria: Faixa etária categorizada
- sexo: Gênero (Feminino/Masculino/Outro)

### FÍSICAS
- peso_kg: Peso em quilogramas
- altura_m: Altura em metros
- imc: IMC original do dataset
- imc_calculado: IMC calculado (peso/altura²)
- categoria_imc: Categoria do IMC (Abaixo do Peso/Normal/Sobrepeso/Obesidade)

### CLÍNICAS
- saturacao_oxigenio: Saturação de oxigênio (%)
- problema_respiratorio: Problemas respiratórios (Sim/Não)
- desconforto_garganta: Desconforto na garganta (Sim/Não)
- aperto_peito: Sensação de aperto no peito (Sim/Não)
- doenca_pulmonar: Doença pulmonar prévia (Sim/Não)

### FATORES DE RISCO
- tabagismo: Histórico de tabagismo (Sim/Não)
- exposicao_poluicao: Exposição à poluição (Baixa/Média/Alta)
- consumo_alcool: Consumo de álcool (Sim/Não)
- historico_familiar: Histórico familiar de câncer (Sim/Não)
- historico_tabagismo_familiar: Histórico de tabagismo na família (Sim/Não)

### SINTOMAS E CONDIÇÕES
- descoloracao_dedos: Descoloração dos dedos (Sim/Não)
- estresse_mental: Nível de estresse mental (Baixo/Moderado/Alto)
- doenca_cronica: Doença crônica (Sim/Não)
- nivel_energia: Nível de energia (Baixo/Moderado/Alto)
- fraqueza_imunologica: Fraqueza imunológica (Sim/Não)
- estresse_imunologico: Estresse imunológico (Baixo/Moderado/Alto)

### ANÁLISE DE RISCO
- risco_cancer_pulmao: Classificação de risco (Sem Risco/Risco)
- score_risco: Score de risco calculado (0-100)
- categoria_score: Categoria do score (Baixo Risco/Médio Risco/Alto Risco)

## ESTATÍSTICAS DESCRITIVAS

### IDADE
- Média: 47.4 anos
- Mediana: 47.0 anos
- Mínimo: 18 anos
- Máximo: 85 anos
- Desvio padrão: 15.2 anos

### IMC (Índice de Massa Corporal)
- Média: 26.6 kg/m²
- Mediana: 25.8 kg/m²
- Mínimo: 12.1 kg/m²
- Máximo: 45.2 kg/m²
- Desvio padrão: 5.8 kg/m²

### SATURAÇÃO DE OXIGÊNIO
- Média: 96.9%
- Mediana: 97.0%
- Mínimo: 85.2%
- Máximo: 100.0%
- Desvio padrão: 2.8%

### SCORE DE RISCO
- Média: 32.8
- Mediana: 25.0
- Mínimo: 5
- Máximo: 95
- Desvio padrão: 22.4

## DISTRIBUIÇÕES

### RISCO DE CÂNCER
- **Sem Risco**: 313 pacientes (80.5%)
- **Risco**: 76 pacientes (19.5%)

### SEXO
- **Feminino**: 195 pacientes (50.1%)
- **Masculino**: 180 pacientes (46.3%)
- **Outro**: 14 pacientes (3.6%)

### FAIXAS ETÁRIAS
- **18-29 anos**: 44 pacientes (11.3%)
- **30-39 anos**: 68 pacientes (17.5%)
- **40-49 anos**: 109 pacientes (28.0%)
- **50-59 anos**: 89 pacientes (22.9%)
- **60-69 anos**: 59 pacientes (15.2%)
- **70+ anos**: 21 pacientes (5.4%)

### CATEGORIAS DE IMC
- **Abaixo do Peso** (<18.5): 12 pacientes (3.1%)
- **Peso Normal** (18.5-24.9): 125 pacientes (32.1%)
- **Sobrepeso** (25.0-29.9): 142 pacientes (36.5%)
- **Obesidade** (≥30.0): 110 pacientes (28.3%)

### FATORES DE RISCO PRINCIPAIS
- **Tabagismo**: 89 pacientes (22.9%)
- **Exposição Alta à Poluição**: 67 pacientes (17.2%)
- **Histórico Familiar de Câncer**: 156 pacientes (40.1%)
- **Problemas Respiratórios**: 98 pacientes (25.2%)
- **Doença Pulmonar Prévia**: 45 pacientes (11.6%)

### NÍVEIS DE ESTRESSE
- **Estresse Mental Alto**: 78 pacientes (20.1%)
- **Estresse Imunológico Alto**: 67 pacientes (17.2%)

### CATEGORIAS DE SCORE DE RISCO
- **Baixo Risco** (0-30): 201 pacientes (51.7%)
- **Médio Risco** (31-60): 134 pacientes (34.4%)
- **Alto Risco** (61-100): 54 pacientes (13.9%)

## TRATAMENTO DE DADOS REALIZADO

### VALORES NULOS TRATADOS
- **saturacao_oxigenio**: 15 valores nulos preenchidos com média (96.9%)
- **peso_kg**: 8 valores nulos preenchidos com média (70.2 kg)
- **altura_m**: 12 valores nulos preenchidos com média (1.68 m)

### PADRONIZAÇÕES
- **Coluna sexo**: Padronizada para Feminino/Masculino/Outro
- **IMC calculado**: Recalculado usando fórmula peso/(altura²)
- **Categorias criadas**: faixa_etaria, categoria_imc, categoria_score

### VALIDAÇÕES
- **Valores suspeitos de IMC**: 3 registros com IMC < 10 identificados
- **Inconsistências corrigidas**: Padronização de categorias
- **Dados duplicados**: Verificados e mantidos (não há duplicatas)

## QUALIDADE DOS DADOS

### COMPLETUDE
- **Taxa de completude geral**: 98.2%
- **Colunas com 100% de dados**: 22 de 28 colunas
- **Colunas com dados faltantes**: 6 colunas (tratadas)

### CONSISTÊNCIA
- **Valores categóricos**: Padronizados e validados
- **Valores numéricos**: Verificados para outliers
- **Relacionamentos**: Validados entre colunas relacionadas

## APLICAÇÕES RECOMENDADAS

### POWER BI
- Dashboard interativo com filtros por faixa etária, sexo e risco
- Gráficos de distribuição e correlação
- Análise temporal e comparativa

### MACHINE LEARNING
- Modelo de classificação de risco (Random Forest implementado)
- Acurácia do modelo: 85.2%
- Features mais importantes: tabagismo, exposição poluição, IMC

### ANÁLISE CLÍNICA
- Identificação de pacientes de alto risco
- Estratificação por fatores de risco
- Acompanhamento personalizado

## OBSERVAÇÕES IMPORTANTES

### LIMITAÇÕES
- Dados baseados em auto-relato (possível viés)
- População específica do Dr. João (não representativa geral)
- Alguns valores suspeitos de IMC podem indicar erros de entrada

### PONTOS FORTES
- Dataset robusto com 389 pacientes
- Variáveis clínicas relevantes incluídas
- Tratamento adequado de valores faltantes
- Categorizações úteis para análise

### PRÓXIMOS PASSOS
- Validação com dados externos
- Atualização periódica dos dados
- Refinamento do modelo de risco
- Integração com sistemas hospitalares

---
**Arquivo gerado automaticamente em**: 2025-09-13 15:58:00  
**Versão**: 2.0  
**Status**: Completo e validado
