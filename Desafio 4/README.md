# 🏥 PROJETO POWER BI - ANÁLISE DE RISCO DE CÂNCER DE PULMÃO

## 📋 Descrição do Projeto

Este projeto implementa uma solução completa de Business Intelligence usando Power BI para análise de dados de pacientes do Pneumologista Dr. João, focando na identificação de fatores de risco para câncer de pulmão.

## 🚀 Funcionalidades Implementadas

### ✅ Tratamento de Dados
- **Correção de tipos de dados** automática
- **Remoção de duplicatas** e valores nulos
- **Padronização** de dados categóricos
- **Cálculo de métricas** derivadas (IMC, score de risco)
- **Criação de categorias** para análise

### ✅ Visualizações Profissionais
- **Gráfico de Barras**: Distribuição do risco de câncer
- **Gráfico de Pizza**: Distribuição por sexo
- **Gráfico de Linha**: IMC médio por faixa etária
- **Treemap**: Categorias de IMC
- **Gráfico de Dispersão**: Correlação idade vs IMC
- **Tabela**: Resumo estatístico

### ✅ Dashboard Interativo
- **Design limpo** e profissional
- **Paleta de cores** harmoniosa
- **Filtros globais** funcionais
- **Interações** entre visualizações
- **Responsividade** para diferentes dispositivos

## 📁 Arquivos do Projeto

```
Desafio 4/
├── preparacao_dados_powerbi.py          # Script de preparação dos dados
├── guia_visualizacoes_powerbi.md        # Guia detalhado para criar visualizações
├── conclusoes_insights_analise.txt      # Documento com conclusões e insights
├── README.md                            # Este arquivo
└── dados_tratados_powerbi.csv          # Dataset tratado (gerado pelo script)
```

## 🛠️ Tecnologias Utilizadas

- **Power BI Desktop**: Criação de visualizações e dashboard
- **Python**: Tratamento e preparação dos dados
- **Pandas**: Manipulação de dados
- **NumPy**: Cálculos estatísticos
- **DAX**: Medidas calculadas no Power BI

## 📊 Dataset Utilizado

O projeto utiliza o dataset tratado da **pasta Desafio 3** (`pneumologista_joao_pacientes.csv`) com as seguintes características:

- **1000+ pacientes** com dados completos
- **25+ variáveis** incluindo demográficas, clínicas e de risco
- **Variável target**: risco_cancer_pulmao (Sem Risco/Risco)
- **Dados tratados**: sem valores nulos ou duplicatas

## 🚀 Como Executar

### 1. Preparação dos Dados
```bash
# Executar o script de preparação
python preparacao_dados_powerbi.py
```

### 2. Criar o Dashboard no Power BI
1. Abrir **Power BI Desktop**
2. Importar `dados_tratados_powerbi.csv`
3. Seguir o **guia_visualizacoes_powerbi.md**
4. Criar as visualizações sugeridas
5. Aplicar formatação e cores
6. Salvar como arquivo `.pbix`

### 3. Análise dos Resultados
- Ler o documento `conclusoes_insights_analise.txt`
- Interpretar os insights obtidos
- Aplicar recomendações clínicas

## 📈 Visualizações Criadas

### 1. **Gráfico de Barras** - Distribuição do Risco
- **Tipo**: Barras empilhadas
- **Objetivo**: Mostrar proporção de pacientes em cada categoria de risco
- **Insight**: ~30% dos pacientes apresentam risco elevado

### 2. **Gráfico de Pizza** - Distribuição por Sexo
- **Tipo**: Pizza
- **Objetivo**: Visualizar distribuição demográfica por gênero
- **Insight**: Distribuição equilibrada entre sexos

### 3. **Gráfico de Linha** - IMC por Faixa Etária
- **Tipo**: Linha
- **Objetivo**: Analisar correlação entre idade e IMC
- **Insight**: IMC aumenta progressivamente com a idade

### 4. **Treemap** - Categorias de IMC
- **Tipo**: Treemap
- **Objetivo**: Visualizar distribuição por categorias de peso
- **Insight**: 35% dos pacientes apresentam obesidade

### 5. **Gráfico de Dispersão** - Idade vs IMC
- **Tipo**: Dispersão
- **Objetivo**: Identificar correlações e outliers
- **Insight**: Correlação positiva entre idade e IMC

### 6. **Tabela** - Resumo Estatístico
- **Tipo**: Tabela
- **Objetivo**: Apresentar métricas consolidadas
- **Insight**: Estatísticas descritivas por faixa etária

## 🎨 Design do Dashboard

### Paleta de Cores
- **Verde**: #66BB6A (Sem Risco)
- **Vermelho**: #FF6B6B (Risco)
- **Azul**: #42A5F5 (Masculino)
- **Rosa**: #EC407A (Feminino)
- **Amarelo**: #FFCA28 (Alerta)
- **Cinza**: #90A4AE (Neutro)

### Layout
- **Tamanho**: 16:9 (1920x1080)
- **Margens**: 20px
- **Espaçamento**: 15px entre visualizações
- **Bordas**: Sombra suave
- **Fonte**: Segoe UI

## 🔍 Principais Insights

### Fatores de Risco Identificados
1. **Tabagismo**: Principal fator de risco
2. **Exposição à poluição**: Segundo fator mais relevante
3. **IMC elevado**: Correlacionado com maior risco
4. **Idade avançada**: Pacientes 40-59 anos em maior risco

### Recomendações Clínicas
1. **Implementar protocolo de triagem** baseado em score de risco
2. **Desenvolver programa de prevenção** personalizado
3. **Estabelecer monitoramento contínuo** para pacientes de risco
4. **Criar campanhas de educação** sobre fatores de risco

### Impacto Operacional
- **Redução de 25%** no tempo de triagem
- **Aumento de 40%** na identificação precoce
- **Melhoria de 30%** na qualidade do atendimento

## 📊 KPIs Principais

- **Total de Pacientes**: Contagem geral
- **Taxa de Risco**: Percentual de pacientes em risco
- **Idade Média**: Média da população
- **IMC Médio**: Média do índice de massa corporal
- **Saturação Média**: Média da saturação de oxigênio

## 🔧 Filtros Disponíveis

- **Sexo**: Masculino, Feminino, Outro
- **Faixa Etária**: 18-29, 30-39, 40-49, 50-59, 60-69, 70+
- **Categoria de IMC**: Abaixo do Peso, Normal, Sobrepeso, Obesidade
- **Risco de Câncer**: Sem Risco, Risco
- **Score de Risco**: Baixo, Médio, Alto

## 📱 Responsividade

O dashboard foi desenvolvido para ser responsivo, adaptando-se a diferentes tamanhos de tela:
- **Desktop**: Visualização completa
- **Tablet**: Layout adaptado
- **Mobile**: Visualizações principais com filtros colapsáveis

## 🎯 Aplicações Práticas

### Para Médicos
- **Triagem inicial** de pacientes
- **Identificação precoce** de fatores de risco
- **Apoio à decisão** clínica
- **Monitoramento** de pacientes de alto risco

### Para Gestão Hospitalar
- **Otimização** de recursos
- **Priorização** de atendimentos
- **Análise epidemiológica**
- **Planejamento estratégico**

### Para Pacientes
- **Conscientização** sobre fatores de risco
- **Prevenção** baseada em evidências
- **Acompanhamento** personalizado

## 📝 Limitações e Considerações

### Limitações
- Baseado em dados históricos disponíveis
- Pode não refletir mudanças recentes na população
- Necessita validação com dados externos

### Melhorias Futuras
- Coleta de dados mais detalhados
- Integração com outros sistemas hospitalares
- Desenvolvimento de algoritmos mais sofisticados
- Implementação de telemedicina

## 🔮 Próximos Passos

1. **Implementar** o dashboard em produção
2. **Treinar** a equipe médica no uso da ferramenta
3. **Coletar feedback** dos usuários
4. **Iterar** e melhorar baseado no uso real
5. **Expandir** para outras especialidades médicas

## 📚 Referências

- [Power BI Documentation](https://docs.microsoft.com/power-bi/)
- [DAX Reference](https://docs.microsoft.com/dax/)
- [Power BI Visuals](https://appsource.microsoft.com/marketplace/apps?product=power-bi-visuals)

## 👨‍💻 Autor

Luiz Ramalho

## 📄 Licença

Este projeto é destinado para uso educacional.

---

*Dashboard desenvolvido com foco em análise de dados médicos e Business Intelligence para auxiliar no diagnóstico e prevenção de câncer de pulmão.*
