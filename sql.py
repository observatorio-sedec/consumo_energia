from etl import df_consumidores, df_setor_industrial
import psycopg2
from conexao import conexao

def executar_sql():
    
    cursor = conexao.cursor()
    cursor.execute('SET search_path TO energia, public')
    
    criando_tabela_estadual = f'''
        CREATE TABLE IF NOT EXISTS energia.energia_consumidores (
            id_energia_consumidores SERIAL PRIMARY KEY,
            data_ex DATE,
            UF VARCHAR(2),
            regiao TEXT,
            sistema TEXT,
            classe TEXT, 
            tipoConsumidor TEXT,
            consumo NUMERIC, 
            consumidores INTEGER
            );
        '''
    cursor.execute(criando_tabela_estadual)
    
    criando_tabela_municipal = f'''
        CREATE TABLE IF NOT EXISTS energia.energia_setorindustrial (
            id_energia_SetorIndustrial SERIAL PRIMARY KEY,
            data_ex DATE,
            setor_Industrial TEXT,
            UF CHAR(2),
            regiao TEXT,
            consumo NUMERIC
            );
        '''
    cursor.execute(criando_tabela_municipal)
    
    verificando_existencia_consumidores = '''
    SELECT 1
    FROM information_schema.tables
    WHERE table_type='BASE TABLE' AND table_name='energia_consumidores';
    '''
    verificando_existencia_setor = '''
    SELECT 1
    FROM information_schema.tables
    WHERE table_type='BASE TABLE' AND table_name='energia_setorindustrial';
    '''
    
    cursor.execute(verificando_existencia_consumidores)
    resultado_consumidores = cursor.fetchone()
    

    cursor.execute(verificando_existencia_setor)
    resultado_setor = cursor.fetchone()
   
    # Verifique se as tabelas existem e exclua todos dados da tabela

    if resultado_consumidores[0] == 1:
        dropando_tabela_estadual = '''
        TRUNCATE energia_consumidores;
        '''
        cursor.execute(dropando_tabela_estadual)
    else:
        pass
        
    if resultado_setor[0] == 1:
        dropando_tabela_municipal = '''
        TRUNCATE energia_SetorIndustrial;
        '''
        cursor.execute(dropando_tabela_municipal)
    else:
        pass


    inserindo_dados_consumidores = '''
        INSERT INTO energia.energia_consumidores (
            data_ex, UF, regiao, sistema, classe, tipoConsumidor, consumo, consumidores
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
    '''

    try:
        for i in df_consumidores.iter_rows(named=True):
            dados = (
                i['DataExcel'],
                i['UF'],
                i['Regiao'],
                i['Sistema'],
                i['Classe'],
                i['TipoConsumidor'],
                i['Consumo'],
                i['Consumidores']
            )
            cursor.execute(inserindo_dados_consumidores, dados)
            conexao.commit()

    except psycopg2.Error as e:
        print(f"Erro ao inserir dados consumidores: {e}")

        
    inserindo_dados_industrial = '''
        INSERT INTO energia.energia_SetorIndustrial (
            data_ex, setor_Industrial, UF, regiao, consumo
        ) VALUES (%s, %s, %s, %s, %s);
    '''

    try:
        for i in df_setor_industrial.iter_rows(named=True):
            dados = (
                i['DataExcel'],
                i['SetorIndustrial'],
                i['UF'],
                i['Regiao'],
                i['Consumo']
            )
            cursor.execute(inserindo_dados_industrial, dados)
            conexao.commit()

    except psycopg2.Error as e:
        print(f"Erro ao inserir dados industriais: {e}")

    