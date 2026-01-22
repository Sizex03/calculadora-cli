def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


def divisao(a, b):
    if b == 0:
        return None
    return a / b


def mostrar_menu():
    print("\n=== CALCULADORA ===")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("0 - Sair")


def main():
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "0":
            print("Encerrando a calculadora...")
            break

        if opcao in ["1", "2", "3", "4"]:
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Erro: digite apenas números.")
                continue

            if opcao == "1":
                resultado = soma(num1, num2)

            elif opcao == "2":
                resultado = subtracao(num1, num2)

            elif opcao == "3":
                resultado = multiplicacao(num1, num2)

            elif opcao == "4":
                resultado = divisao(num1, num2)
                if resultado is None:
                    print("Erro: divisão por zero.")
                    continue

            print(f"Resultado: {resultado}")

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
