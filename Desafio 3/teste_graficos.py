import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

print("🚀 TESTE - GERANDO GRÁFICOS DO DESAFIO 3")
print("=" * 50)

try:
    # Carregar dados
    df = pd.read_csv('dados_tratados_desafio3.csv')
    print(f"✅ Dados carregados: {len(df)} pacientes")
    
    # Análise NumPy
    imc_values = df['imc_calculado'].dropna()
    media_imc = np.mean(imc_values)
    desvio_imc = np.std(imc_values)
    
    print(f"📊 Estatísticas IMC:")
    print(f"   • Média: {media_imc:.2f} kg/m²")
    print(f"   • Desvio Padrão: {desvio_imc:.2f} kg/m²")
    
    # GRÁFICO 1: Distribuição do IMC (Barras)
    print("📊 Criando Gráfico 1...")
    plt.figure(figsize=(12, 8))
    
    # Contar por categoria de IMC
    contagem_imc = df['categoria_imc'].value_counts()
    
    cores = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D']
    bars = plt.bar(contagem_imc.index, contagem_imc.values, color=cores[:len(contagem_imc)])
    
    # Adicionar valores nas barras
    for bar, count in zip(bars, contagem_imc.values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                 str(count), ha='center', va='bottom', fontweight='bold')
    
    plt.title('DISTRIBUIÇÃO DO IMC - ANÁLISE CLÍNICA', fontsize=16, fontweight='bold')
    plt.xlabel('Categoria de IMC', fontsize=12)
    plt.ylabel('Número de Pacientes', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.savefig('grafico1_imc_barras.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # GRÁFICO 2: Evolução do Risco por Idade (Linha)
    print("📊 Criando Gráfico 2...")
    plt.figure(figsize=(12, 8))
    
    # Calcular percentual de risco por faixa etária
    faixas_etarias = ['18-29 anos', '30-39 anos', '40-49 anos', '50-59 anos', '60-69 anos', '70+ anos']
    percentual_risco = []
    
    for faixa in faixas_etarias:
        pacientes_faixa = df[df['faixa_etaria'] == faixa]
        if len(pacientes_faixa) > 0:
            risco_faixa = len(pacientes_faixa[pacientes_faixa['risco_cancer_pulmao'] == 'Risco'])
            percentual = (risco_faixa / len(pacientes_faixa)) * 100
            percentual_risco.append(percentual)
        else:
            percentual_risco.append(0)
    
    plt.plot(faixas_etarias, percentual_risco, marker='o', linewidth=3, markersize=8, 
             color='#C73E1D', markerfacecolor='white', markeredgewidth=2)
    
    # Adicionar valores nos pontos
    for i, percentual in enumerate(percentual_risco):
        plt.annotate(f'{percentual:.1f}%', (i, percentual), 
                    textcoords="offset points", xytext=(0,10), ha='center', fontweight='bold')
    
    plt.title('EVOLUÇÃO DO RISCO POR FAIXA ETÁRIA', fontsize=16, fontweight='bold')
    plt.xlabel('Faixa Etária', fontsize=12)
    plt.ylabel('Percentual com Risco (%)', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('grafico2_risco_idade_linha.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # GRÁFICO 3: Scatter Plot Idade vs IMC
    print("📊 Criando Gráfico 3...")
    plt.figure(figsize=(12, 8))
    
    # Separar por risco
    risco_alto = df[df['risco_cancer_pulmao'] == 'Risco']
    risco_baixo = df[df['risco_cancer_pulmao'] == 'Sem Risco']
    
    plt.scatter(risco_baixo['idade'], risco_baixo['imc_calculado'], 
               c='#2E86AB', alpha=0.6, s=60, label='Sem Risco', edgecolors='black')
    plt.scatter(risco_alto['idade'], risco_alto['imc_calculado'], 
               c='#C73E1D', alpha=0.8, s=80, label='Com Risco', edgecolors='black')
    
    # Linhas de referência
    plt.axhline(y=25, color='orange', linestyle='--', alpha=0.7, label='Limite Sobrepeso')
    plt.axhline(y=30, color='red', linestyle='--', alpha=0.7, label='Limite Obesidade')
    
    plt.title('ANÁLISE MULTIVARIADA: IDADE vs IMC', fontsize=16, fontweight='bold')
    plt.xlabel('Idade (anos)', fontsize=12)
    plt.ylabel('IMC (kg/m²)', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('grafico3_idade_imc_scatter.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("\n🎉 GRÁFICOS GERADOS COM SUCESSO!")
    print("=" * 50)
    print("📁 Arquivos criados:")
    print("• grafico1_imc_barras.png")
    print("• grafico2_risco_idade_linha.png")
    print("• grafico3_idade_imc_scatter.png")
    
    # Estatísticas finais
    risco_alto_count = len(df[df['risco_cancer_pulmao'] == 'Risco'])
    risco_baixo_count = len(df[df['risco_cancer_pulmao'] == 'Sem Risco'])
    
    print(f"\n📊 RESUMO ESTATÍSTICO:")
    print(f"   • Total de pacientes: {len(df)}")
    print(f"   • Com risco: {risco_alto_count} ({risco_alto_count/len(df)*100:.1f}%)")
    print(f"   • Sem risco: {risco_baixo_count} ({risco_baixo_count/len(df)*100:.1f}%)")
    print(f"   • IMC médio: {media_imc:.2f} ± {desvio_imc:.2f} kg/m²")
    
except Exception as e:
    print(f"❌ Erro: {e}")
    import traceback
    traceback.print_exc()

print("\n✅ Teste concluído!")
