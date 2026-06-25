import psycopg2
from .db_config import conectar


def popular_apostas():
    """Insere apostas de exemplo na tabela 'apostas' (útil para testes)."""

    apostas_exemplo = [
        ("João", "Brasil", 50.0),
        ("Maria", "Argentina", 30.0),
        ("Pedro", "França", 100.0),
        ("Ana", "Brasil", 25.0),
        ("Carlos", "Alemanha", 15.0),
        ("Julia", "Argentina", 60.0),
    ]

    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor()
            sql = "INSERT INTO apostas (nome, selecao, valor) VALUES (%s, %s, %s)"
            cursor.executemany(sql, apostas_exemplo)
            conexao.commit()
            print(f"{cursor.rowcount} apostas de exemplo inseridas com sucesso!")
        except psycopg2.Error as erro:
            print(f"Erro ao popular apostas: {erro}")
            conexao.rollback()
        finally:
            cursor.close()
            conexao.close()


if __name__ == "__main__":
    popular_apostas()