import psycopg2
from .db_config import conectar
from rich.console import Console
from rich.table import Table


def listar_apostas():
    conexao = conectar()
    if conexao:
        try:
            cursor = conexao.cursor()
            cursor.execute("SELECT id, nome, selecao, valor FROM apostas ORDER BY nome")
            apostas = cursor.fetchall()

            if not apostas:
                print("\nNenhuma aposta registrada ainda.")
                return

            console = Console()
            tabela = Table(title="Apostas da Copa do Mundo 2026")

            tabela.add_column("ID", justify="center", style="cyan", no_wrap=True)
            tabela.add_column("Nome", style="magenta")
            tabela.add_column("Seleção", style="green")
            tabela.add_column("Valor (R$)", justify="right", style="yellow")

            for aposta in apostas:
                tabela.add_row(str(aposta[0]), aposta[1], aposta[2], f"{aposta[3]:.2f}")

            console.print(tabela)

        except psycopg2.Error as erro:
            print(f"Erro ao listar apostas: {erro}")
        finally:
            cursor.close()
            conexao.close()