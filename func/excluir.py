import psycopg2
from .db_config import conectar


def excluir_aposta():
    print("\n--- Excluir Aposta ---")
    id_aposta = input("Digite o ID da aposta que deseja excluir: ")

    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor()
            sql = "DELETE FROM apostas WHERE id = %s"
            cursor.execute(sql, (id_aposta,))
            conexao.commit()

            if cursor.rowcount > 0:
                print("Aposta excluída com sucesso!")
            else:
                print("Nenhuma aposta encontrada com este ID.")
        except psycopg2.Error as erro:
            print(f"Erro ao excluir aposta: {erro}")
            conexao.rollback()
        finally:
            cursor.close()
            conexao.close()