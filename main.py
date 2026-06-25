from func.incluir import incluir_aposta
from func.listar import listar_apostas
from func.alterar import alterar_aposta
from func.excluir import excluir_aposta
from func.simular import simular_resultado


def exibir_menu():
    print("\n" + "=" * 30)
    print(" 🏆 BOLÃO COPA DO MUNDO 2026 🏆 ")
    print("=" * 30)
    print("1. Incluir aposta")
    print("2. Listar apostas")
    print("3. Alterar aposta")
    print("4. Excluir aposta")
    print("5. Simular resultado")
    print("0. Sair")
    print("=" * 30)


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            incluir_aposta()
        elif opcao == '2':
            listar_apostas()
        elif opcao == '3':
            alterar_aposta()
        elif opcao == '4':
            excluir_aposta()
        elif opcao == '5':
            simular_resultado()
        elif opcao == '0':
            print("Saindo do sistema. Boa sorte nas apostas!")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()