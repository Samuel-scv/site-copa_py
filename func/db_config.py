import os
import psycopg2
 
def conectar():
    try:
        conexao = psycopg2.connect(
            host="ep-noisy-pine-adbitelf-pooler.c-2.us-east-1.aws.neon.tech",
            dbname="neondb",
            user="neondb_owner",
            password='npg_0tJWdLE8cxUP'
        )
        return conexao
    except psycopg2.Error as erro:
        print(f"Erro ao conectar ao banco de dados: {erro}")
        return None