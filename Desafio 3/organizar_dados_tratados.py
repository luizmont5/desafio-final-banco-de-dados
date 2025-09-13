# =============================================
# ORGANIZAÇÃO DOS DADOS TRATADOS - DESAFIO 3
# Análise de Risco de Câncer de Pulmão
# =============================================

import pandas as pd
import numpy as np

print("🚀 ORGANIZANDO DADOS TRATADOS - DESAFIO 3")
print("=" * 60)

# =============================================
# 1. CARREGAR DADOS TRATADOS
# =============================================

print("📁 Carregando dados tratados...")
df = pd.read_csv('dados_tratados_desafio3.csv')

print(f"✅ Dados carregados: {df.shape[0]} pacientes, {df.shape[1]} colunas")

# =============================================
# 2. TRATAMENTO COMPLETO DOS DADOS
# =============================================

print("\n🧹 TRATAMENTO COMPLETO DOS DADOS...")

# Tratar valores nulos restantes
print("• Tratando valores nulos...")
for coluna in df.columns:
    if df[coluna].isnull().sum() > 0:
        if df[coluna].dtype in ['object', 'category']:
            moda = df[coluna].mode()[0] if not df[coluna].mode().empty else 'Não Informado'
            df[coluna] = df[coluna].fillna(moda)
            print(f"  - {coluna}: preenchida com moda '{moda}'")
        else:
            media = df[coluna].mean()
            df[coluna] = df[coluna].fillna(media)
            print(f"  - {coluna}: preenchida com média {media:.2f}")

# Padronizar coluna sexo
print("• Padronizando coluna sexo...")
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

# Calcular IMC correto
print("• Calculando IMC correto...")
df['imc_calculado'] = df['peso_kg'] / (df['altura_m'] ** 2)

# Validar valores extremos do IMC
valores_extremos = df[(df['imc_calculado'] < 10) | (df['imc_calculado'] > 60)]
if len(valores_extremos) > 0:
    print(f"  - Corrigindo {len(valores_extremos)} valores extremos de IMC")
    df.loc[df['imc_calculado'] < 10, 'imc_calculado'] = 18.5
    df.loc[df['imc_calculado'] > 60, 'imc_calculado'] = 35.0

# =============================================
# 3. CRIAR CATEGORIAS E CLASSIFICAÇÕES
# =============================================

print("\n📊 CRIANDO CATEGORIAS E CLASSIFICAÇÕES...")

# Categorias de IMC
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

# Faixas etárias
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

# Score de risco personalizado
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
    
    return min(score, 100)

df['score_risco'] = df.apply(calcular_score_risco, axis=1)
print("• Score de risco calculado")

# Categorizar score de risco
def categorizar_score(score):
    if score < 30:
        return 'Baixo Risco'
    elif score < 60:
        return 'Médio Risco'
    else:
        return 'Alto Risco'

df['categoria_score'] = df['score_risco'].apply(categorizar_score)
print("• Categorias de score criadas")

# =============================================
# 4. REORGANIZAR COLUNAS
# =============================================

print("\n📋 REORGANIZANDO COLUNAS...")

# Definir ordem das colunas
colunas_organizadas = [
    # Identificação
    'nome_paciente',
    
    # Demográficas
    'idade',
    'faixa_etaria',
    'sexo',
    
    # Físicas
    'peso_kg',
    'altura_m',
    'imc',
    'imc_calculado',
    'categoria_imc',
    
    # Clínicas
    'saturacao_oxigenio',
    'problema_respiratorio',
    'desconforto_garganta',
    'aperto_peito',
    'doenca_pulmonar',
    
    # Fatores de risco
    'tabagismo',
    'exposicao_poluicao',
    'consumo_alcool',
    'historico_familiar',
    'historico_tabagismo_familiar',
    
    # Sintomas e condições
    'descoloracao_dedos',
    'estresse_mental',
    'doenca_cronica',
    'nivel_energia',
    'fraqueza_imunologica',
    'estresse_imunologico',
    
    # Análise de risco
    'risco_cancer_pulmao',
    'score_risco',
    'categoria_score'
]

# Reorganizar DataFrame
df_organizado = df[colunas_organizadas].copy()
print("• Colunas reorganizadas por categoria")

# =============================================
# 5. VALIDAÇÃO E LIMPEZA FINAL
# =============================================

print("\n🔍 VALIDAÇÃO E LIMPEZA FINAL...")

# Remover duplicatas
duplicatas = df_organizado.duplicated(subset=['nome_paciente']).sum()
if duplicatas > 0:
    print(f"• Removendo {duplicatas} duplicatas por nome")
    df_organizado = df_organizado.drop_duplicates(subset=['nome_paciente'], keep='first')

# Validar tipos de dados
print("• Validando tipos de dados...")
df_organizado['idade'] = pd.to_numeric(df_organizado['idade'], errors='coerce')
df_organizado['peso_kg'] = pd.to_numeric(df_organizado['peso_kg'], errors='coerce')
df_organizado['altura_m'] = pd.to_numeric(df_organizado['altura_m'], errors='coerce')
df_organizado['saturacao_oxigenio'] = pd.to_numeric(df_organizado['saturacao_oxigenio'], errors='coerce')
df_organizado['imc_calculado'] = pd.to_numeric(df_organizado['imc_calculado'], errors='coerce')
df_organizado['score_risco'] = pd.to_numeric(df_organizado['score_risco'], errors='coerce')

# =============================================
# 6. SALVAR DADOS ORGANIZADOS
# =============================================

print("\n💾 SALVANDO DADOS ORGANIZADOS...")

# Salvar dados organizados
df_organizado.to_csv('dados_tratados_desafio3.csv', index=False, encoding='utf-8')
print("✅ Dados organizados salvos em 'dados_tratados_desafio3.csv'")

# Salvar resumo estatístico
resumo = {
    'total_pacientes': len(df_organizado),
    'colunas': len(df_organizado.columns),
    'distribuicao_risco': df_organizado['risco_cancer_pulmao'].value_counts().to_dict(),
    'distribuicao_sexo': df_organizado['sexo'].value_counts().to_dict(),
    'distribuicao_imc': df_organizado['categoria_imc'].value_counts().to_dict(),
    'distribuicao_idade': df_organizado['faixa_etaria'].value_counts().to_dict(),
    'distribuicao_score': df_organizado['categoria_score'].value_counts().to_dict(),
    'idade_media': df_organizado['idade'].mean(),
    'imc_medio': df_organizado['imc_calculado'].mean(),
    'saturacao_media': df_organizado['saturacao_oxigenio'].mean(),
    'score_medio': df_organizado['score_risco'].mean()
}

print("\n📊 RESUMO DOS DADOS ORGANIZADOS:")
print("=" * 50)
print(f"• Total de pacientes: {resumo['total_pacientes']}")
print(f"• Total de colunas: {resumo['colunas']}")
print(f"• Idade média: {resumo['idade_media']:.1f} anos")
print(f"• IMC médio: {resumo['imc_medio']:.1f}")
print(f"• Saturação média: {resumo['saturacao_media']:.1f}%")
print(f"• Score médio de risco: {resumo['score_medio']:.1f}")

print(f"\n📈 Distribuição por risco:")
for categoria, count in resumo['distribuicao_risco'].items():
    percentual = (count / resumo['total_pacientes']) * 100
    print(f"  - {categoria}: {count} ({percentual:.1f}%)")

print(f"\n👥 Distribuição por sexo:")
for categoria, count in resumo['distribuicao_sexo'].items():
    percentual = (count / resumo['total_pacientes']) * 100
    print(f"  - {categoria}: {count} ({percentual:.1f}%)")

print(f"\n⚖️ Distribuição por IMC:")
for categoria, count in resumo['distribuicao_imc'].items():
    percentual = (count / resumo['total_pacientes']) * 100
    print(f"  - {categoria}: {count} ({percentual:.1f}%)")

print(f"\n🎯 Distribuição por score de risco:")
for categoria, count in resumo['distribuicao_score'].items():
    percentual = (count / resumo['total_pacientes']) * 100
    print(f"  - {categoria}: {count} ({percentual:.1f}%)")

# =============================================
# 7. CRIAR ARQUIVO DE METADADOS
# =============================================

print("\n📋 CRIANDO ARQUIVO DE METADADOS...")

metadados = f"""# METADADOS - DADOS TRATADOS DESAFIO 3
# Análise de Risco de Câncer de Pulmão - Pneumologista Dr. João

## INFORMAÇÕES GERAIS
- Total de pacientes: {resumo['total_pacientes']}
- Total de colunas: {resumo['colunas']}
- Data de criação: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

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
- Idade média: {resumo['idade_media']:.1f} anos
- IMC médio: {resumo['imc_medio']:.1f}
- Saturação média: {resumo['saturacao_media']:.1f}%
- Score médio de risco: {resumo['score_medio']:.1f}

## DISTRIBUIÇÕES
{chr(10).join([f"- {cat}: {count} ({count/resumo['total_pacientes']*100:.1f}%)" for cat, count in resumo['distribuicao_risco'].items()])}

## OBSERVAÇÕES
- Dados tratados e organizados para análise
- Valores nulos preenchidos com médias/modos apropriados
- Categorias criadas para facilitar análise
- Score de risco personalizado calculado
- Pronto para uso em Power BI e análises avançadas
"""

with open('metadados_dados_tratados.md', 'w', encoding='utf-8') as f:
    f.write(metadados)

print("✅ Metadados salvos em 'metadados_dados_tratados.md'")

print("\n🎉 ORGANIZAÇÃO CONCLUÍDA COM SUCESSO!")
print("=" * 60)
print("📁 Arquivos criados:")
print("• dados_tratados_desafio3.csv - Dados organizados")
print("• metadados_dados_tratados.md - Documentação dos dados")
print("\n🚀 Próximos passos:")
print("1. Usar dados_tratados_desafio3.csv no Desafio 4")
print("2. Consultar metadados_dados_tratados.md para referência")
print("3. Criar dashboard no Power BI")
