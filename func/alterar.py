import psycopg2
from .db_config import conectar


def alterar_aposta():
    print("\n--- Alterar Aposta ---")
    id_aposta = input("Digite o ID da aposta que deseja alterar: ")

    nome = input("Novo nome: ")
    selecao = input("Nova seleção: ")
    valor = float(input("Novo valor (mínimo R$ 10): "))

    if valor < 10:
        print("Operação cancelada: O valor mínimo é R$ 10.")
        return

    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor()
            sql = "UPDATE apostas SET nome = %s, selecao = %s, valor = %s WHERE id = %s"
            cursor.execute(sql, (nome, selecao, valor, id_aposta))
            conexao.commit()

            if cursor.rowcount > 0:
                print("Aposta atualizada com sucesso!")
            else:
                print("Nenhuma aposta encontrada com este ID.")
        except psycopg2.Error as erro:
            print(f"Erro ao atualizar aposta: {erro}")
            conexao.rollback()
        finally:
            cursor.close()
            conexao.close()