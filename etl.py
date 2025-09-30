import pandas as pd
import requests as rq
from openpyxl import load_workbook
import re


url_download = f'https://www.epe.gov.br/_layouts/download.aspx?sourceURL=%2Fsites-pt%2Fpublicacoes-dados-abertos%2Fdados-abertos%2FDocuments%2FDados_abertos_Consumo_Mensal.xlsx'
arquivo_destino = "arquivo.xlsx"
response = rq.get(url_download)
if response.status_code == 200:
    with open(arquivo_destino, "wb") as file:
        file.write(response.content)
else:
    print(f"Erro ao baixar o arquivo. Código: {response.status_code}")

df_consumidores = pd.read_excel("arquivo.xlsx", sheet_name='CONSUMO E NUMCONS SAM UF')
df_consumidores = df_consumidores.drop(columns={"DataVersao", "Data"})
print(df_consumidores)

df_setor_industrial = pd.read_excel(arquivo_destino, sheet_name='SETOR INDUSTRIAL POR UF')

df_setor_industrial = df_setor_industrial.drop(columns={'Data', 'DataVersao'})
df_setor_industrial['SetorIndustrial'] = df_setor_industrial['SetorIndustrial'].str.replace(r'^\s*\d+\s*-\s*', '', regex=True)
    # df_setor_industrial['SetorIndustrial'] = re.sub(r'\d+', '', valor)
# print(df_setor_industrial)
# df_setor_industrial.to_excel("teste.xlsx")

if __name__ == '__main__':
    from sql import executar_sql
    executar_sql()