# =============================================
# PREPARAÇÃO DE DADOS PARA POWER BI
# Análise de Risco de Câncer de Pulmão - Pneumologista João
# =============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.filterwarnings('ignore')

print("🚀 INICIANDO PREPARAÇÃO DE DADOS PARA POWER BI")
print("=" * 60)

# =============================================
# 1. CARREGAMENTO E TRATAMENTO DOS DADOS
# =============================================

# Carregar dados do CSV
print("📁 Carregando dados do CSV...")
df = pd.read_csv('../Desafio 3/dados_tratados_desafio3.csv')

print(f"✅ Dados carregados: {df.shape[0]} pacientes, {df.shape[1]} colunas")

# =============================================
# 2. TRATAMENTO DE VALORES NULOS
# =============================================

print("\n🧹 TRATANDO VALORES NULOS...")

# Identificar colunas com valores nulos
colunas_nulas = df.columns[df.isnull().any()].tolist()
print(f"Colunas com valores nulos: {colunas_nulas}")

# Tratar valores nulos específicos
if 'saturacao_oxigenio' in df.columns:
    media_saturacao = df['saturacao_oxigenio'].mean()
    df['saturacao_oxigenio'] = df['saturacao_oxigenio'].fillna(media_saturacao)
    print(f"• Saturação de oxigênio: preenchida com média {media_saturacao:.1f}")

if 'peso_kg' in df.columns:
    media_peso = df['peso_kg'].mean()
    df['peso_kg'] = df['peso_kg'].fillna(media_peso)
    print(f"• Peso: preenchido com média {media_peso:.1f} kg")

if 'altura_m' in df.columns:
    media_altura = df['altura_m'].mean()
    df['altura_m'] = df['altura_m'].fillna(media_altura)
    print(f"• Altura: preenchida com média {media_altura:.2f} m")

# Tratar outros valores nulos com moda ou média
for coluna in df.columns:
    if df[coluna].isnull().sum() > 0:
        if df[coluna].dtype in ['object', 'category']:
            # Para colunas categóricas, usar a moda
            moda = df[coluna].mode()[0] if not df[coluna].mode().empty else 'Não Informado'
            df[coluna] = df[coluna].fillna(moda)
            print(f"• {coluna}: preenchida com moda '{moda}'")
        else:
            # Para colunas numéricas, usar a média
            media = df[coluna].mean()
            df[coluna] = df[coluna].fillna(media)
            print(f"• {coluna}: preenchida com média {media:.2f}")

# =============================================
# 3. PADRONIZAÇÃO DE DADOS CATEGÓRICOS
# =============================================

print("\n🔧 PADRONIZANDO DADOS CATEGÓRICOS...")

# Padronizar coluna sexo
if 'sexo' in df.columns:
    mapeamento_sexo = {
        'F': 'Feminino',
        'Fem': 'Feminino', 
        'Feminino': 'Feminino',
        'M': 'Masculino',
        'Masc': 'Masculino',
        'Masculino': 'Masculino',
        'Outro': 'Outro'
    }
    df['sexo'] = df['sexo'].map(mapeamento_sexo)
    print("• Coluna 'sexo' padronizada")

# Padronizar outras colunas categóricas
colunas_categoricas = ['tabagismo', 'exposicao_poluicao', 'consumo_alcool', 
                      'historico_familiar', 'problema_respiratorio', 'desconforto_garganta',
                      'aperto_peito', 'doenca_pulmonar', 'descoloracao_dedos',
                      'estresse_mental', 'doenca_cronica', 'nivel_energia',
                      'fraqueza_imunologica', 'historico_tabagismo_familiar',
                      'estresse_imunologico']

for coluna in colunas_categoricas:
    if coluna in df.columns:
        # Converter para string e padronizar
        df[coluna] = df[coluna].astype(str).str.strip().str.title()
        print(f"• {coluna}: padronizada")

# =============================================
# 4. CÁLCULO DO IMC E VALIDAÇÃO
# =============================================

print("\n📊 CALCULANDO E VALIDANDO IMC...")

# Calcular IMC
df['imc_calculado'] = df['peso_kg'] / (df['altura_m'] ** 2)

# Validar valores extremos do IMC
valores_extremos = df[(df['imc_calculado'] < 10) | (df['imc_calculado'] > 60)]
if len(valores_extremos) > 0:
    print(f"⚠️ Encontrados {len(valores_extremos)} valores extremos de IMC")
    # Corrigir valores extremos
    df.loc[df['imc_calculado'] < 10, 'imc_calculado'] = 18.5  # Peso normal mínimo
    df.loc[df['imc_calculado'] > 60, 'imc_calculado'] = 35.0  # Obesidade máxima
    print("• Valores extremos corrigidos")

# Criar categorias de IMC
def categorizar_imc(imc):
    if imc < 18.5:
        return 'Abaixo do Peso'
    elif imc < 25:
        return 'Peso Normal'
    elif imc < 30:
        return 'Sobrepeso'
    else:
        return 'Obesidade'

df['categoria_imc'] = df['imc_calculado'].apply(categorizar_imc)
print("• Categorias de IMC criadas")

# =============================================
# 5. CRIAR FAIXAS ETÁRIAS
# =============================================

print("\n👥 CRIANDO FAIXAS ETÁRIAS...")

def categorizar_idade(idade):
    if idade < 30:
        return '18-29 anos'
    elif idade < 40:
        return '30-39 anos'
    elif idade < 50:
        return '40-49 anos'
    elif idade < 60:
        return '50-59 anos'
    elif idade < 70:
        return '60-69 anos'
    else:
        return '70+ anos'

df['faixa_etaria'] = df['idade'].apply(categorizar_idade)
print("• Faixas etárias criadas")

# =============================================
# 6. REMOVER DUPLICATAS
# =============================================

print("\n🔍 REMOVENDO DUPLICATAS...")

# Verificar duplicatas por nome
duplicatas_nome = df[df.duplicated(subset=['nome_paciente'], keep=False)]
if len(duplicatas_nome) > 0:
    print(f"⚠️ Encontradas {len(duplicatas_nome)} duplicatas por nome")
    # Manter apenas a primeira ocorrência
    df = df.drop_duplicates(subset=['nome_paciente'], keep='first')
    print(f"• Duplicatas removidas: {len(duplicatas_nome)} registros")

# Verificar duplicatas completas
duplicatas_completas = df[df.duplicated(keep=False)]
if len(duplicatas_completas) > 0:
    print(f"⚠️ Encontradas {len(duplicatas_completas)} duplicatas completas")
    df = df.drop_duplicates(keep='first')
    print(f"• Duplicatas completas removidas")

print(f"✅ Dataset final: {df.shape[0]} pacientes únicos")

# =============================================
# 7. CORRIGIR TIPOS DE DADOS
# =============================================

print("\n🔧 CORRIGINDO TIPOS DE DADOS...")

# Converter colunas numéricas
colunas_numericas = ['idade', 'peso_kg', 'altura_m', 'saturacao_oxigenio', 'imc_calculado']
for coluna in colunas_numericas:
    if coluna in df.columns:
        df[coluna] = pd.to_numeric(df[coluna], errors='coerce')
        print(f"• {coluna}: convertida para numérico")

# Converter colunas categóricas
colunas_categoricas = ['sexo', 'risco_cancer_pulmao', 'categoria_imc', 'faixa_etaria'] + colunas_categoricas
for coluna in colunas_categoricas:
    if coluna in df.columns:
        df[coluna] = df[coluna].astype('category')
        print(f"• {coluna}: convertida para categórica")

# =============================================
# 8. CRIAR COLUNAS CALCULADAS PARA POWER BI
# =============================================

print("\n📈 CRIANDO COLUNAS CALCULADAS...")

# Score de risco (0-100)
def calcular_score_risco(row):
    score = 0
    
    # Fatores de risco principais
    if row['tabagismo'] == 'Sim':
        score += 30
    if row['exposicao_poluicao'] == 'Alta':
        score += 25
    elif row['exposicao_poluicao'] == 'Média':
        score += 15
    if row['historico_familiar'] == 'Sim':
        score += 20
    if row['problema_respiratorio'] == 'Sim':
        score += 15
    
    # Fatores secundários
    if row['idade'] > 60:
        score += 10
    elif row['idade'] > 50:
        score += 5
    if row['imc_calculado'] > 30:
        score += 10
    elif row['imc_calculado'] > 25:
        score += 5
    if row['saturacao_oxigenio'] < 95:
        score += 10
    
    return min(score, 100)  # Limitar a 100

df['score_risco'] = df.apply(calcular_score_risco, axis=1)

# Categorizar score de risco
def categorizar_score(score):
    if score < 30:
        return 'Baixo Risco'
    elif score < 60:
        return 'Médio Risco'
    else:
        return 'Alto Risco'

df['categoria_score'] = df['score_risco'].apply(categorizar_score)

print("• Score de risco calculado (0-100)")
print("• Categorias de score criadas")

# =============================================
# 9. SALVAR DADOS TRATADOS
# =============================================

print("\n💾 SALVANDO DADOS TRATADOS...")

# Salvar dados tratados para Power BI
df.to_csv('dados_tratados_powerbi.csv', index=False, encoding='utf-8')
print("✅ Dados salvos em 'dados_tratados_powerbi.csv'")

# Salvar resumo dos dados
resumo = {
    'total_pacientes': len(df),
    'colunas': len(df.columns),
    'distribuicao_risco': df['risco_cancer_pulmao'].value_counts().to_dict(),
    'distribuicao_sexo': df['sexo'].value_counts().to_dict(),
    'idade_media': df['idade'].mean(),
    'imc_medio': df['imc_calculado'].mean(),
    'saturacao_media': df['saturacao_oxigenio'].mean()
}

print("\n📊 RESUMO DOS DADOS TRATADOS:")
print("=" * 40)
print(f"• Total de pacientes: {resumo['total_pacientes']}")
print(f"• Total de colunas: {resumo['colunas']}")
print(f"• Idade média: {resumo['idade_media']:.1f} anos")
print(f"• IMC médio: {resumo['imc_medio']:.1f}")
print(f"• Saturação média: {resumo['saturacao_media']:.1f}%")
print(f"• Distribuição por risco:")
for categoria, count in resumo['distribuicao_risco'].items():
    percentual = (count / resumo['total_pacientes']) * 100
    print(f"  - {categoria}: {count} ({percentual:.1f}%)")

# =============================================
# 10. CRIAR ARQUIVO DE CONFIGURAÇÃO POWER BI
# =============================================

print("\n📋 CRIANDO ARQUIVO DE CONFIGURAÇÃO POWER BI...")

config_powerbi = """
# CONFIGURAÇÃO POWER BI - ANÁLISE DE RISCO DE CÂNCER DE PULMÃO

## 📊 DATASET PREPARADO
- Arquivo: dados_tratados_powerbi.csv
- Total de pacientes: {total_pacientes}
- Colunas: {colunas}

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
""".format(
    total_pacientes=resumo['total_pacientes'],
    colunas=resumo['colunas']
)

with open('configuracao_powerbi.md', 'w', encoding='utf-8') as f:
    f.write(config_powerbi)

print("✅ Arquivo de configuração criado: 'configuracao_powerbi.md'")

print("\n🎉 PREPARAÇÃO CONCLUÍDA COM SUCESSO!")
print("=" * 60)
print("📁 Arquivos criados:")
print("• dados_tratados_powerbi.csv - Dataset tratado")
print("• configuracao_powerbi.md - Configuração Power BI")
print("\n🚀 Próximos passos:")
print("1. Abrir Power BI Desktop")
print("2. Importar 'dados_tratados_powerbi.csv'")
print("3. Seguir configuração em 'configuracao_powerbi.md'")
print("4. Criar visualizações sugeridas")
print("5. Montar dashboard com paleta de cores")
