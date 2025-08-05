import pyodbc
import time


def conexao_sql(retries=3, delay=5):
    """
    Esta forma de conexao utiliza a configuracao
    criada no DSN do computador através do
    'Fontes de Dados ODBC'
    """
    for attempt in range(retries):
        try:
            conn_sql = pyodbc.connect(DSN="BD_UN-BC")
            print("Conexão com o MSSQL realizada com sucesso!")
            return conn_sql
        except Exception as e:
            print(f"Erro ao conectar ao MSSQL - Tentativa {attempt + 1}:\n{e}")
            if attempt < retries - 1:
                time.sleep(delay)
    return None
