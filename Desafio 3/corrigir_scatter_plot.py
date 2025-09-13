import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

print("🔧 CORRIGINDO GRÁFICO SCATTER PLOT - IDADE vs IMC")
print("=" * 60)

# Carregar dados tratados
df = pd.read_csv('dados_tratados_desafio3.csv')
print(f"✅ Dados carregados: {len(df)} pacientes")

# Configurar matplotlib para alta qualidade
plt.style.use('default')
plt.rcParams['figure.figsize'] = (16, 12)
plt.rcParams['font.size'] = 12
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['axes.linewidth'] = 1.5
plt.rcParams['grid.alpha'] = 0.3

# Cores profissionais para análise clínica
cores_clinicas = {
    'azul_medico': '#2E86AB',
    'verde_saude': '#28A745',
    'laranja_alerta': '#FF8C00',
    'vermelho_risco': '#DC3545',
    'cinza_neutro': '#6C757D',
    'azul_claro': '#87CEEB',
    'verde_claro': '#98FB98',
    'roxo_analise': '#6F42C1'
}

# Separar dados por risco
risco_alto = df[df['risco_cancer_pulmao'] == 'Risco']
risco_baixo = df[df['risco_cancer_pulmao'] == 'Sem Risco']

print(f"📊 Pacientes com risco: {len(risco_alto)}")
print(f"📊 Pacientes sem risco: {len(risco_baixo)}")

# Criar figura com subplots
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 14))
fig.suptitle('ANÁLISE MULTIVARIADA: IDADE vs IMC - ANÁLISE CLÍNICA COMPLETA', 
             fontsize=18, fontweight='bold', y=0.95)

# GRÁFICO 1: SCATTER PLOT PRINCIPAL
print("📊 Criando scatter plot principal...")

# Scatter plot para pacientes sem risco
scatter1 = ax1.scatter(risco_baixo['idade'], risco_baixo['imc_calculado'], 
                      c=cores_clinicas['azul_medico'], alpha=0.7, s=80, 
                      label='Sem Risco', edgecolors='white', linewidth=1.5)

# Scatter plot para pacientes com risco
scatter2 = ax1.scatter(risco_alto['idade'], risco_alto['imc_calculado'], 
                      c=cores_clinicas['vermelho_risco'], alpha=0.8, s=100, 
                      label='Com Risco', edgecolors='white', linewidth=1.5)

# Adicionar linhas de referência clínica
ax1.axhline(y=18.5, color='green', linestyle='--', alpha=0.7, linewidth=2, label='Limite Abaixo do Peso')
ax1.axhline(y=25, color='orange', linestyle='--', alpha=0.7, linewidth=2, label='Limite Sobrepeso')
ax1.axhline(y=30, color='red', linestyle='--', alpha=0.7, linewidth=2, label='Limite Obesidade')
ax1.axvline(x=50, color='gray', linestyle=':', alpha=0.7, linewidth=2, label='Idade 50 anos')

# Adicionar linha de tendência
z = np.polyfit(df['idade'], df['imc_calculado'], 1)
p = np.poly1d(z)
ax1.plot(df['idade'], p(df['idade']), "purple", linestyle='-', alpha=0.8, linewidth=3, label='Tendência Geral')

# Configurar gráfico principal
ax1.set_title('DISTRIBUIÇÃO: IDADE vs IMC POR RISCO DE CÂNCER', fontsize=16, fontweight='bold', pad=20)
ax1.set_xlabel('Idade (anos)', fontsize=14, fontweight='bold')
ax1.set_ylabel('IMC (kg/m²)', fontsize=14, fontweight='bold')
ax1.legend(fontsize=12, loc='upper right')
ax1.grid(True, alpha=0.3)
ax1.set_xlim(15, 90)
ax1.set_ylim(10, 50)

# Adicionar estatísticas no gráfico
stats_text = f"""
ESTATÍSTICAS:
• Total de pacientes: {len(df)}
• Com risco: {len(risco_alto)} ({len(risco_alto)/len(df)*100:.1f}%)
• Sem risco: {len(risco_baixo)} ({len(risco_baixo)/len(df)*100:.1f}%)
• IMC médio: {df['imc_calculado'].mean():.1f} kg/m²
• Idade média: {df['idade'].mean():.1f} anos
• Correlação Idade-IMC: {df['idade'].corr(df['imc_calculado']):.3f}
"""
ax1.text(0.02, 0.98, stats_text, transform=ax1.transAxes, fontsize=10,
         verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

# GRÁFICO 2: ANÁLISE POR FAIXAS ETÁRIAS
print("📊 Criando análise por faixas etárias...")

# Calcular estatísticas por faixa etária
faixas_etarias = df['faixa_etaria'].unique()
faixas_ordenadas = sorted(faixas_etarias, key=lambda x: int(x.split('-')[0].split('+')[0]))

imc_medio_por_faixa = []
risco_por_faixa = []
faixas_limpas = []

for faixa in faixas_ordenadas:
    pacientes_faixa = df[df['faixa_etaria'] == faixa]
    if len(pacientes_faixa) > 0:
        imc_medio = pacientes_faixa['imc_calculado'].mean()
        risco_count = len(pacientes_faixa[pacientes_faixa['risco_cancer_pulmao'] == 'Risco'])
        risco_percent = (risco_count / len(pacientes_faixa)) * 100
        
        imc_medio_por_faixa.append(imc_medio)
        risco_por_faixa.append(risco_percent)
        faixas_limpas.append(faixa.replace(' anos', ''))

# Criar gráfico de barras duplas
x = np.arange(len(faixas_limpas))
width = 0.35

bars1 = ax2.bar(x - width/2, imc_medio_por_faixa, width, label='IMC Médio (kg/m²)', 
                color=cores_clinicas['azul_medico'], alpha=0.8)

# Criar eixo secundário para percentual de risco
ax2_twin = ax2.twinx()
bars2 = ax2_twin.bar(x + width/2, risco_por_faixa, width, label='% com Risco', 
                     color=cores_clinicas['vermelho_risco'], alpha=0.8)

# Configurar gráfico de barras
ax2.set_title('IMC MÉDIO E PERCENTUAL DE RISCO POR FAIXA ETÁRIA', fontsize=16, fontweight='bold', pad=20)
ax2.set_xlabel('Faixa Etária (anos)', fontsize=14, fontweight='bold')
ax2.set_ylabel('IMC Médio (kg/m²)', fontsize=14, fontweight='bold', color=cores_clinicas['azul_medico'])
ax2_twin.set_ylabel('Percentual com Risco (%)', fontsize=14, fontweight='bold', color=cores_clinicas['vermelho_risco'])

ax2.set_xticks(x)
ax2.set_xticklabels(faixas_limpas, rotation=45)
ax2.grid(True, alpha=0.3, axis='y')

# Adicionar valores nas barras
for i, (bar1, bar2, imc, risco) in enumerate(zip(bars1, bars2, imc_medio_por_faixa, risco_por_faixa)):
    ax2.text(bar1.get_x() + bar1.get_width()/2, bar1.get_height() + 0.2, 
             f'{imc:.1f}', ha='center', va='bottom', fontweight='bold', fontsize=10)
    ax2_twin.text(bar2.get_x() + bar2.get_width()/2, bar2.get_height() + 0.5, 
                  f'{risco:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=10)

# Adicionar legendas
lines1, labels1 = ax2.get_legend_handles_labels()
lines2, labels2 = ax2_twin.get_legend_handles_labels()
ax2.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=12)

# Ajustar layout
plt.tight_layout()
plt.subplots_adjust(top=0.92)

# Salvar gráfico
plt.savefig('grafico3_idade_imc_scatter.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()

print("✅ Gráfico scatter plot corrigido e salvo!")

# GRÁFICO ADICIONAL: HEATMAP DE CORRELAÇÃO
print("📊 Criando heatmap de correlação...")
plt.figure(figsize=(12, 10))

# Selecionar variáveis numéricas para correlação
variaveis_numericas = ['idade', 'imc_calculado', 'saturacao_oxigenio', 'score_risco']
correlation_matrix = df[variaveis_numericas].corr()

# Criar heatmap
mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
sns.heatmap(correlation_matrix, mask=mask, annot=True, cmap='RdYlBu_r', center=0,
            square=True, linewidths=0.5, cbar_kws={"shrink": 0.8}, fmt='.3f')

plt.title('MATRIZ DE CORRELAÇÃO - VARIÁVEIS NUMÉRICAS', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('heatmap_correlacao_desafio3.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()

print("✅ Heatmap de correlação salvo!")

print("\n🎉 GRÁFICOS CORRIGIDOS E COMPLETOS!")
print("=" * 60)
print("📁 Arquivos gerados:")
print("• grafico3_idade_imc_scatter.png - Scatter plot completo com análise")
print("• heatmap_correlacao_desafio3.png - Matriz de correlação")

print(f"\n📊 RESUMO DA ANÁLISE:")
print(f"   • Correlação Idade-IMC: {df['idade'].corr(df['imc_calculado']):.3f}")
print(f"   • Faixa etária com maior IMC médio: {faixas_limpas[imc_medio_por_faixa.index(max(imc_medio_por_faixa))]} ({max(imc_medio_por_faixa):.1f} kg/m²)")
print(f"   • Faixa etária com maior risco: {faixas_limpas[risco_por_faixa.index(max(risco_por_faixa))]} ({max(risco_por_faixa):.1f}%)")
print(f"   • Pacientes com IMC > 30: {len(df[df['imc_calculado'] > 30])} ({len(df[df['imc_calculado'] > 30])/len(df)*100:.1f}%)")

print("\n✅ Correção concluída com sucesso!")
