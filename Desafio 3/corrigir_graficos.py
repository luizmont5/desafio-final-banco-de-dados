import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

print("🔧 CORRIGINDO GRÁFICOS DO DESAFIO 3")
print("=" * 50)

# Carregar dados tratados
df = pd.read_csv('dados_tratados_desafio3.csv')
print(f"✅ Dados carregados: {len(df)} pacientes")

# Configurar matplotlib
plt.style.use('default')
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 11
plt.rcParams['font.family'] = 'Arial'

# Cores profissionais
cores_clinicas = {
    'azul_medico': '#2E86AB',
    'verde_saude': '#A23B72',
    'laranja_alerta': '#F18F01',
    'vermelho_risco': '#C73E1D',
    'cinza_neutro': '#6C757D',
    'azul_claro': '#87CEEB',
    'verde_claro': '#98FB98'
}

# GRÁFICO 2: EVOLUÇÃO DO RISCO POR IDADE (CORRIGIDO)
print("\n📊 Criando Gráfico 2: Evolução do Risco por Idade (CORRIGIDO)...")
plt.figure(figsize=(14, 8))

# Usar as faixas etárias que existem nos dados
faixas_etarias_existentes = df['faixa_etaria'].unique()
print(f"Faixas etárias encontradas: {faixas_etarias_existentes}")

# Ordenar as faixas etárias
faixas_ordenadas = sorted(faixas_etarias_existentes, key=lambda x: int(x.split('-')[0].split('+')[0]))
print(f"Faixas ordenadas: {faixas_ordenadas}")

percentual_risco = []
faixas_limpas = []

for faixa in faixas_ordenadas:
    pacientes_faixa = df[df['faixa_etaria'] == faixa]
    if len(pacientes_faixa) > 0:
        risco_faixa = len(pacientes_faixa[pacientes_faixa['risco_cancer_pulmao'] == 'Risco'])
        percentual = (risco_faixa / len(pacientes_faixa)) * 100
        percentual_risco.append(percentual)
        faixas_limpas.append(faixa.replace(' anos', ''))
        print(f"  {faixa}: {risco_faixa}/{len(pacientes_faixa)} = {percentual:.1f}%")

# Criar gráfico de linha
plt.plot(faixas_limpas, percentual_risco, marker='o', linewidth=3, markersize=8, 
         color=cores_clinicas['vermelho_risco'], markerfacecolor='white', 
         markeredgewidth=2, markeredgecolor=cores_clinicas['vermelho_risco'])

# Adicionar valores nos pontos
for i, (faixa, percentual) in enumerate(zip(faixas_limpas, percentual_risco)):
    plt.annotate(f'{percentual:.1f}%', (i, percentual), 
                textcoords="offset points", xytext=(0,10), ha='center', 
                fontweight='bold', fontsize=10)

# Adicionar área de risco
plt.fill_between(faixas_limpas, percentual_risco, alpha=0.3, color=cores_clinicas['vermelho_risco'])

plt.title('EVOLUÇÃO DO RISCO DE CÂNCER POR FAIXA ETÁRIA', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Faixa Etária (anos)', fontsize=12, fontweight='bold')
plt.ylabel('Percentual de Pacientes com Risco (%)', fontsize=12, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.ylim(0, max(percentual_risco) * 1.2)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('grafico2_evolucao_risco_idade.png', dpi=300, bbox_inches='tight')
plt.close()

print("✅ Gráfico 2 salvo: grafico2_evolucao_risco_idade.png")

# GRÁFICO 3: ANÁLISE MULTIVARIADA (CORRIGIDO)
print("\n📊 Criando Gráfico 3: Análise Multivariada (CORRIGIDO)...")
plt.figure(figsize=(14, 10))

# Criar scatter plot: Idade vs IMC, colorido por risco
risco_alto = df[df['risco_cancer_pulmao'] == 'Risco']
risco_baixo = df[df['risco_cancer_pulmao'] == 'Sem Risco']

print(f"Pacientes com risco: {len(risco_alto)}")
print(f"Pacientes sem risco: {len(risco_baixo)}")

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

print("✅ Gráfico 3 salvo: grafico3_analise_multivariada.png")

# GRÁFICO ADICIONAL: SCATTER PLOT MELHORADO
print("\n📊 Criando Gráfico Adicional: Scatter Plot Melhorado...")
plt.figure(figsize=(16, 10))

# Criar subplot com histogramas nas margens
fig, ax_main = plt.subplots(figsize=(16, 10))

# Scatter plot principal
scatter1 = ax_main.scatter(risco_baixo['idade'], risco_baixo['imc_calculado'], 
                          c=cores_clinicas['azul_medico'], alpha=0.6, s=60, 
                          label='Sem Risco', edgecolors='black', linewidth=0.5)

scatter2 = ax_main.scatter(risco_alto['idade'], risco_alto['imc_calculado'], 
                          c=cores_clinicas['vermelho_risco'], alpha=0.8, s=80, 
                          label='Com Risco', edgecolors='black', linewidth=0.5)

# Adicionar linhas de referência
ax_main.axhline(y=25, color='orange', linestyle='--', alpha=0.7, label='Limite Sobrepeso')
ax_main.axhline(y=30, color='red', linestyle='--', alpha=0.7, label='Limite Obesidade')
ax_main.axvline(x=50, color='gray', linestyle=':', alpha=0.7, label='Idade 50 anos')

# Adicionar linha de tendência
z = np.polyfit(df['idade'], df['imc_calculado'], 1)
p = np.poly1d(z)
ax_main.plot(df['idade'], p(df['idade']), "r--", alpha=0.8, linewidth=2, label='Tendência')

ax_main.set_title('ANÁLISE MULTIVARIADA: IDADE vs IMC (MELHORADO)', fontsize=16, fontweight='bold', pad=20)
ax_main.set_xlabel('Idade (anos)', fontsize=12, fontweight='bold')
ax_main.set_ylabel('IMC (kg/m²)', fontsize=12, fontweight='bold')
ax_main.legend(fontsize=11)
ax_main.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('grafico3_idade_imc_scatter.png', dpi=300, bbox_inches='tight')
plt.close()

print("✅ Gráfico adicional salvo: grafico3_idade_imc_scatter.png")

print("\n🎉 GRÁFICOS CORRIGIDOS COM SUCESSO!")
print("=" * 50)
print("📁 Arquivos atualizados:")
print("• grafico2_evolucao_risco_idade.png")
print("• grafico3_analise_multivariada.png")
print("• grafico3_idade_imc_scatter.png")

print(f"\n📊 RESUMO DOS DADOS:")
print(f"   • Total de pacientes: {len(df)}")
print(f"   • Pacientes com risco: {len(risco_alto)} ({len(risco_alto)/len(df)*100:.1f}%)")
print(f"   • Pacientes sem risco: {len(risco_baixo)} ({len(risco_baixo)/len(df)*100:.1f}%)")
print(f"   • Faixas etárias analisadas: {len(faixas_limpas)}")
print(f"   • Faixa de maior risco: {faixas_limpas[percentual_risco.index(max(percentual_risco))]} ({max(percentual_risco):.1f}%)")

print("\n✅ Correção concluída!")
