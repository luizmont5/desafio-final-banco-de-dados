import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

print("🚀 GERANDO GRÁFICOS DO DESAFIO 3 - ANÁLISE CLÍNICA")
print("=" * 60)

# Carregar dados tratados
df = pd.read_csv('dados_tratados_desafio3.csv')
print(f"✅ Dados carregados: {len(df)} pacientes")

# Configurar matplotlib para análise clínica
plt.style.use('default')
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 11
plt.rcParams['font.family'] = 'Arial'

# Cores profissionais para análise clínica
cores_clinicas = {
    'azul_medico': '#2E86AB',
    'verde_saude': '#A23B72',
    'laranja_alerta': '#F18F01',
    'vermelho_risco': '#C73E1D',
    'cinza_neutro': '#6C757D',
    'azul_claro': '#87CEEB',
    'verde_claro': '#98FB98'
}

# ANÁLISE ESTATÍSTICA COM NUMPY
print("\n📊 ANÁLISE ESTATÍSTICA - IMC")
print("-" * 40)

# Calcular estatísticas do IMC
imc_values = df['imc_calculado'].dropna()
media_imc = np.mean(imc_values)
desvio_imc = np.std(imc_values)
mediana_imc = np.median(imc_values)
q1_imc = np.percentile(imc_values, 25)
q3_imc = np.percentile(imc_values, 75)

print(f"📈 Estatísticas do IMC:")
print(f"   • Média: {media_imc:.2f} kg/m²")
print(f"   • Desvio Padrão: {desvio_imc:.2f} kg/m²")
print(f"   • Mediana: {mediana_imc:.2f} kg/m²")
print(f"   • Q1 (25%): {q1_imc:.2f} kg/m²")
print(f"   • Q3 (75%): {q3_imc:.2f} kg/m²")
print(f"   • Mínimo: {np.min(imc_values):.2f} kg/m²")
print(f"   • Máximo: {np.max(imc_values):.2f} kg/m²")

# Análise de risco
risco_alto = len(df[df['risco_cancer_pulmao'] == 'Risco'])
risco_baixo = len(df[df['risco_cancer_pulmao'] == 'Sem Risco'])
total_pacientes = len(df)

print(f"\n🎯 Análise de Risco:")
print(f"   • Pacientes com RISCO: {risco_alto} ({risco_alto/total_pacientes*100:.1f}%)")
print(f"   • Pacientes SEM RISCO: {risco_baixo} ({risco_baixo/total_pacientes*100:.1f}%)")

# GRÁFICO 1: DISTRIBUIÇÃO DO IMC (GRÁFICO DE BARRAS)
print("\n📊 Criando Gráfico 1: Distribuição do IMC...")
plt.figure(figsize=(14, 8))

# Criar faixas de IMC para análise clínica
faixas_imc = ['< 18.5', '18.5-24.9', '25.0-29.9', '30.0-34.9', '35.0-39.9', '≥ 40.0']
categorias_imc = ['Abaixo do Peso', 'Peso Normal', 'Sobrepeso', 'Obesidade Grau I', 'Obesidade Grau II', 'Obesidade Grau III']

# Contar pacientes por faixa de IMC
contagem_imc = []
for i, categoria in enumerate(categorias_imc):
    if i < len(categorias_imc) - 1:
        if i == 0:  # Abaixo do peso
            count = len(df[df['imc_calculado'] < 18.5])
        elif i == 1:  # Peso normal
            count = len(df[(df['imc_calculado'] >= 18.5) & (df['imc_calculado'] < 25)])
        elif i == 2:  # Sobrepeso
            count = len(df[(df['imc_calculado'] >= 25) & (df['imc_calculado'] < 30)])
        elif i == 3:  # Obesidade Grau I
            count = len(df[(df['imc_calculado'] >= 30) & (df['imc_calculado'] < 35)])
        elif i == 4:  # Obesidade Grau II
            count = len(df[(df['imc_calculado'] >= 35) & (df['imc_calculado'] < 40)])
    else:  # Obesidade Grau III
        count = len(df[df['imc_calculado'] >= 40])
    
    contagem_imc.append(count)

# Cores para cada categoria
cores_barras = [cores_clinicas['azul_claro'], cores_clinicas['verde_claro'], 
                cores_clinicas['laranja_alerta'], cores_clinicas['vermelho_risco'],
                cores_clinicas['vermelho_risco'], cores_clinicas['vermelho_risco']]

# Criar gráfico de barras
bars = plt.bar(faixas_imc, contagem_imc, color=cores_barras, alpha=0.8, edgecolor='black', linewidth=1)

# Adicionar valores nas barras
for i, (bar, count) in enumerate(zip(bars, contagem_imc)):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
             str(count), ha='center', va='bottom', fontweight='bold', fontsize=10)

# Adicionar linhas de referência clínica
plt.axvline(x=1.5, color='green', linestyle='--', alpha=0.7, label='Limite Peso Normal')
plt.axvline(x=2.5, color='orange', linestyle='--', alpha=0.7, label='Limite Sobrepeso')
plt.axvline(x=3.5, color='red', linestyle='--', alpha=0.7, label='Limite Obesidade')

plt.title('DISTRIBUIÇÃO DO IMC - ANÁLISE CLÍNICA', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Faixas de IMC (kg/m²)', fontsize=12, fontweight='bold')
plt.ylabel('Número de Pacientes', fontsize=12, fontweight='bold')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3, axis='y')
plt.legend()
plt.tight_layout()
plt.savefig('grafico1_distribuicao_imc_clinica.png', dpi=300, bbox_inches='tight')
plt.close()

# GRÁFICO 2: EVOLUÇÃO DO RISCO POR IDADE (GRÁFICO DE LINHA)
print("📊 Criando Gráfico 2: Evolução do Risco por Idade...")
plt.figure(figsize=(14, 8))

# Agrupar por faixa etária e calcular percentual de risco
faixas_etarias = ['18-29', '30-39', '40-49', '50-59', '60-69', '70+']
percentual_risco = []

for faixa in faixas_etarias:
    pacientes_faixa = df[df['faixa_etaria'] == f'{faixa} anos']
    if len(pacientes_faixa) > 0:
        risco_faixa = len(pacientes_faixa[pacientes_faixa['risco_cancer_pulmao'] == 'Risco'])
        percentual = (risco_faixa / len(pacientes_faixa)) * 100
        percentual_risco.append(percentual)
    else:
        percentual_risco.append(0)

# Criar gráfico de linha
plt.plot(faixas_etarias, percentual_risco, marker='o', linewidth=3, markersize=8, 
         color=cores_clinicas['vermelho_risco'], markerfacecolor='white', 
         markeredgewidth=2, markeredgecolor=cores_clinicas['vermelho_risco'])

# Adicionar valores nos pontos
for i, (faixa, percentual) in enumerate(zip(faixas_etarias, percentual_risco)):
    plt.annotate(f'{percentual:.1f}%', (i, percentual), 
                textcoords="offset points", xytext=(0,10), ha='center', 
                fontweight='bold', fontsize=10)

# Adicionar área de risco
plt.fill_between(faixas_etarias, percentual_risco, alpha=0.3, color=cores_clinicas['vermelho_risco'])

plt.title('EVOLUÇÃO DO RISCO DE CÂNCER POR FAIXA ETÁRIA', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Faixa Etária (anos)', fontsize=12, fontweight='bold')
plt.ylabel('Percentual de Pacientes com Risco (%)', fontsize=12, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.ylim(0, max(percentual_risco) * 1.2)
plt.tight_layout()
plt.savefig('grafico2_evolucao_risco_idade.png', dpi=300, bbox_inches='tight')
plt.close()

# GRÁFICO 3: ANÁLISE MULTIVARIADA - SCATTER PLOT
print("📊 Criando Gráfico 3: Análise Multivariada...")
plt.figure(figsize=(14, 10))

# Criar scatter plot: Idade vs IMC, colorido por risco
risco_alto = df[df['risco_cancer_pulmao'] == 'Risco']
risco_baixo = df[df['risco_cancer_pulmao'] == 'Sem Risco']

plt.scatter(risco_baixo['idade'], risco_baixo['imc_calculado'], 
           c=cores_clinicas['azul_medico'], alpha=0.6, s=60, 
           label='Sem Risco', edgecolors='black', linewidth=0.5)

plt.scatter(risco_alto['idade'], risco_alto['imc_calculado'], 
           c=cores_clinicas['vermelho_risco'], alpha=0.8, s=80, 
           label='Com Risco', edgecolors='black', linewidth=0.5)

# Adicionar linhas de referência clínica
plt.axhline(y=25, color='orange', linestyle='--', alpha=0.7, label='Limite Sobrepeso')
plt.axhline(y=30, color='red', linestyle='--', alpha=0.7, label='Limite Obesidade')
plt.axvline(x=50, color='gray', linestyle=':', alpha=0.7, label='Idade 50 anos')

plt.title('ANÁLISE MULTIVARIADA: IDADE vs IMC', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Idade (anos)', fontsize=12, fontweight='bold')
plt.ylabel('IMC (kg/m²)', fontsize=12, fontweight='bold')
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('grafico3_analise_multivariada.png', dpi=300, bbox_inches='tight')
plt.close()

# GRÁFICO 4: DISTRIBUIÇÃO DE FATORES DE RISCO
print("📊 Criando Gráfico 4: Fatores de Risco...")
plt.figure(figsize=(16, 10))

# Análise de fatores de risco
fatores_risco = {
    'Tabagismo': len(df[df['tabagismo'] == 'Sim']),
    'Exposição Poluição': len(df[df['exposicao_poluicao'] == 'Alta']),
    'Histórico Familiar': len(df[df['historico_familiar'] == 'Sim']),
    'Problema Respiratório': len(df[df['problema_respiratorio'] == 'Sim']),
    'Doença Pulmonar': len(df[df['doenca_pulmonar'] == 'Sim']),
    'Estresse Mental': len(df[df['estresse_mental'] == 'Alto']),
    'Doença Crônica': len(df[df['doenca_cronica'] == 'Sim'])
}

# Criar gráfico de barras horizontais
fatores = list(fatores_risco.keys())
valores = list(fatores_risco.values())

# Ordenar por valor
sorted_data = sorted(zip(fatores, valores), key=lambda x: x[1], reverse=True)
fatores_ordenados = [x[0] for x in sorted_data]
valores_ordenados = [x[1] for x in sorted_data]

# Cores baseadas no nível de risco
cores_fatores = [cores_clinicas['vermelho_risco'] if v > 50 else 
                cores_clinicas['laranja_alerta'] if v > 30 else 
                cores_clinicas['azul_medico'] for v in valores_ordenados]

bars = plt.barh(fatores_ordenados, valores_ordenados, color=cores_fatores, alpha=0.8)

# Adicionar valores nas barras
for i, (bar, valor) in enumerate(zip(bars, valores_ordenados)):
    plt.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2, 
             str(valor), ha='left', va='center', fontweight='bold', fontsize=10)

plt.title('DISTRIBUIÇÃO DE FATORES DE RISCO', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Número de Pacientes', fontsize=12, fontweight='bold')
plt.ylabel('Fatores de Risco', fontsize=12, fontweight='bold')
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('grafico4_fatores_risco.png', dpi=300, bbox_inches='tight')
plt.close()

# DASHBOARD CLÍNICO COMPLETO
print("📊 Criando Dashboard Clínico Completo...")
fig, axes = plt.subplots(2, 2, figsize=(20, 16))
fig.suptitle('DASHBOARD CLÍNICO - ANÁLISE DE RISCO DE CÂNCER DE PULMÃO', 
             fontsize=20, fontweight='bold', y=0.95)

# Gráfico 1 - Distribuição IMC
bars1 = axes[0,0].bar(faixas_imc, contagem_imc, color=cores_barras, alpha=0.8)
axes[0,0].set_title('Distribuição do IMC', fontweight='bold', fontsize=14)
axes[0,0].set_ylabel('Número de Pacientes')
axes[0,0].tick_params(axis='x', rotation=45)
for bar, count in zip(bars1, contagem_imc):
    axes[0,0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                   str(count), ha='center', va='bottom', fontweight='bold')

# Gráfico 2 - Evolução do Risco
axes[0,1].plot(faixas_etarias, percentual_risco, marker='o', linewidth=3, markersize=8,
               color=cores_clinicas['vermelho_risco'])
axes[0,1].set_title('Evolução do Risco por Idade', fontweight='bold', fontsize=14)
axes[0,1].set_ylabel('Percentual com Risco (%)')
axes[0,1].grid(True, alpha=0.3)
for i, percentual in enumerate(percentual_risco):
    axes[0,1].annotate(f'{percentual:.1f}%', (i, percentual), 
                      textcoords="offset points", xytext=(0,10), ha='center')

# Gráfico 3 - Análise Multivariada
axes[1,0].scatter(risco_baixo['idade'], risco_baixo['imc_calculado'], 
                 c=cores_clinicas['azul_medico'], alpha=0.6, s=40, label='Sem Risco')
axes[1,0].scatter(risco_alto['idade'], risco_alto['imc_calculado'], 
                 c=cores_clinicas['vermelho_risco'], alpha=0.8, s=60, label='Com Risco')
axes[1,0].set_title('Idade vs IMC', fontweight='bold', fontsize=14)
axes[1,0].set_xlabel('Idade (anos)')
axes[1,0].set_ylabel('IMC (kg/m²)')
axes[1,0].legend()
axes[1,0].grid(True, alpha=0.3)

# Gráfico 4 - Fatores de Risco
bars4 = axes[1,1].barh(fatores_ordenados, valores_ordenados, color=cores_fatores, alpha=0.8)
axes[1,1].set_title('Fatores de Risco', fontweight='bold', fontsize=14)
axes[1,1].set_xlabel('Número de Pacientes')
for bar, valor in zip(bars4, valores_ordenados):
    axes[1,1].text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2, 
                   str(valor), ha='left', va='center', fontweight='bold')

plt.tight_layout()
plt.savefig('dashboard_clinico_completo_desafio3.png', dpi=300, bbox_inches='tight')
plt.close()

# RELATÓRIO CLÍNICO FINAL
print("\n🎉 GRÁFICOS GERADOS COM SUCESSO!")
print("=" * 60)
print("📁 Arquivos criados:")
print("• grafico1_distribuicao_imc_clinica.png")
print("• grafico2_evolucao_risco_idade.png") 
print("• grafico3_analise_multivariada.png")
print("• grafico4_fatores_risco.png")
print("• dashboard_clinico_completo_desafio3.png")

print(f"\n📊 RELATÓRIO CLÍNICO FINAL:")
print(f"   • Total de pacientes analisados: {total_pacientes}")
print(f"   • Pacientes com RISCO ALTO: {risco_alto} ({risco_alto/total_pacientes*100:.1f}%)")
print(f"   • Pacientes SEM RISCO: {risco_baixo} ({risco_baixo/total_pacientes*100:.1f}%)")
print(f"   • IMC médio da população: {media_imc:.2f} ± {desvio_imc:.2f} kg/m²")
print(f"   • Faixa etária de maior risco: {faixas_etarias[percentual_risco.index(max(percentual_risco))]} anos")
print(f"   • Fator de risco mais prevalente: {fatores_ordenados[0]} ({valores_ordenados[0]} pacientes)")

print(f"\n🎯 RECOMENDAÇÕES CLÍNICAS:")
print(f"   • Monitoramento intensivo para pacientes com IMC > 30 kg/m²")
print(f"   • Triagem prioritária para faixa etária {faixas_etarias[percentual_risco.index(max(percentual_risco))]} anos")
print(f"   • Implementar programa de prevenção para {fatores_ordenados[0].lower()}")
print(f"   • Acompanhamento regular para {risco_alto} pacientes de alto risco")

print("\n✅ Análise clínica concluída com sucesso!")
