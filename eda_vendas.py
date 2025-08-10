import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Baixar dataset público
url = "https://people.sc.fsu.edu/~jburkardt/data/csv/hw_200.csv"
df = pd.read_csv(url)

# Renomear colunas para português
df.columns = ["Altura", "Peso"]

print(df.head())

# Estatísticas básicas
print(df.describe())

# Histograma de Altura
plt.figure(figsize=(8,5))
sns.histplot(df["Altura"], kde=True, color="blue")
plt.title("Distribuição de Alturas")
plt.show()