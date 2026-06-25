"""
Calculadora Python - Terminal
Suporta operações básicas e avançadas com tratamento de erros robusto.
"""

import math


# ── Operações ──────────────────────────────────────────────────────────────────

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("Divisão por zero não é permitida.")
    return a / b

def potencia(a, b):
    return a ** b

def raiz_quadrada(a):
    if a < 0:
        raise ValueError("Raiz quadrada de número negativo não é suportada.")
    return math.sqrt(a)

def modulo(a, b):
    if b == 0:
        raise ZeroDivisionError("Módulo por zero não é permitido.")
    return a % b

def divisao_inteira(a, b):
    if b == 0:
        raise ZeroDivisionError("Divisão inteira por zero não é permitida.")
    return a // b


# ── Interface ──────────────────────────────────────────────────────────────────

def exibir_menu():
    print("\n" + "=" * 44)
    print("         CALCULADORA PYTHON")
    print("=" * 44)
    print("  Operações básicas:")
    print("   1  Soma              (+)")
    print("   2  Subtração         (−)")
    print("   3  Multiplicação     (×)")
    print("   4  Divisão           (÷)")
    print()
    print("  Operações avançadas:")
    print("   5  Potência          (**)")
    print("   6  Raiz quadrada     (√)")
    print("   7  Módulo            (%)")
    print("   8  Divisão inteira   (//)")
    print()
    print("   0  Sair")
    print("=" * 44)


def ler_numero(prompt):
    """Lê e valida um número do usuário (inteiro ou decimal)."""
    while True:
        entrada = input(prompt).strip().replace(",", ".")
        try:
            return float(entrada)
        except ValueError:
            print(f"  [!] '{entrada}' não é um número válido. Tente novamente.")


def ler_opcao(prompt, opcoes_validas):
    """Lê e valida uma opção de menu."""
    while True:
        entrada = input(prompt).strip()
        if entrada in opcoes_validas:
            return entrada
        print(f"  [!] Opção inválida. Escolha uma de: {', '.join(opcoes_validas)}")


def formatar_numero(n):
    """Remove casas decimais desnecessárias para exibição limpa."""
    if isinstance(n, float) and n.is_integer():
        return str(int(n))
    # Exibe até 10 casas significativas sem zeros à direita
    return f"{n:.10g}"


# ── Loop principal ─────────────────────────────────────────────────────────────

def main():
    print("\nBem-vindo à Calculadora Python!")
    resultado_anterior = None  # Armazena o último resultado para cálculos contínuos

    while True:
        exibir_menu()

        # Mostra o resultado anterior disponível para reutilização
        if resultado_anterior is not None:
            print(f"  Último resultado: {formatar_numero(resultado_anterior)}")

        opcao = ler_opcao("  Escolha uma operação: ", {"0", "1", "2", "3", "4", "5", "6", "7", "8"})

        if opcao == "0":
            print("\nAté logo!\n")
            break

        try:
            # Operação de raiz quadrada requer apenas um operando
            if opcao == "6":
                # Oferece reutilizar o resultado anterior se existir
                if resultado_anterior is not None:
                    usar = ler_opcao(
                        f"  Usar resultado anterior ({formatar_numero(resultado_anterior)})? [s/n]: ",
                        {"s", "n", "S", "N"}
                    ).lower()
                    a = resultado_anterior if usar == "s" else ler_numero("  Número: ")
                else:
                    a = ler_numero("  Número: ")

                resultado = raiz_quadrada(a)
                print(f"\n  √{formatar_numero(a)} = {formatar_numero(resultado)}")

            else:
                # Operações com dois operandos
                operadores = {
                    "1": "+", "2": "−", "3": "×", "4": "÷",
                    "5": "**", "7": "%", "8": "//"
                }
                simbolo = operadores[opcao]

                # Primeiro operando — oferece reutilizar resultado anterior
                if resultado_anterior is not None:
                    usar = ler_opcao(
                        f"  Usar resultado anterior ({formatar_numero(resultado_anterior)}) como primeiro número? [s/n]: ",
                        {"s", "n", "S", "N"}
                    ).lower()
                    a = resultado_anterior if usar == "s" else ler_numero("  Primeiro número: ")
                else:
                    a = ler_numero("  Primeiro número: ")

                b = ler_numero("  Segundo número: ")

                # Executa a operação escolhida
                operacoes = {
                    "1": somar, "2": subtrair, "3": multiplicar, "4": dividir,
                    "5": potencia, "7": modulo, "8": divisao_inteira
                }
                resultado = operacoes[opcao](a, b)
                print(f"\n  {formatar_numero(a)} {simbolo} {formatar_numero(b)} = {formatar_numero(resultado)}")

            resultado_anterior = resultado

        except ZeroDivisionError as e:
            print(f"\n  [ERRO] {e}")
        except ValueError as e:
            print(f"\n  [ERRO] {e}")
        except OverflowError:
            print("\n  [ERRO] Resultado muito grande para ser representado.")

        # Pausa antes de voltar ao menu
        input("\n  Pressione Enter para continuar...")


if __name__ == "__main__":
    main()
