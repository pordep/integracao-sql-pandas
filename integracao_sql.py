import sqlite3
import pandas as pd 

conn = sqlite3.connect('transacoes.db')

df_importado = pd.read_excel('limpeza_dados.xlsx')
df_importado.to_sql('clientes', conn, if_exists='replace', index=False) #replace p/ substituir sem criar vários

query = "SELECT * FROM clientes WHERE pais = 'BR'"
df_transacoes_br = pd.read_sql(query, conn)

print(df_transacoes_br)
conn.close()