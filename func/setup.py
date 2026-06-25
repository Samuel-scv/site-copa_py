import psycopg2
from .db_config import conectar
 
 
def criar_tabela():
    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor()
            sql = """
            CREATE TABLE IF NOT EXISTS apostas (
                id SERIAL PRIMARY KEY,
                nome VARCHAR(100) NOT NULL,
                selecao VARCHAR(50) NOT NULL,
                valor NUMERIC(10,2) NOT NULL CHECK (valor >= 10)
            )
            """
            cursor.execute(sql)
            conexao.commit()
            print("Tabela 'apostas' verificada/criada com sucesso.")
        except psycopg2.Error as erro:
            print(f"Erro ao criar tabela: {erro}")
            conexao.rollback()
        finally:
            cursor.close()
            conexao.close()
 
 
if __name__ == "__main__":
    criar_tabela()
 