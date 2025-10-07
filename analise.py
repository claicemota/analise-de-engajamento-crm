import os
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Conectar ao banco de dados
db_path = os.path.join('instance', 'abracovirtual.db')
conn = sqlite3.connect(db_path)

# Carregar os dados da tabela de check-ins para um DataFrame do Pandas
# O Pandas é uma biblioteca poderosa para manipulação e análise de dados
df = pd.read_sql_query("SELECT * FROM daily_checkin", conn)

# Fechar a conexão
conn.close()

print("--- Visão Geral dos Dados ---")
print(df.head()) # Mostra as 5 primeiras linhas
print("\n--- Estatísticas Descritivas do Humor ---")
print(df['mood'].describe()) # Média, desvio padrão, etc.

# --- Visualização de Dados ---

# 1. Gráfico de Barras: Contagem de cada nível de humor
plt.figure(figsize=(10, 6))
mood_counts = df['mood'].value_counts().sort_index()
mood_counts.plot(kind='bar', color='skyblue')
plt.title('Distribuição do Humor dos Usuários')
plt.xlabel('Nível de Humor (1=Pior, 5=Melhor)')
plt.ylabel('Número de Registros')
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--')
plt.savefig('grafico_distribuicao_humor.png') # Salva o gráfico como imagem
print("\nGráfico 'distribuicao_humor.png' foi salvo.")

# 2. Gráfico de Linha: Tendência do humor ao longo do tempo
# Converter a coluna 'timestamp' para o tipo de data
df['timestamp'] = pd.to_datetime(df['timestamp'])

# Agrupar por dia e calcular a média do humor
daily_avg_mood = df.set_index('timestamp').resample('D')['mood'].mean()

plt.figure(figsize=(12, 6))
daily_avg_mood.plot(kind='line', marker='o', linestyle='-')
plt.title('Média Diária do Humor dos Usuários')
plt.xlabel('Data')
plt.ylabel('Média de Humor')
plt.grid(True)
plt.ylim(1, 5) # Define o limite do eixo y
plt.savefig('grafico_tendencia_humor.png')
print("Gráfico 'tendencia_humor.png' foi salvo.")

print("\nAnálise concluída.")