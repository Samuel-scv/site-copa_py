import psycopg2
from .db_config import conectar
from rich.console import Console
from rich.table import Table


def simular_resultado():
    print("\n--- Simular Resultado ---")
    selecao_campea = input("Qual seleção foi a campeã? ")

    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor()

            # Pega o valor total de TODAS as apostas
            cursor.execute("SELECT SUM(valor) FROM apostas")
            total_arrecadado = cursor.fetchone()[0]

            if total_arrecadado is None:
                print("Não há apostas cadastradas para simular.")
                return

            # Pega os vencedores
            cursor.execute("SELECT nome, valor FROM apostas WHERE selecao ILIKE %s", (selecao_campea,))
            vencedores = cursor.fetchall()

            if not vencedores:
                print(f"\nNinguém apostou na {selecao_campea}. A casa ganha tudo!")
                return

            # Calcula o valor total apostado apenas nos vencedores
            total_vencedores = sum(vencedor[1] for vencedor in vencedores)

            console = Console()
            tabela = Table(title=f"Vencedores - Campeã: {selecao_campea.title()}\nTotal do Prêmio: R$ {total_arrecadado:.2f}")

            tabela.add_column("Nome", style="magenta")
            tabela.add_column("Apostou (R$)", justify="right", style="cyan")
            tabela.add_column("Prêmio Recebido (R$)", justify="right", style="green")

            # Distribuição proporcional
            for vencedor in vencedores:
                nome = vencedor[0]
                valor_apostado = vencedor[1]
                proporcao = valor_apostado / total_vencedores
                premio = total_arrecadado * proporcao
                tabela.add_row(nome, f"{valor_apostado:.2f}", f"{premio:.2f}")

            console.print(tabela)

        except psycopg2.Error as erro:
            print(f"Erro ao simular resultado: {erro}")
        finally:
            cursor.close()
            conexao.close()