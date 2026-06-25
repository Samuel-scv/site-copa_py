import psycopg2
from func.db_config import conectar

def incluir_aposta():
    print("\n--- Nova Aposta ---")
    nome = input("Nome do apostador: ")
    selecao = input("Seleção campeã: ")
    
    while True:
        try:
            valor = float(input("Valor da aposta (mínimo R$ 10): "))
            if valor >= 10:
                break
            print("O valor mínimo é de R$ 10!")
        except ValueError:
            print("Por favor, digite um número válido.")

    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor()
            sql = "INSERT INTO apostas (nome, selecao, valor) VALUES (%s, %s, %s)"
            cursor.execute(sql, (nome, selecao, valor))
            conexao.commit()
            print(f"Aposta de {nome} registrada com sucesso!")
        except psycopg2.Error as erro:
            print(f"Erro ao inserir aposta: {erro}")
            conexao.rollback()
        finally:
            cursor.close()
            conexao.close()