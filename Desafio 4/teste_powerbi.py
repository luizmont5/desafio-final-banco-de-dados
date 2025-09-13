import pandas as pd
import numpy as np

print("🚀 TESTE POWER BI - CARREGANDO DADOS")
print("=" * 50)

# Carregar dados
df = pd.read_csv('../Desafio 3/dados_tratados_desafio3.csv')
print(f"✅ Dados carregados: {df.shape[0]} pacientes, {df.shape[1]} colunas")

# Mostrar primeiras linhas
print("\n📋 Primeiras 5 linhas:")
print(df.head())

# Mostrar colunas disponíveis
print("\n📊 Colunas disponíveis:")
for i, col in enumerate(df.columns):
    print(f"{i+1:2d}. {col}")

# Tratar valores nulos
print("\n🧹 TRATANDO VALORES NULOS...")
colunas_nulas = df.columns[df.isnull().any()].tolist()
print(f"Colunas com valores nulos: {colunas_nulas}")

# Preencher valores nulos
for coluna in colunas_nulas:
    if df[coluna].dtype in ['object', 'category']:
        moda = df[coluna].mode()[0] if not df[coluna].mode().empty else 'Não Informado'
        df[coluna] = df[coluna].fillna(moda)
        print(f"• {coluna}: preenchida com moda '{moda}'")
    else:
        media = df[coluna].mean()
        df[coluna] = df[coluna].fillna(media)
        print(f"• {coluna}: preenchida com média {media:.2f}")

# Calcular IMC se não existir
if 'imc_calculado' not in df.columns and 'peso_kg' in df.columns and 'altura_m' in df.columns:
    df['imc_calculado'] = df['peso_kg'] / (df['altura_m'] ** 2)
    print("• IMC calculado")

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

if 'imc_calculado' in df.columns:
    df['categoria_imc'] = df['imc_calculado'].apply(categorizar_imc)
    print("• Categorias de IMC criadas")

# Criar faixas etárias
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

# Salvar dados tratados
df.to_csv('dados_tratados_powerbi.csv', index=False, encoding='utf-8')
print("\n✅ Dados salvos em 'dados_tratados_powerbi.csv'")

# Mostrar resumo
print("\n📊 RESUMO DOS DADOS TRATADOS:")
print("=" * 40)
print(f"• Total de pacientes: {len(df)}")
print(f"• Total de colunas: {len(df.columns)}")
print(f"• Idade média: {df['idade'].mean():.1f} anos")
if 'imc_calculado' in df.columns:
    print(f"• IMC médio: {df['imc_calculado'].mean():.1f}")
if 'saturacao_oxigenio' in df.columns:
    print(f"• Saturação média: {df['saturacao_oxigenio'].mean():.1f}%")
if 'risco_cancer_pulmao' in df.columns:
    print(f"• Distribuição por risco:")
    for categoria, count in df['risco_cancer_pulmao'].value_counts().items():
        percentual = (count / len(df)) * 100
        print(f"  - {categoria}: {count} ({percentual:.1f}%)")

print("\n🎉 PREPARAÇÃO CONCLUÍDA COM SUCESSO!")
print("=" * 60)
print("📁 Arquivo criado: dados_tratados_powerbi.csv")
print("\n🚀 Próximos passos:")
print("1. Abrir Power BI Desktop")
print("2. Importar 'dados_tratados_powerbi.csv'")
print("3. Seguir guia_visualizacoes_powerbi.md")
