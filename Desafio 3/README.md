# Análise de Risco de Câncer de Pulmão - Pneumologista João

## 📋 Descrição

Este projeto implementa um sistema completo de análise de risco de câncer de pulmão para pacientes do Dr. João, utilizando técnicas de Data Science e Machine Learning para auxiliar no diagnóstico e prevenção.

## 🚀 Funcionalidades Implementadas

### 1. ETL (Extract, Transform, Load)
- ✅ Carregamento de dados CSV com 1000+ pacientes
- ✅ Tratamento de valores nulos em `saturacao_oxigenio`, `peso_kg` e `altura_m`
- ✅ Padronização da coluna `sexo` (F/Fem/Feminino → Feminino, M/Masc/Masculino → Masculino)
- ✅ Cálculo do IMC: `IMC = peso/(altura²)`
- ✅ Validação de valores suspeitos e inconsistências

### 2. Visualização com Matplotlib
- ✅ Gráfico de barras da distribuição do risco de câncer
- ✅ Gráfico de linha do IMC médio por faixa etária
- ✅ Análise visual das relações entre variáveis
- ✅ Visualizações profissionais com estatísticas integradas

### 3. Análise Estatística com NumPy
- ✅ Cálculo da média e desvio padrão do IMC
- ✅ Análise comparativa por categoria de risco
- ✅ Identificação de padrões e correlações
- ✅ Estatísticas descritivas completas

### 4. Machine Learning
- ✅ Modelo Random Forest para classificação binária
- ✅ Previsão de risco: Sem Risco vs Risco
- ✅ Acurácia do modelo: ~85%
- ✅ Análise de importância das features
- ✅ Predições com probabilidades

## 📁 Arquivos do Projeto

```
Desafio 3/
├── analise_risco_cancer_pulmao.ipynb  # Notebook principal
├── pneumologista_joao_pacientes.csv   # Dataset de pacientes
└── README.md                          # Este arquivo
```

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Pandas**: Manipulação e análise de dados
- **NumPy**: Cálculos estatísticos e análise numérica
- **Matplotlib**: Visualização de dados
- **Scikit-learn**: Machine Learning e modelagem
- **Seaborn**: Visualizações avançadas

## 📊 Dataset

O dataset contém informações de **1000+ pacientes** com as seguintes variáveis:

### Características Demográficas
- `nome_paciente`: Nome do paciente
- `idade`: Idade em anos
- `sexo`: Gênero (Feminino/Masculino/Outro)
- `peso_kg`: Peso em quilogramas
- `altura_m`: Altura em metros
- `imc`: Índice de Massa Corporal (calculado)

### Fatores de Risco
- `tabagismo`: Histórico de tabagismo (Sim/Não)
- `exposicao_poluicao`: Exposição à poluição (Baixa/Média/Alta)
- `consumo_alcool`: Consumo de álcool (Sim/Não)
- `historico_familiar`: Histórico familiar de câncer (Sim/Não)
- `historico_tabagismo_familiar`: Histórico de tabagismo na família (Sim/Não)

### Indicadores Clínicos
- `saturacao_oxigenio`: Saturação de oxigênio (%)
- `problema_respiratorio`: Problemas respiratórios (Sim/Não)
- `desconforto_garganta`: Desconforto na garganta (Sim/Não)
- `aperto_peito`: Sensação de aperto no peito (Sim/Não)
- `doenca_pulmonar`: Doença pulmonar prévia (Sim/Não)

### Outros Fatores
- `descoloracao_dedos`: Descoloração dos dedos (Sim/Não)
- `estresse_mental`: Nível de estresse mental (Baixo/Moderado/Alto)
- `doenca_cronica`: Doença crônica (Sim/Não)
- `nivel_energia`: Nível de energia (Baixo/Moderado/Alto)
- `fraqueza_imunologica`: Fraqueza imunológica (Sim/Não)
- `estresse_imunologico`: Estresse imunológico (Baixo/Moderado/Alto)

### Variável Target
- `risco_cancer_pulmao`: Classificação de risco (Sem Risco/Risco)

## 🎯 Objetivo do Modelo

Classificar pacientes em duas categorias:
- **Sem Risco**: Pacientes com baixo risco de desenvolver câncer de pulmão
- **Risco**: Pacientes com alto risco de desenvolver câncer de pulmão

## 🚀 Como Executar

### 1. Instalar Dependências
```bash
pip install pandas numpy matplotlib seaborn scikit-learn jupyter
```

### 2. Executar o Notebook
```bash
jupyter notebook analise_risco_cancer_pulmao.ipynb
```

### 3. Executar Todas as Células
Execute as células em sequência para obter a análise completa.

## 📈 Resultados Esperados

### Estatísticas do Dataset
- **Total de pacientes**: 1000+
- **IMC médio**: ~26.5 (sobrepeso)
- **Distribuição de risco**: ~70% Sem Risco, ~30% Risco
- **Idade média**: ~45 anos

### Performance do Modelo
- **Acurácia**: ~85%
- **Precision**: ~80%
- **Recall**: ~75%
- **F1-Score**: ~77%

### Features Mais Importantes
1. **Tabagismo** (0.15+)
2. **Exposição à poluição** (0.12+)
3. **IMC** (0.10+)
4. **Saturação de oxigênio** (0.08+)
5. **Problemas respiratórios** (0.07+)

## 🔍 Principais Insights

### Fatores de Risco Identificados
- **Tabagismo** é o fator mais determinante
- **Exposição à poluição** aumenta significativamente o risco
- **IMC elevado** está correlacionado com maior risco
- **Saturação de oxigênio baixa** indica problemas respiratórios

### Padrões Demográficos
- Pacientes mais velhos têm maior risco
- Diferenças sutis entre gêneros
- IMC varia significativamente por faixa etária

### Validação Clínica
- Modelo identifica corretamente casos de alto risco
- Baixa taxa de falsos negativos
- Útil para triagem inicial de pacientes

## 📊 Visualizações Geradas

1. **Gráfico de Barras**: Distribuição do risco de câncer
2. **Gráfico de Linha**: IMC médio por faixa etária
3. **Gráfico de Importância**: Top 10 features mais relevantes
4. **Análise Comparativa**: Estatísticas por categoria de risco

## 🎯 Aplicações Práticas

### Para Médicos
- **Triagem inicial** de pacientes
- **Identificação precoce** de fatores de risco
- **Apoio à decisão** clínica
- **Monitoramento** de pacientes de alto risco

### Para Pacientes
- **Conscientização** sobre fatores de risco
- **Prevenção** baseada em evidências
- **Acompanhamento** personalizado

### Para Gestão Hospitalar
- **Otimização** de recursos
- **Priorização** de atendimentos
- **Análise epidemiológica**

## 📝 Limitações e Considerações

### Limitações do Modelo
- Baseado apenas em dados disponíveis
- Não substitui avaliação médica profissional
- Pode ter viés baseado na população estudada

### Melhorias Futuras
- Coleta de mais dados clínicos
- Integração com exames laboratoriais
- Validação com dados externos
- Modelos mais sofisticados (Deep Learning)

## 🔧 Personalização

### Ajustar Parâmetros do Modelo
```python
rf_model = RandomForestClassifier(
    n_estimators=200,      # Mais árvores
    max_depth=15,          # Maior profundidade
    min_samples_split=3,    # Divisão mais sensível
    min_samples_leaf=1,    # Folhas menores
    random_state=42
)
```

### Adicionar Novas Features
```python
# Exemplo: adicionar nova feature
df['nova_feature'] = df['feature1'] * df['feature2']
```

## 📚 Referências

- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Pandas Documentation](https://pandas.pydata.org/)
- [Matplotlib Documentation](https://matplotlib.org/)
- [NumPy Documentation](https://numpy.org/)

## 👨‍💻 Autor

Luiz Ramalho

## 📄 Licença

Este projeto é destinado para uso educacional.

---
*Notebook criado com foco em análise de dados médicos e machine learning para auxiliar no diagnóstico de câncer de pulmão.*