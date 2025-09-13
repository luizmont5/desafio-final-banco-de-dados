import pandas as pd
import numpy as np

print("🚀 TESTE SIMPLES - CARREGANDO DADOS")
print("=" * 50)

# Carregar dados
df = pd.read_csv('pneumologista_joao_pacientes.csv')
print(f"✅ Dados carregados: {df.shape[0]} pacientes, {df.shape[1]} colunas")

# Mostrar primeiras linhas
print("\n📋 Primeiras 5 linhas:")
print(df.head())

# Mostrar informações básicas
print("\n📊 Informações do dataset:")
print(df.info())

# Salvar dados tratados
df.to_csv('dados_tratados_desafio3.csv', index=False, encoding='utf-8')
print("\n✅ Dados salvos em 'dados_tratados_desafio3.csv'")

print("\n🎉 TESTE CONCLUÍDO!")
