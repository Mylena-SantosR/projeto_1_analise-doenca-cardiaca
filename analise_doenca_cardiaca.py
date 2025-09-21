# ================================
# Análise de Dados - Doença Cardíaca
# ================================
# Autora: Mylena dos Santos Rocha
# Descrição: Análise exploratória da base de dados de doenças cardíacas (Kaggle)
# ================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ================================
# 1. Configurações iniciais
# ================================
# Criar pasta para salvar imagens (se não existir)
if not os.path.exists("imagens"):
    os.makedirs("imagens")

# Estilo dos gráficos
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (8, 5)

# ================================
# 2. Carregar a base de dados
# ================================
df = pd.read_csv("dados_doenca_cardiaca.csv")

print("✅ Base de dados carregada com sucesso!")
print("Dimensões:", df.shape)
print(df.head())

# ================================
# 3. Limpeza básica
# ================================
# Remover colunas irrelevantes
df = df.drop(columns=["id", "dataset"])

# Preencher valores ausentes (usando mediana em variáveis numéricas)
for coluna in ["trestbps", "chol", "thalch", "oldpeak", "ca"]:
    df[coluna] = df[coluna].fillna(df[coluna].median())

# ================================
# 4. Estatísticas descritivas
# ================================
print("\n📊 Estatísticas Descritivas:")
print(df.describe())

# ================================
# 5. Visualizações
# ================================

# Distribuição da Idade
plt.figure()
sns.histplot(df["age"], bins=20, kde=True, color="skyblue")
plt.title("Distribuição das Idades")
plt.xlabel("Idade")
plt.ylabel("Número de Pacientes")
plt.savefig("imagens/distribuicao_idades.png")
plt.close()

# Colesterol por presença de doença cardíaca
plt.figure()
sns.boxplot(x="num", y="chol", data=df, palette="Set2")
plt.title("Colesterol por Presença de Doença Cardíaca")
plt.xlabel("Doença Cardíaca (0 = Não, 1+ = Sim)")
plt.ylabel("Colesterol (mg/dl)")
plt.savefig("imagens/colesterol_doenca.png")
plt.close()

# Frequência cardíaca máxima por sexo
plt.figure()
sns.boxplot(x="sex", y="thalch", data=df, palette="Set3")
plt.title("Frequência Cardíaca Máxima por Sexo")
plt.xlabel("Sexo")
plt.ylabel("Frequência Cardíaca Máxima")
plt.savefig("imagens/frequencia_sexo.png")
plt.close()

# Relação Idade x Frequência Cardíaca
plt.figure()
sns.scatterplot(x="age", y="thalch", hue="num", data=df, palette="coolwarm", alpha=0.7)
plt.title("Idade x Frequência Cardíaca Máxima (com/sem doença)")
plt.xlabel("Idade")
plt.ylabel("Frequência Cardíaca Máxima")
plt.legend(title="Doença Cardíaca")
plt.savefig("imagens/idade_frequencia.png")
plt.close()

print("✅ Análises concluídas! Gráficos salvos na pasta 'imagens/'.")
