import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Carregar dados
df = pd.read_csv('dados_tratados_desafio3.csv')
print(f"Dados carregados: {len(df)} pacientes")

# Análise NumPy
imc_values = df['imc_calculado'].dropna()
media_imc = np.mean(imc_values)
desvio_imc = np.std(imc_values)

print(f"IMC médio: {media_imc:.2f} kg/m²")
print(f"Desvio padrão: {desvio_imc:.2f} kg/m²")

# Gráfico simples
plt.figure(figsize=(10, 6))
df['categoria_imc'].value_counts().plot(kind='bar', color=['#2E86AB', '#A23B72', '#F18F01', '#C73E1D'])
plt.title('Distribuição do IMC')
plt.xlabel('Categoria de IMC')
plt.ylabel('Número de Pacientes')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('grafico_imc_basico.png', dpi=300, bbox_inches='tight')
plt.close()

print("Gráfico salvo como grafico_imc_basico.png")
print("Processo concluído!")
