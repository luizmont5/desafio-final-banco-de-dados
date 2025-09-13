
# CONFIGURAÇÃO POWER BI - ANÁLISE DE RISCO DE CÂNCER DE PULMÃO

## 📊 DATASET PREPARADO
- Arquivo: dados_tratados_powerbi.csv
- Total de pacientes: 389
- Colunas: 28

## 🎨 SUGESTÕES DE VISUALIZAÇÕES

### 1. GRÁFICO DE BARRAS - Distribuição do Risco
- Tipo: Gráfico de Barras Empilhadas
- Eixo X: risco_cancer_pulmao
- Eixo Y: Contagem de pacientes
- Cores: Verde (Sem Risco), Vermelho (Risco)

### 2. GRÁFICO DE PIZZA - Distribuição por Sexo
- Tipo: Gráfico de Pizza
- Categoria: sexo
- Valores: Contagem de pacientes
- Cores: Azul (Masculino), Rosa (Feminino)

### 3. GRÁFICO DE LINHA - IMC por Faixa Etária
- Tipo: Gráfico de Linha
- Eixo X: faixa_etaria
- Eixo Y: IMC médio (imc_calculado)
- Legenda: risco_cancer_pulmao

### 4. TREEMAP - Categorias de IMC
- Tipo: Treemap
- Categoria: categoria_imc
- Valores: Contagem de pacientes
- Cores: Gradiente baseado na contagem

### 5. GRÁFICO DE DISPERSÃO - Idade vs IMC
- Tipo: Gráfico de Dispersão
- Eixo X: idade
- Eixo Y: imc_calculado
- Legenda: risco_cancer_pulmao
- Tamanho: saturacao_oxigenio

## 🎨 PALETA DE CORES SUGERIDA
- Verde: #66BB6A (Sem Risco)
- Vermelho: #FF6B6B (Risco)
- Azul: #42A5F5 (Masculino)
- Rosa: #EC407A (Feminino)
- Cinza: #90A4AE (Neutro)
- Amarelo: #FFCA28 (Alerta)

## 📋 MÉTRICAS IMPORTANTES
- Total de Pacientes
- Percentual de Risco
- Idade Média
- IMC Médio
- Saturação Média

## 🔍 FILTROS SUGERIDOS
- Sexo
- Faixa Etária
- Categoria de IMC
- Risco de Câncer
- Score de Risco

## 📊 KPIs PRINCIPAIS
1. Taxa de Pacientes em Risco
2. Distribuição por Faixa Etária
3. Média de IMC por Categoria
4. Correlação Idade vs Risco
5. Fatores de Risco Mais Comuns
