# GUIA DE VISUALIZAÇÕES POWER BI - ANÁLISE DE RISCO DE CÂNCER DE PULMÃO

## 🎯 Objetivo
Este guia fornece instruções detalhadas para criar visualizações profissionais no Power BI usando o dataset tratado de pacientes do Dr. João.

---

## 📊 VISUALIZAÇÃO 1: GRÁFICO DE BARRAS - DISTRIBUIÇÃO DO RISCO

### Configuração
- **Tipo**: Gráfico de Barras Empilhadas
- **Título**: "Distribuição do Risco de Câncer de Pulmão"
- **Posição**: Canto superior esquerdo do dashboard

### Campos
- **Eixo X**: `risco_cancer_pulmao`
- **Eixo Y**: Contagem de `nome_paciente`
- **Legenda**: `risco_cancer_pulmao`

### Formatação
- **Cores**:
  - Sem Risco: Verde (#66BB6A)
  - Risco: Vermelho (#FF6B6B)
- **Fonte**: Segoe UI, 12pt
- **Título**: Negrito, 16pt
- **Bordas**: Sombra suave

### Valores nas Barras
- Ativar "Valores de dados"
- Mostrar percentuais
- Posição: Centro da barra

---

## 🥧 VISUALIZAÇÃO 2: GRÁFICO DE PIZZA - DISTRIBUIÇÃO POR SEXO

### Configuração
- **Tipo**: Gráfico de Pizza
- **Título**: "Distribuição por Sexo"
- **Posição**: Canto superior direito do dashboard

### Campos
- **Legenda**: `sexo`
- **Valores**: Contagem de `nome_paciente`

### Formatação
- **Cores**:
  - Masculino: Azul (#42A5F5)
  - Feminino: Rosa (#EC407A)
  - Outro: Cinza (#90A4AE)
- **Fonte**: Segoe UI, 12pt
- **Título**: Negrito, 16pt

### Configurações Avançadas
- **Rotação**: 0°
- **Explodir fatia**: Não
- **Mostrar percentuais**: Sim
- **Mostrar valores**: Sim

---

## 📈 VISUALIZAÇÃO 3: GRÁFICO DE LINHA - IMC POR FAIXA ETÁRIA

### Configuração
- **Tipo**: Gráfico de Linha
- **Título**: "IMC Médio por Faixa Etária"
- **Posição**: Centro do dashboard

### Campos
- **Eixo X**: `faixa_etaria`
- **Eixo Y**: Média de `imc_calculado`
- **Legenda**: `risco_cancer_pulmao`

### Formatação
- **Cores**:
  - Sem Risco: Verde (#66BB6A)
  - Risco: Vermelho (#FF6B6B)
- **Espessura da linha**: 3pt
- **Marcadores**: Círculos, tamanho 8pt
- **Fonte**: Segoe UI, 12pt

### Linhas de Referência
- **IMC Normal (18.5)**: Linha tracejada cinza
- **IMC Normal (24.9)**: Linha tracejada cinza
- **IMC Obesidade (30)**: Linha tracejada vermelha

---

## 🌳 VISUALIZAÇÃO 4: TREEMAP - CATEGORIAS DE IMC

### Configuração
- **Tipo**: Treemap
- **Título**: "Distribuição por Categoria de IMC"
- **Posição**: Canto inferior esquerdo

### Campos
- **Categoria**: `categoria_imc`
- **Valores**: Contagem de `nome_paciente`
- **Legenda**: `risco_cancer_pulmao`

### Formatação
- **Cores**:
  - Abaixo do Peso: Azul claro (#81C784)
  - Peso Normal: Verde (#66BB6A)
  - Sobrepeso: Amarelo (#FFCA28)
  - Obesidade: Vermelho (#FF6B6B)
- **Fonte**: Segoe UI, 11pt
- **Título**: Negrito, 16pt

---

## 📊 VISUALIZAÇÃO 5: GRÁFICO DE DISPERSÃO - IDADE VS IMC

### Configuração
- **Tipo**: Gráfico de Dispersão
- **Título**: "Correlação: Idade vs IMC"
- **Posição**: Canto inferior direito

### Campos
- **Eixo X**: `idade`
- **Eixo Y**: `imc_calculado`
- **Legenda**: `risco_cancer_pulmao`
- **Tamanho**: `saturacao_oxigenio`

### Formatação
- **Cores**:
  - Sem Risco: Verde (#66BB6A)
  - Risco: Vermelho (#FF6B6B)
- **Tamanho dos pontos**: 8-20pt
- **Transparência**: 70%
- **Fonte**: Segoe UI, 12pt

---

## 📋 VISUALIZAÇÃO 6: TABELA - RESUMO ESTATÍSTICO

### Configuração
- **Tipo**: Tabela
- **Título**: "Resumo Estatístico"
- **Posição**: Lado direito do dashboard

### Campos
- **Colunas**:
  - `faixa_etaria`
  - Contagem de `nome_paciente`
  - Média de `imc_calculado`
  - Média de `saturacao_oxigenio`
  - Contagem de `risco_cancer_pulmao`

### Formatação
- **Cabeçalho**: Fundo azul (#42A5F5), texto branco
- **Linhas alternadas**: Sim
- **Fonte**: Segoe UI, 11pt
- **Bordas**: Sim

---

## 🎨 CONFIGURAÇÃO DO DASHBOARD

### Tema e Cores
- **Tema**: Personalizado
- **Cor de fundo**: Branco (#FFFFFF)
- **Cor de texto**: Cinza escuro (#424242)
- **Cor de destaque**: Azul (#42A5F5)

### Layout
- **Tamanho da página**: 16:9 (1920x1080)
- **Margens**: 20px
- **Espaçamento entre visualizações**: 15px
- **Bordas**: Sombra suave em todas as visualizações

### Título do Dashboard
- **Texto**: "Análise de Risco de Câncer de Pulmão - Dr. João"
- **Fonte**: Segoe UI, 24pt, Negrito
- **Cor**: Azul (#42A5F5)
- **Posição**: Centro superior

---

## 🔍 FILTROS GLOBAIS

### Filtros Principais
1. **Sexo**
   - Tipo: Lista de seleção
   - Posição: Lado esquerdo
   - Múltipla seleção: Sim

2. **Faixa Etária**
   - Tipo: Lista de seleção
   - Posição: Lado esquerdo
   - Múltipla seleção: Sim

3. **Categoria de IMC**
   - Tipo: Lista de seleção
   - Posição: Lado esquerdo
   - Múltipla seleção: Sim

4. **Risco de Câncer**
   - Tipo: Botões
   - Posição: Centro superior
   - Múltipla seleção: Sim

---

## 📊 KPIs E MÉTRICAS

### Cartões de Métricas
1. **Total de Pacientes**
   - Valor: Contagem de `nome_paciente`
   - Formato: Número inteiro
   - Cor: Azul (#42A5F5)

2. **Taxa de Risco**
   - Valor: Percentual de pacientes com risco
   - Formato: Percentual com 1 casa decimal
   - Cor: Vermelho (#FF6B6B)

3. **Idade Média**
   - Valor: Média de `idade`
   - Formato: Número com 1 casa decimal
   - Cor: Verde (#66BB6A)

4. **IMC Médio**
   - Valor: Média de `imc_calculado`
   - Formato: Número com 1 casa decimal
   - Cor: Amarelo (#FFCA28)

---

## 🎯 INTERAÇÕES ENTRE VISUALIZAÇÕES

### Configurações de Interação
- **Gráfico de Barras**: Filtra todas as outras visualizações
- **Gráfico de Pizza**: Filtra todas as outras visualizações
- **Gráfico de Linha**: Filtra todas as outras visualizações
- **Treemap**: Filtra todas as outras visualizações
- **Gráfico de Dispersão**: Filtra todas as outras visualizações

### Tooltips
- **Ativar tooltips**: Sim para todas as visualizações
- **Informações adicionais**:
  - Nome do paciente
  - Idade
  - IMC
  - Saturação de oxigênio
  - Score de risco

---

## 📱 RESPONSIVIDADE

### Configurações Mobile
- **Layout**: Adaptável
- **Visualizações principais**: Gráfico de barras e pizza
- **Filtros**: Colapsáveis
- **Tamanho de fonte**: Ajustável

---

## 🚀 DICAS DE IMPLEMENTAÇÃO

### Ordem de Criação
1. Importar dados tratados
2. Criar medidas calculadas
3. Configurar filtros globais
4. Criar visualizações na ordem sugerida
5. Aplicar formatação e cores
6. Configurar interações
7. Testar responsividade

### Medidas Calculadas Importantes
```DAX
Total Pacientes = COUNTROWS(Pacientes)

Taxa Risco = 
DIVIDE(
    COUNTROWS(FILTER(Pacientes, Pacientes[risco_cancer_pulmao] = "Risco")),
    COUNTROWS(Pacientes)
)

IMC Médio = AVERAGE(Pacientes[imc_calculado])

Idade Média = AVERAGE(Pacientes[idade])
```

### Validação Final
- ✅ Todas as visualizações carregam corretamente
- ✅ Filtros funcionam em todas as visualizações
- ✅ Cores seguem a paleta definida
- ✅ Responsividade testada
- ✅ Tooltips funcionais
- ✅ Performance adequada

---

## 📋 CHECKLIST DE IMPLEMENTAÇÃO

- [ ] Importar dataset tratado
- [ ] Criar medidas calculadas
- [ ] Configurar filtros globais
- [ ] Criar gráfico de barras (Distribuição do Risco)
- [ ] Criar gráfico de pizza (Distribuição por Sexo)
- [ ] Criar gráfico de linha (IMC por Faixa Etária)
- [ ] Criar treemap (Categorias de IMC)
- [ ] Criar gráfico de dispersão (Idade vs IMC)
- [ ] Criar tabela (Resumo Estatístico)
- [ ] Configurar KPIs e métricas
- [ ] Aplicar formatação e cores
- [ ] Configurar interações
- [ ] Testar responsividade
- [ ] Validar performance
- [ ] Salvar arquivo .pbix

---

## 🎉 RESULTADO ESPERADO

Um dashboard profissional e interativo que permite:
- Visualizar a distribuição de risco dos pacientes
- Analisar padrões demográficos e clínicos
- Identificar correlações entre variáveis
- Filtrar dados por diferentes critérios
- Obter insights para tomada de decisão médica

O dashboard deve ser limpo, com cores harmoniosas e visual agradável, facilitando a interpretação dos dados pelo Dr. João e sua equipe médica.
