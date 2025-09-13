# =============================================
# EXECUÇÃO DA ANÁLISE DE RISCO DE CÂNCER DE PULMÃO
# Pneumologista Dr. João
# =============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import warnings
warnings.filterwarnings('ignore')

print("🚀 INICIANDO ANÁLISE DE RISCO DE CÂNCER DE PULMÃO")
print("=" * 60)

# =============================================
# 1. CARREGAMENTO DOS DADOS
# =============================================

print("📁 Carregando dados do CSV...")
df = pd.read_csv('pneumologista_joao_pacientes.csv')

print(f"✅ Dados carregados: {df.shape[0]} pacientes, {df.shape[1]} colunas")
print(f"📋 Colunas disponíveis: {list(df.columns)}")

# =============================================
# 2. TRATAMENTO DE VALORES NULOS
# =============================================

print("\n🧹 TRATANDO VALORES NULOS...")

# Verificar valores nulos nas colunas específicas
colunas_nulas = ['saturacao_oxigenio', 'peso_kg', 'altura_m']
print("🔍 Valores nulos por coluna:")
for coluna in colunas_nulas:
    nulos = df[coluna].isnull().sum()
    print(f"• {coluna}: {nulos} valores nulos ({nulos/len(df)*100:.1f}%)")

# Tratar valores nulos
print("\n🧹 Tratando valores nulos...")

# Saturação de oxigênio: preencher com a média
media_saturacao = df['saturacao_oxigenio'].mean()
df['saturacao_oxigenio'] = df['saturacao_oxigenio'].fillna(media_saturacao)
print(f"• Saturação de oxigênio: preenchida com média {media_saturacao:.1f}")

# Peso: preencher com a média
media_peso = df['peso_kg'].mean()
df['peso_kg'] = df['peso_kg'].fillna(media_peso)
print(f"• Peso: preenchido com média {media_peso:.1f} kg")

# Altura: preencher com a média
media_altura = df['altura_m'].mean()
df['altura_m'] = df['altura_m'].fillna(media_altura)
print(f"• Altura: preenchida com média {media_altura:.2f} m")

# =============================================
# 3. PADRONIZAÇÃO DA COLUNA SEXO
# =============================================

print("\n🔧 PADRONIZANDO COLUNA SEXO...")

# Verificar valores únicos na coluna sexo
print("🔍 Valores únicos na coluna 'sexo':")
print(df['sexo'].value_counts())

# Padronizar valores da coluna sexo
print("\n🧹 Padronizando coluna 'sexo'...")

# Mapear valores para padronização
mapeamento_sexo = {
    'F': 'Feminino',
    'Fem': 'Feminino', 
    'Feminino': 'Feminino',
    'M': 'Masculino',
    'Masc': 'Masculino',
    'Masculino': 'Masculino',
    'Outro': 'Outro'
}

# Aplicar padronização
df['sexo'] = df['sexo'].map(mapeamento_sexo)

print("✅ Coluna 'sexo' padronizada!")
print("\n📊 Valores após padronização:")
print(df['sexo'].value_counts())

# =============================================
# 4. CÁLCULO E VALIDAÇÃO DO IMC
# =============================================

print("\n📊 CALCULANDO E VALIDANDO IMC...")

# Calcular IMC = peso/(altura²)
print("📊 Calculando IMC = peso/(altura²)...")

# Calcular IMC
df['imc_calculado'] = df['peso_kg'] / (df['altura_m'] ** 2)

print("✅ IMC calculado com sucesso!")

# Validar valores do IMC
print("\n🔍 Validação dos valores de IMC:")

# Verificar valores extremos
imc_min = df['imc_calculado'].min()
imc_max = df['imc_calculado'].max()
imc_media = df['imc_calculado'].mean()

print(f"• IMC mínimo: {imc_min:.2f}")
print(f"• IMC máximo: {imc_max:.2f}")
print(f"• IMC médio: {imc_media:.2f}")

# Identificar valores suspeitos (IMC < 10 ou > 60)
valores_suspeitos = df[(df['imc_calculado'] < 10) | (df['imc_calculado'] > 60)]
print(f"\n⚠️ Valores suspeitos (IMC < 10 ou > 60): {len(valores_suspeitos)} registros")

if len(valores_suspeitos) > 0:
    print("Registros com valores suspeitos:")
    print(valores_suspeitos[['nome_paciente', 'peso_kg', 'altura_m', 'imc_calculado']].head())

# =============================================
# 5. ANÁLISE ESTATÍSTICA COM NUMPY
# =============================================

print("\n📊 ANÁLISE ESTATÍSTICA COM NUMPY...")

# Converter coluna IMC para array NumPy
imc_array = np.array(df['imc_calculado'])

# Cálculos estatísticos com NumPy
media_imc = np.mean(imc_array)
desvio_padrao_imc = np.std(imc_array)
mediana_imc = np.median(imc_array)
variancia_imc = np.var(imc_array)
minimo_imc = np.min(imc_array)
maximo_imc = np.max(imc_array)
percentil_25_imc = np.percentile(imc_array, 25)
percentil_75_imc = np.percentile(imc_array, 75)

print("📊 ANÁLISE DO IMC COM NUMPY")
print("=" * 50)
print(f"📈 Média do IMC: {media_imc:.2f}")
print(f"📉 Desvio padrão: {desvio_padrao_imc:.2f}")
print(f"📊 Mediana: {mediana_imc:.2f}")
print(f"📊 Variância: {variancia_imc:.2f}")
print(f"📉 Valor mínimo: {minimo_imc:.2f}")
print(f"📈 Valor máximo: {maximo_imc:.2f}")
print(f"📊 Percentil 25%: {percentil_25_imc:.2f}")
print(f"📊 Percentil 75%: {percentil_75_imc:.2f}")

# Análise adicional com NumPy
print(f"\n🔍 Análise adicional:")
print(f"• Pacientes com IMC normal (18.5-24.9): {np.sum((imc_array >= 18.5) & (imc_array <= 24.9))}")
print(f"• Pacientes com sobrepeso (25-29.9): {np.sum((imc_array >= 25) & (imc_array <= 29.9))}")
print(f"• Pacientes com obesidade (≥30): {np.sum(imc_array >= 30)}")
print(f"• Pacientes abaixo do peso (<18.5): {np.sum(imc_array < 18.5)}")

# =============================================
# 6. MACHINE LEARNING - PREPARAÇÃO DOS DADOS
# =============================================

print("\n🤖 PREPARANDO DADOS PARA MACHINE LEARNING...")

# Selecionar features numéricas
features_numericas = ['idade', 'saturacao_oxigenio', 'peso_kg', 'altura_m', 'imc_calculado']

# Selecionar features categóricas para codificação
features_categoricas = ['sexo', 'tabagismo', 'descoloracao_dedos', 'estresse_mental', 
                       'exposicao_poluicao', 'doenca_cronica', 'nivel_energia', 
                       'fraqueza_imunologica', 'problema_respiratorio', 'consumo_alcool',
                       'desconforto_garganta', 'aperto_peito', 'historico_familiar',
                       'historico_tabagismo_familiar', 'estresse_imunologico', 'doenca_pulmonar']

# Criar DataFrame com features numéricas
X_numericas = df[features_numericas].copy()

# Codificar features categóricas
le = LabelEncoder()
X_categoricas = df[features_categoricas].copy()

for coluna in features_categoricas:
    X_categoricas[coluna] = le.fit_transform(X_categoricas[coluna])

# Combinar features numéricas e categóricas
X = pd.concat([X_numericas, X_categoricas], axis=1)

# Preparar variável target
y = df['risco_cancer_pulmao']

print(f"✅ Features preparadas:")
print(f"• Features numéricas: {len(features_numericas)}")
print(f"• Features categóricas: {len(features_categoricas)}")
print(f"• Total de features: {X.shape[1]}")
print(f"• Amostras: {X.shape[0]}")

# Verificar distribuição da variável target
print(f"\n📊 Distribuição da variável target:")
print(y.value_counts())
print(f"\n📈 Percentuais:")
print(y.value_counts(normalize=True) * 100)

# =============================================
# 7. TREINAMENTO DO MODELO RANDOM FOREST
# =============================================

print("\n🤖 TREINANDO MODELO RANDOM FOREST...")

# Dividir dados em treino e teste
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

print(f"📈 Divisão dos dados:")
print(f"• Treino: {X_train.shape[0]} amostras")
print(f"• Teste: {X_test.shape[0]} amostras")
print(f"• Proporção treino/teste: {X_train.shape[0]/len(X):.1%}/{X_test.shape[0]/len(X):.1%}")

# Normalizar features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("\n🤖 Treinando modelo Random Forest...")

# Criar e treinar o modelo
rf_model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42
)

rf_model.fit(X_train_scaled, y_train)

# Fazer predições
y_pred = rf_model.predict(X_test_scaled)
y_pred_proba = rf_model.predict_proba(X_test_scaled)

print("✅ Modelo treinado com sucesso!")

# Avaliar performance do modelo
accuracy = accuracy_score(y_test, y_pred)
print(f"\n📊 PERFORMANCE DO MODELO")
print("=" * 40)
print(f"🎯 Acurácia: {accuracy:.3f} ({accuracy*100:.1f}%)")

# Relatório de classificação detalhado
print(f"\n📋 RELATÓRIO DE CLASSIFICAÇÃO:")
print(classification_report(y_test, y_pred))

# =============================================
# 8. ANÁLISE DE IMPORTÂNCIA DAS FEATURES
# =============================================

print("\n📊 ANÁLISE DE IMPORTÂNCIA DAS FEATURES...")

# Analisar importância das features
feature_importance = rf_model.feature_importances_
feature_names = list(X.columns)

# Criar DataFrame com importância das features
importance_df = pd.DataFrame({
    'Feature': feature_names,
    'Importance': feature_importance
}).sort_values('Importance', ascending=False)

print("📊 TOP 10 FEATURES MAIS IMPORTANTES:")
print("=" * 50)
for i, row in importance_df.head(10).iterrows():
    print(f"{row['Feature']:<25} {row['Importance']:.3f}")

# =============================================
# 9. SALVAR DADOS TRATADOS
# =============================================

print("\n💾 SALVANDO DADOS TRATADOS...")

# Salvar dados tratados
df.to_csv('dados_tratados_desafio3.csv', index=False, encoding='utf-8')
print("✅ Dados tratados salvos em 'dados_tratados_desafio3.csv'")

# Salvar resumo dos dados
resumo = {
    'total_pacientes': len(df),
    'colunas': len(df.columns),
    'distribuicao_risco': df['risco_cancer_pulmao'].value_counts().to_dict(),
    'distribuicao_sexo': df['sexo'].value_counts().to_dict(),
    'idade_media': df['idade'].mean(),
    'imc_medio': df['imc_calculado'].mean(),
    'saturacao_media': df['saturacao_oxigenio'].mean(),
    'acuracia_modelo': accuracy
}

print("\n📊 RESUMO DOS DADOS TRATADOS:")
print("=" * 40)
print(f"• Total de pacientes: {resumo['total_pacientes']}")
print(f"• Total de colunas: {resumo['colunas']}")
print(f"• Idade média: {resumo['idade_media']:.1f} anos")
print(f"• IMC médio: {resumo['imc_medio']:.1f}")
print(f"• Saturação média: {resumo['saturacao_media']:.1f}%")
print(f"• Acurácia do modelo: {resumo['acuracia_modelo']:.1%}")
print(f"• Distribuição por risco:")
for categoria, count in resumo['distribuicao_risco'].items():
    percentual = (count / resumo['total_pacientes']) * 100
    print(f"  - {categoria}: {count} ({percentual:.1f}%)")

print("\n🎉 ANÁLISE CONCLUÍDA COM SUCESSO!")
print("=" * 60)
print("📁 Arquivos gerados:")
print("• dados_tratados_desafio3.csv - Dataset tratado")
print("\n🚀 Próximos passos:")
print("1. Usar dados_tratados_desafio3.csv no Desafio 4")
print("2. Criar dashboard no Power BI")
print("3. Analisar insights obtidos")
