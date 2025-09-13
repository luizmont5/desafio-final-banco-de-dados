import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

print("🚀 GERANDO GRÁFICOS DO DESAFIO 4")
print("=" * 50)

# Carregar dados
df = pd.read_csv('dados_tratados_powerbi.csv')
print(f"✅ Dados carregados: {len(df)} pacientes")

# Configurar matplotlib
plt.style.use('default')
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 12

# Cores
cores = {
    'verde': '#66BB6A',
    'vermelho': '#FF6B6B',
    'azul': '#42A5F5',
    'rosa': '#EC407A',
    'amarelo': '#FFCA28',
    'laranja': '#FF9800',
    'cinza': '#90A4AE'
}

# GRÁFICO 1: Distribuição do Risco
print("📊 Criando Gráfico 1...")
plt.figure(figsize=(10, 6))
dist_risco = df['risco_cancer_pulmao'].value_counts()
plt.bar(dist_risco.index, dist_risco.values, color=[cores['verde'], cores['vermelho']])
plt.title('Distribuição do Risco de Câncer de Pulmão', fontsize=16, fontweight='bold')
plt.ylabel('Número de Pacientes')
for i, v in enumerate(dist_risco.values):
    plt.text(i, v + 5, str(v), ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('grafico1_distribuicao_risco.png', dpi=300, bbox_inches='tight')
plt.close()

# GRÁFICO 2: Distribuição por Sexo
print("📊 Criando Gráfico 2...")
plt.figure(figsize=(10, 6))
dist_sexo = df['sexo'].value_counts()
plt.pie(dist_sexo.values, labels=dist_sexo.index, autopct='%1.1f%%', 
        colors=[cores['azul'], cores['rosa'], cores['cinza']])
plt.title('Distribuição por Sexo', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('grafico2_distribuicao_sexo.png', dpi=300, bbox_inches='tight')
plt.close()

# GRÁFICO 3: IMC por Faixa Etária
print("📊 Criando Gráfico 3...")
plt.figure(figsize=(12, 6))
imc_por_faixa = df.groupby('faixa_etaria')['imc_calculado'].mean()
plt.plot(imc_por_faixa.index, imc_por_faixa.values, marker='o', linewidth=3, markersize=8)
plt.title('IMC Médio por Faixa Etária', fontsize=16, fontweight='bold')
plt.xlabel('Faixa Etária')
plt.ylabel('IMC Médio')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('grafico3_imc_faixa_etaria.png', dpi=300, bbox_inches='tight')
plt.close()

# GRÁFICO 4: Categorias de IMC
print("📊 Criando Gráfico 4...")
plt.figure(figsize=(10, 6))
dist_imc = df['categoria_imc'].value_counts()
plt.bar(dist_imc.index, dist_imc.values, 
        color=[cores['verde'], cores['amarelo'], cores['laranja'], cores['vermelho']])
plt.title('Distribuição por Categoria de IMC', fontsize=16, fontweight='bold')
plt.ylabel('Número de Pacientes')
plt.xticks(rotation=45)
for i, v in enumerate(dist_imc.values):
    plt.text(i, v + 2, str(v), ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('grafico4_categorias_imc.png', dpi=300, bbox_inches='tight')
plt.close()

# GRÁFICO 5: Dispersão Idade vs IMC
print("📊 Criando Gráfico 5...")
plt.figure(figsize=(12, 8))
for risco in df['risco_cancer_pulmao'].unique():
    dados = df[df['risco_cancer_pulmao'] == risco]
    cor = cores['verde'] if risco == 'Sem Risco' else cores['vermelho']
    plt.scatter(dados['idade'], dados['imc_calculado'], 
               c=cor, alpha=0.6, label=risco, s=50)
plt.title('Correlação: Idade vs IMC', fontsize=16, fontweight='bold')
plt.xlabel('Idade (anos)')
plt.ylabel('IMC')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('grafico5_dispersao_idade_imc.png', dpi=300, bbox_inches='tight')
plt.close()

# GRÁFICO 6: Score de Risco
print("📊 Criando Gráfico 6...")
plt.figure(figsize=(10, 6))
dist_score = df['categoria_score'].value_counts()
plt.bar(dist_score.index, dist_score.values, 
        color=[cores['verde'], cores['amarelo'], cores['vermelho']])
plt.title('Distribuição por Score de Risco', fontsize=16, fontweight='bold')
plt.ylabel('Número de Pacientes')
plt.xticks(rotation=45)
for i, v in enumerate(dist_score.values):
    plt.text(i, v + 2, str(v), ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('grafico6_score_risco.png', dpi=300, bbox_inches='tight')
plt.close()

# DASHBOARD COMPLETO
print("📊 Criando Dashboard Completo...")
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('DASHBOARD - ANÁLISE DE RISCO DE CÂNCER DE PULMÃO', 
             fontsize=20, fontweight='bold', y=0.95)

# Gráfico 1
dist_risco = df['risco_cancer_pulmao'].value_counts()
axes[0,0].bar(dist_risco.index, dist_risco.values, color=[cores['verde'], cores['vermelho']])
axes[0,0].set_title('Distribuição do Risco', fontweight='bold')
axes[0,0].set_ylabel('Pacientes')

# Gráfico 2
dist_sexo = df['sexo'].value_counts()
axes[0,1].pie(dist_sexo.values, labels=dist_sexo.index, autopct='%1.1f%%',
              colors=[cores['azul'], cores['rosa'], cores['cinza']])
axes[0,1].set_title('Distribuição por Sexo', fontweight='bold')

# Gráfico 3
imc_por_faixa = df.groupby('faixa_etaria')['imc_calculado'].mean()
axes[0,2].plot(imc_por_faixa.index, imc_por_faixa.values, marker='o', linewidth=2)
axes[0,2].set_title('IMC por Faixa Etária', fontweight='bold')
axes[0,2].tick_params(axis='x', rotation=45)

# Gráfico 4
dist_imc = df['categoria_imc'].value_counts()
axes[1,0].bar(dist_imc.index, dist_imc.values, 
              color=[cores['verde'], cores['amarelo'], cores['laranja'], cores['vermelho']])
axes[1,0].set_title('Categorias de IMC', fontweight='bold')
axes[1,0].tick_params(axis='x', rotation=45)

# Gráfico 5
for risco in df['risco_cancer_pulmao'].unique():
    dados = df[df['risco_cancer_pulmao'] == risco]
    cor = cores['verde'] if risco == 'Sem Risco' else cores['vermelho']
    axes[1,1].scatter(dados['idade'], dados['imc_calculado'], 
                     c=cor, alpha=0.6, label=risco, s=30)
axes[1,1].set_title('Idade vs IMC', fontweight='bold')
axes[1,1].set_xlabel('Idade')
axes[1,1].set_ylabel('IMC')
axes[1,1].legend()

# Gráfico 6
dist_score = df['categoria_score'].value_counts()
axes[1,2].bar(dist_score.index, dist_score.values, 
              color=[cores['verde'], cores['amarelo'], cores['vermelho']])
axes[1,2].set_title('Score de Risco', fontweight='bold')
axes[1,2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('dashboard_completo_desafio4.png', dpi=300, bbox_inches='tight')
plt.close()

print("\n🎉 GRÁFICOS GERADOS COM SUCESSO!")
print("=" * 50)
print("📁 Arquivos criados:")
print("• grafico1_distribuicao_risco.png")
print("• grafico2_distribuicao_sexo.png") 
print("• grafico3_imc_faixa_etaria.png")
print("• grafico4_categorias_imc.png")
print("• grafico5_dispersao_idade_imc.png")
print("• grafico6_score_risco.png")
print("• dashboard_completo_desafio4.png")

print(f"\n📊 Resumo dos dados:")
print(f"• Total de pacientes: {len(df)}")
print(f"• Sem risco: {len(df[df['risco_cancer_pulmao'] == 'Sem Risco'])} ({len(df[df['risco_cancer_pulmao'] == 'Sem Risco'])/len(df)*100:.1f}%)")
print(f"• Com risco: {len(df[df['risco_cancer_pulmao'] == 'Risco'])} ({len(df[df['risco_cancer_pulmao'] == 'Risco'])/len(df)*100:.1f}%)")
print(f"• Idade média: {df['idade'].mean():.1f} anos")
print(f"• IMC médio: {df['imc_calculado'].mean():.1f}")
print(f"• Saturação média: {df['saturacao_oxigenio'].mean():.1f}%")
