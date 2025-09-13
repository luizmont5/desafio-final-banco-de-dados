# =============================================
# GERAÇÃO DE GRÁFICOS - DESAFIO 4
# Análise de Risco de Câncer de Pulmão - Power BI Style
# =============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Rectangle
import warnings
warnings.filterwarnings('ignore')

# Configuração do matplotlib para gráficos profissionais
plt.style.use('default')
plt.rcParams['figure.figsize'] = (15, 10)
plt.rcParams['font.size'] = 12
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.grid'] = True
plt.rcParams['grid.alpha'] = 0.3

print("🚀 GERANDO GRÁFICOS DO DESAFIO 4 - POWER BI STYLE")
print("=" * 60)

# =============================================
# 1. CARREGAR DADOS TRATADOS
# =============================================

print("📁 Carregando dados tratados...")
df = pd.read_csv('dados_tratados_powerbi.csv')

print(f"✅ Dados carregados: {df.shape[0]} pacientes, {df.shape[1]} colunas")

# =============================================
# 2. CONFIGURAÇÃO DE CORES (PALETA POWER BI)
# =============================================

# Paleta de cores inspirada no Power BI
cores = {
    'verde': '#66BB6A',      # Sem Risco
    'vermelho': '#FF6B6B',   # Risco
    'azul': '#42A5F5',       # Masculino
    'rosa': '#EC407A',       # Feminino
    'amarelo': '#FFCA28',    # Alerta
    'cinza': '#90A4AE',      # Neutro
    'laranja': '#FF9800',    # Sobrepeso
    'roxo': '#9C27B0'        # Obesidade
}

# =============================================
# 3. GRÁFICO 1: DISTRIBUIÇÃO DO RISCO DE CÂNCER
# =============================================

print("\n📊 Criando Gráfico 1: Distribuição do Risco de Câncer...")

fig, ax = plt.subplots(figsize=(12, 8))

# Contar distribuição do risco
distribuicao_risco = df['risco_cancer_pulmao'].value_counts()
cores_risco = [cores['verde'], cores['vermelho']]

# Criar gráfico de barras
barras = ax.bar(distribuicao_risco.index, distribuicao_risco.values, 
                color=cores_risco, alpha=0.8, edgecolor='black', linewidth=1.5)

# Personalizar gráfico
ax.set_title('Distribuição do Risco de Câncer de Pulmão', 
             fontsize=18, fontweight='bold', pad=20, color='#2E3440')
ax.set_xlabel('Categoria de Risco', fontsize=14, fontweight='bold', color='#2E3440')
ax.set_ylabel('Número de Pacientes', fontsize=14, fontweight='bold', color='#2E3440')

# Adicionar valores nas barras
for barra, valor in zip(barras, distribuicao_risco.values):
    altura = barra.get_height()
    ax.text(barra.get_x() + barra.get_width()/2., altura + 5,
            f'{valor}', ha='center', va='bottom', fontweight='bold', fontsize=14)

# Adicionar percentuais
total_pacientes = len(df)
for i, (categoria, valor) in enumerate(distribuicao_risco.items()):
    percentual = (valor / total_pacientes) * 100
    ax.text(i, valor/2, f'{percentual:.1f}%', ha='center', va='center', 
            fontweight='bold', fontsize=16, color='white')

# Personalizar eixos
ax.grid(True, alpha=0.3, axis='y')
ax.set_ylim(0, max(distribuicao_risco.values) + 20)

# Adicionar bordas e sombra
for barra in barras:
    barra.set_edgecolor('white')
    barra.set_linewidth(2)

plt.tight_layout()
plt.savefig('grafico1_distribuicao_risco.png', dpi=300, bbox_inches='tight')
plt.show()

print("✅ Gráfico 1 salvo: grafico1_distribuicao_risco.png")

# =============================================
# 4. GRÁFICO 2: DISTRIBUIÇÃO POR SEXO
# =============================================

print("\n📊 Criando Gráfico 2: Distribuição por Sexo...")

fig, ax = plt.subplots(figsize=(10, 8))

# Contar distribuição por sexo
distribuicao_sexo = df['sexo'].value_counts()
cores_sexo = [cores['azul'], cores['rosa'], cores['cinza']]

# Criar gráfico de pizza
wedges, texts, autotexts = ax.pie(distribuicao_sexo.values, 
                                  labels=distribuicao_sexo.index,
                                  colors=cores_sexo,
                                  autopct='%1.1f%%',
                                  startangle=90,
                                  explode=(0.05, 0.05, 0.05),
                                  shadow=True)

# Personalizar texto
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
    autotext.set_fontsize(12)

for text in texts:
    text.set_fontsize(14)
    text.set_fontweight('bold')

# Título
ax.set_title('Distribuição por Sexo', fontsize=18, fontweight='bold', 
             pad=20, color='#2E3440')

# Adicionar legenda com valores
legenda = ax.legend(wedges, [f'{cat}: {val} pacientes' for cat, val in distribuicao_sexo.items()],
                   title="Detalhes",
                   loc="center left",
                   bbox_to_anchor=(1, 0, 0.5, 1))
legenda.get_title().set_fontweight('bold')

plt.tight_layout()
plt.savefig('grafico2_distribuicao_sexo.png', dpi=300, bbox_inches='tight')
plt.show()

print("✅ Gráfico 2 salvo: grafico2_distribuicao_sexo.png")

# =============================================
# 5. GRÁFICO 3: IMC MÉDIO POR FAIXA ETÁRIA
# =============================================

print("\n📊 Criando Gráfico 3: IMC Médio por Faixa Etária...")

fig, ax = plt.subplots(figsize=(14, 8))

# Calcular IMC médio por faixa etária e risco
imc_por_faixa_risco = df.groupby(['faixa_etaria', 'risco_cancer_pulmao'])['imc_calculado'].mean().unstack()

# Ordenar faixas etárias
ordem_faixas = ['18-29 anos', '30-39 anos', '40-49 anos', '50-59 anos', '60-69 anos', '70+ anos']
imc_por_faixa_risco = imc_por_faixa_risco.reindex(ordem_faixas)

# Criar gráfico de linha
linha_sem_risco = ax.plot(imc_por_faixa_risco.index, imc_por_faixa_risco['Sem Risco'], 
                         marker='o', linewidth=4, markersize=10, label='Sem Risco', 
                         color=cores['verde'], markerfacecolor='white', markeredgewidth=2)
linha_risco = ax.plot(imc_por_faixa_risco.index, imc_por_faixa_risco['Risco'], 
                     marker='s', linewidth=4, markersize=10, label='Risco', 
                     color=cores['vermelho'], markerfacecolor='white', markeredgewidth=2)

# Personalizar gráfico
ax.set_title('IMC Médio por Faixa Etária e Risco de Câncer', 
             fontsize=18, fontweight='bold', pad=20, color='#2E3440')
ax.set_xlabel('Faixa Etária', fontsize=14, fontweight='bold', color='#2E3440')
ax.set_ylabel('IMC Médio', fontsize=14, fontweight='bold', color='#2E3440')

# Adicionar valores nos pontos
for i, (faixa, sem_risco, risco) in enumerate(zip(imc_por_faixa_risco.index, 
                                                   imc_por_faixa_risco['Sem Risco'], 
                                                   imc_por_faixa_risco['Risco'])):
    ax.text(i, sem_risco + 0.5, f'{sem_risco:.1f}', ha='center', va='bottom', 
            fontweight='bold', fontsize=11, color=cores['verde'])
    ax.text(i, risco - 0.5, f'{risco:.1f}', ha='center', va='top', 
            fontweight='bold', fontsize=11, color=cores['vermelho'])

# Adicionar linhas de referência
ax.axhline(y=18.5, color='gray', linestyle='--', alpha=0.7, label='IMC Normal (18.5)')
ax.axhline(y=24.9, color='gray', linestyle='--', alpha=0.7, label='IMC Normal (24.9)')
ax.axhline(y=30, color=cores['laranja'], linestyle='--', alpha=0.7, label='Obesidade (30)')

# Personalizar eixos
ax.grid(True, alpha=0.3)
ax.legend(fontsize=12, loc='upper left')
ax.set_ylim(15, 35)

# Rotacionar labels do eixo x
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig('grafico3_imc_faixa_etaria.png', dpi=300, bbox_inches='tight')
plt.show()

print("✅ Gráfico 3 salvo: grafico3_imc_faixa_etaria.png")

# =============================================
# 6. GRÁFICO 4: TREEMAP - CATEGORIAS DE IMC
# =============================================

print("\n📊 Criando Gráfico 4: Treemap - Categorias de IMC...")

fig, ax = plt.subplots(figsize=(12, 8))

# Contar distribuição por categoria de IMC
distribuicao_imc = df['categoria_imc'].value_counts()
cores_imc = [cores['verde'], cores['amarelo'], cores['laranja'], cores['vermelho']]

# Criar treemap usando scatter plot
y_pos = 0
x_pos = 0
largura_base = 100
altura_base = 100

# Calcular tamanhos proporcionais
tamanhos = (distribuicao_imc.values / distribuicao_imc.values.sum()) * 10000

# Criar retângulos para o treemap
for i, (categoria, count) in enumerate(distribuicao_imc.items()):
    # Calcular dimensões do retângulo
    area = tamanhos[i]
    lado = np.sqrt(area)
    
    # Criar retângulo
    rect = Rectangle((x_pos, y_pos), lado, lado, 
                    facecolor=cores_imc[i], alpha=0.8, 
                    edgecolor='white', linewidth=2)
    ax.add_patch(rect)
    
    # Adicionar texto
    ax.text(x_pos + lado/2, y_pos + lado/2, 
            f'{categoria}\n{count} pacientes\n({count/len(df)*100:.1f}%)',
            ha='center', va='center', fontweight='bold', fontsize=10, color='white')
    
    # Atualizar posição
    x_pos += lado + 2
    if x_pos > largura_base:
        x_pos = 0
        y_pos += lado + 2

ax.set_xlim(0, largura_base)
ax.set_ylim(0, altura_base)
ax.set_aspect('equal')
ax.axis('off')

ax.set_title('Distribuição por Categoria de IMC', fontsize=18, fontweight='bold', 
             pad=20, color='#2E3440')

plt.tight_layout()
plt.savefig('grafico4_treemap_imc.png', dpi=300, bbox_inches='tight')
plt.show()

print("✅ Gráfico 4 salvo: grafico4_treemap_imc.png")

# =============================================
# 7. GRÁFICO 5: DISPERSÃO - IDADE VS IMC
# =============================================

print("\n📊 Criando Gráfico 5: Dispersão - Idade vs IMC...")

fig, ax = plt.subplots(figsize=(14, 10))

# Criar gráfico de dispersão
for risco in df['risco_cancer_pulmao'].unique():
    dados_risco = df[df['risco_cancer_pulmao'] == risco]
    cor = cores['verde'] if risco == 'Sem Risco' else cores['vermelho']
    
    scatter = ax.scatter(dados_risco['idade'], dados_risco['imc_calculado'],
                        c=cor, alpha=0.6, s=dados_risco['saturacao_oxigenio']*2,
                        label=risco, edgecolors='white', linewidth=0.5)

# Personalizar gráfico
ax.set_title('Correlação: Idade vs IMC (Tamanho = Saturação de Oxigênio)', 
             fontsize=18, fontweight='bold', pad=20, color='#2E3440')
ax.set_xlabel('Idade (anos)', fontsize=14, fontweight='bold', color='#2E3440')
ax.set_ylabel('IMC', fontsize=14, fontweight='bold', color='#2E3440')

# Adicionar linhas de referência
ax.axhline(y=18.5, color='gray', linestyle='--', alpha=0.7, label='IMC Normal (18.5)')
ax.axhline(y=24.9, color='gray', linestyle='--', alpha=0.7, label='IMC Normal (24.9)')
ax.axhline(y=30, color=cores['laranja'], linestyle='--', alpha=0.7, label='Obesidade (30)')

# Personalizar eixos
ax.grid(True, alpha=0.3)
ax.legend(fontsize=12, loc='upper right')
ax.set_ylim(10, 50)

# Adicionar colorbar para saturação
sm = plt.cm.ScalarMappable(cmap='viridis', norm=plt.Normalize(vmin=df['saturacao_oxigenio'].min(), 
                                                              vmax=df['saturacao_oxigenio'].max()))
sm.set_array([])
cbar = plt.colorbar(sm, ax=ax)
cbar.set_label('Saturação de Oxigênio (%)', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('grafico5_dispersao_idade_imc.png', dpi=300, bbox_inches='tight')
plt.show()

print("✅ Gráfico 5 salvo: grafico5_dispersao_idade_imc.png")

# =============================================
# 8. GRÁFICO 6: TABELA RESUMO ESTATÍSTICO
# =============================================

print("\n📊 Criando Gráfico 6: Tabela Resumo Estatístico...")

fig, ax = plt.subplots(figsize=(16, 10))

# Criar dados da tabela
dados_tabela = []
for faixa in ['18-29 anos', '30-39 anos', '40-49 anos', '50-59 anos', '60-69 anos', '70+ anos']:
    if faixa in df['faixa_etaria'].values:
        dados_faixa = df[df['faixa_etaria'] == faixa]
        dados_tabela.append([
            faixa,
            len(dados_faixa),
            f"{dados_faixa['idade'].mean():.1f}",
            f"{dados_faixa['imc_calculado'].mean():.1f}",
            f"{dados_faixa['saturacao_oxigenio'].mean():.1f}",
            len(dados_faixa[dados_faixa['risco_cancer_pulmao'] == 'Risco'])
        ])

# Criar tabela
tabela = ax.table(cellText=dados_tabela,
                  colLabels=['Faixa Etária', 'Total', 'Idade Média', 'IMC Médio', 'Saturação Média', 'Pacientes em Risco'],
                  cellLoc='center',
                  loc='center',
                  bbox=[0, 0, 1, 1])

# Personalizar tabela
tabela.auto_set_font_size(False)
tabela.set_fontsize(12)
tabela.scale(1, 2)

# Colorir cabeçalho
for i in range(6):
    tabela[(0, i)].set_facecolor(cores['azul'])
    tabela[(0, i)].set_text_props(weight='bold', color='white')

# Colorir linhas alternadas
for i in range(1, len(dados_tabela) + 1):
    for j in range(6):
        if i % 2 == 0:
            tabela[(i, j)].set_facecolor('#F5F5F5')
        else:
            tabela[(i, j)].set_facecolor('white')

ax.axis('off')
ax.set_title('Resumo Estatístico por Faixa Etária', fontsize=18, fontweight='bold', 
             pad=20, color='#2E3440')

plt.tight_layout()
plt.savefig('grafico6_tabela_resumo.png', dpi=300, bbox_inches='tight')
plt.show()

print("✅ Gráfico 6 salvo: grafico6_tabela_resumo.png")

# =============================================
# 9. DASHBOARD COMPLETO
# =============================================

print("\n📊 Criando Dashboard Completo...")

fig = plt.figure(figsize=(20, 16))
fig.suptitle('DASHBOARD - ANÁLISE DE RISCO DE CÂNCER DE PULMÃO\nPneumologista Dr. João', 
             fontsize=24, fontweight='bold', color='#2E3440', y=0.95)

# Layout do dashboard (3x2)
gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.3)

# Gráfico 1 - Distribuição do Risco (topo esquerda)
ax1 = fig.add_subplot(gs[0, 0])
distribuicao_risco = df['risco_cancer_pulmao'].value_counts()
barras = ax1.bar(distribuicao_risco.index, distribuicao_risco.values, 
                color=[cores['verde'], cores['vermelho']], alpha=0.8)
ax1.set_title('Distribuição do Risco', fontsize=14, fontweight='bold')
for barra, valor in zip(barras, distribuicao_risco.values):
    ax1.text(barra.get_x() + barra.get_width()/2., barra.get_height() + 5,
            f'{valor}', ha='center', va='bottom', fontweight='bold')

# Gráfico 2 - Distribuição por Sexo (topo direita)
ax2 = fig.add_subplot(gs[0, 1])
distribuicao_sexo = df['sexo'].value_counts()
ax2.pie(distribuicao_sexo.values, labels=distribuicao_sexo.index, 
        colors=[cores['azul'], cores['rosa'], cores['cinza']], autopct='%1.1f%%')
ax2.set_title('Distribuição por Sexo', fontsize=14, fontweight='bold')

# Gráfico 3 - IMC por Faixa Etária (meio esquerda)
ax3 = fig.add_subplot(gs[1, 0])
imc_por_faixa = df.groupby('faixa_etaria')['imc_calculado'].mean()
ax3.plot(imc_por_faixa.index, imc_por_faixa.values, marker='o', linewidth=3, markersize=8)
ax3.set_title('IMC Médio por Faixa Etária', fontsize=14, fontweight='bold')
ax3.tick_params(axis='x', rotation=45)

# Gráfico 4 - Categorias de IMC (meio direita)
ax4 = fig.add_subplot(gs[1, 1])
distribuicao_imc = df['categoria_imc'].value_counts()
ax4.bar(distribuicao_imc.index, distribuicao_imc.values, 
        color=[cores['verde'], cores['amarelo'], cores['laranja'], cores['vermelho']])
ax4.set_title('Categorias de IMC', fontsize=14, fontweight='bold')
ax4.tick_params(axis='x', rotation=45)

# Gráfico 5 - Dispersão Idade vs IMC (inferior esquerda)
ax5 = fig.add_subplot(gs[2, 0])
for risco in df['risco_cancer_pulmao'].unique():
    dados_risco = df[df['risco_cancer_pulmao'] == risco]
    cor = cores['verde'] if risco == 'Sem Risco' else cores['vermelho']
    ax5.scatter(dados_risco['idade'], dados_risco['imc_calculado'], 
               c=cor, alpha=0.6, label=risco)
ax5.set_title('Idade vs IMC', fontsize=14, fontweight='bold')
ax5.set_xlabel('Idade')
ax5.set_ylabel('IMC')
ax5.legend()

# Gráfico 6 - Score de Risco (inferior direita)
ax6 = fig.add_subplot(gs[2, 1])
distribuicao_score = df['categoria_score'].value_counts()
ax6.bar(distribuicao_score.index, distribuicao_score.values, 
        color=[cores['verde'], cores['amarelo'], cores['vermelho']])
ax6.set_title('Distribuição por Score de Risco', fontsize=14, fontweight='bold')
ax6.tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('dashboard_completo_desafio4.png', dpi=300, bbox_inches='tight')
plt.show()

print("✅ Dashboard completo salvo: dashboard_completo_desafio4.png")

# =============================================
# 10. RESUMO FINAL
# =============================================

print("\n🎉 GRÁFICOS DO DESAFIO 4 GERADOS COM SUCESSO!")
print("=" * 60)
print("📁 Arquivos criados:")
print("• grafico1_distribuicao_risco.png")
print("• grafico2_distribuicao_sexo.png")
print("• grafico3_imc_faixa_etaria.png")
print("• grafico4_treemap_imc.png")
print("• grafico5_dispersao_idade_imc.png")
print("• grafico6_tabela_resumo.png")
print("• dashboard_completo_desafio4.png")

print("\n📊 Resumo dos dados analisados:")
print(f"• Total de pacientes: {len(df)}")
print(f"• Pacientes sem risco: {len(df[df['risco_cancer_pulmao'] == 'Sem Risco'])} ({len(df[df['risco_cancer_pulmao'] == 'Sem Risco'])/len(df)*100:.1f}%)")
print(f"• Pacientes com risco: {len(df[df['risco_cancer_pulmao'] == 'Risco'])} ({len(df[df['risco_cancer_pulmao'] == 'Risco'])/len(df)*100:.1f}%)")
print(f"• Idade média: {df['idade'].mean():.1f} anos")
print(f"• IMC médio: {df['imc_calculado'].mean():.1f}")
print(f"• Saturação média: {df['saturacao_oxigenio'].mean():.1f}%")

print("\n🚀 Próximos passos:")
print("1. Visualizar os gráficos gerados")
print("2. Usar como referência para Power BI")
print("3. Aplicar as mesmas visualizações no Power BI Desktop")
print("4. Seguir o guia_visualizacoes_powerbi.md")
