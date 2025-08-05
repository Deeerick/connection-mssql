# Conexão SQL Server - Duas Abordagens

Este projeto demonstra duas formas diferentes de conectar ao SQL Server usando Python e pyodbc.

## Estrutura do Projeto

```
├── config.py           # Configurações do banco de dados (para conn_02.py)
├── conn_01.py          # Conexão usando DSN (Data Source Name)
├── conn_02.py          # Conexão usando string de conexão com config separado
├── exemplo_uso.py      # Exemplos de uso da conn_02.py
└── README.md           # Este arquivo
```

## Duas Abordagens de Conexão

### 1. conn_01.py - Conexão via DSN

**Como funciona:**
- Utiliza um DSN (Data Source Name) configurado no Windows
- DSN deve ser criado através do "Fontes de Dados ODBC" do Windows
- Mais simples no código, mas requer configuração prévia no sistema

**Características:**
- ✅ Código mais limpo e simples
- ✅ Configuração centralizada no Windows
- ✅ Inclui sistema de retry automático
- ❌ Requer configuração manual do DSN em cada máquina
- ❌ Menos portável entre ambientes

**Uso:**
```python
from conn_01 import conexao_sql

# Conecta usando o DSN "BD_UN-BC" configurado no sistema
conn = conexao_sql()
```

### 2. conn_02.py - Conexão via String de Conexão

**Como funciona:**
- Utiliza string de conexão direta com parâmetros explícitos
- Dados sensíveis separados no arquivo `config.py`
- Mais controle sobre os parâmetros de conexão

**Características:**
- ✅ Mais portável entre ambientes
- ✅ Dados sensíveis separados em arquivo de config
- ✅ Controle total sobre parâmetros de conexão
- ✅ Fácil personalização sem configurar DSN
- ❌ Código um pouco mais verboso

**Uso:**
```python
from conn_02 import conexao_sql

# Conecta usando configurações do config.py
conn = conexao_sql()

# Ou com parâmetros específicos
conn = conexao_sql(server="meu_servidor", database="meu_banco")
```

## Configuração

### Para conn_01.py - Configuração do DSN

1. Abra o "Fontes de Dados ODBC" no Windows:
   - Windows + R → `odbcad32.exe`
   
2. Crie um novo DSN:
   - Aba "DSN do Sistema" → "Adicionar"
   - Escolha "SQL Server Native Client 11.0"
   - Nome: `BD_UN-BC`
   - Servidor: `npaa7408`
   - Configure autenticação e banco de dados

### Para conn_02.py - Arquivo de Configuração

Edite o arquivo `config.py` com suas configurações:
```python
DATABASE_CONFIG = {
    "server": "npaa7408",
    "database": "bd_unbcdigital", 
    "trusted_connection": "yes",
    "driver": "SQL Server Native Client 11.0"
}
```

## Exemplos de Uso

### conn_01.py (DSN)
```python
from conn_01 import conexao_sql

# Conecta com retry automático (3 tentativas, 5s de delay)
conn = conexao_sql()

# Personalizando retry
conn = conexao_sql(retries=5, delay=10)

if conn:
    # Use a conexão
    cursor = conn.cursor()
    cursor.execute("SELECT 1")
    conn.close()
```

### conn_02.py (String de Conexão)
```python
from conn_02 import conexao_sql

# Usando configuração padrão do config.py
conn = conexao_sql()

# Sobrescrevendo parâmetros específicos
conn = conexao_sql(server="outro_servidor")

# Usando parâmetros completamente customizados
conn = conexao_sql(
    server="meu_servidor",
    database="meu_banco",
    trusted_connection="no"  # Para usar usuário/senha
)
```

## Qual Usar?

### Use conn_01.py quando:
- Você tem controle sobre o ambiente/máquina
- Prefere configuração centralizada no Windows
- Quer código mais simples
- Não precisa mudar configurações frequentemente

### Use conn_02.py quando:
- Trabalha em equipe ou múltiplos ambientes
- Precisa de portabilidade
- Quer versionamento das configurações
- Precisa de flexibilidade nos parâmetros

## Dependências

```bash
pip install pyodbc
```

## Executar Exemplos

```bash
# Teste conn_01.py (requer DSN configurado)
python conn_01.py

# Teste conn_02.py 
python exemplo_uso.py
```
