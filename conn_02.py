import pyodbc
from config import DATABASE_CONFIG


def conexao_sql(
    server: str = None,
    database: str = None,
    trusted_connection: str = None,
    driver: str = None
) -> pyodbc.Connection:
    """
    Cria e retorna uma conexão com o SQL Server usando pyodbc.

    Args:
        server (str, optional): Nome do servidor SQL.
        database (str, optional): Nome do banco de dados.
        trusted_connection (str, optional): Usa conexão confiável (yes/no).
        driver (str, optional): Driver ODBC a ser utilizado.

    Returns:
        pyodbc.Connection: Objeto de conexão com o banco de dados.
    """
    # Usa os valores do config se não foram fornecidos
    server = server or DATABASE_CONFIG["server"]
    database = database or DATABASE_CONFIG["database"]
    trusted_connection = trusted_connection or DATABASE_CONFIG["trusted_connection"]
    driver = driver or DATABASE_CONFIG["driver"]
    
    conn_str = (
        f"DRIVER={{{driver}}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"Trusted_Connection={trusted_connection}"
    )
    return pyodbc.connect(conn_str)
