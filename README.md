# Calculadora Python

Calculadora de terminal com operações básicas e avançadas, cálculos contínuos e tratamento de erros robusto.

## Requisitos

- Python 3.6 ou superior
- Sem dependências externas (usa apenas `math` da biblioteca padrão)

## Como executar

```bash
python calculadora.py
```

## Operações disponíveis

| Opção | Operação        | Símbolo | Exemplo           |
|-------|-----------------|---------|-------------------|
| 1     | Soma            | `+`     | `10 + 5 = 15`     |
| 2     | Subtração       | `−`     | `10 − 3 = 7`      |
| 3     | Multiplicação   | `×`     | `4 × 6 = 24`      |
| 4     | Divisão         | `÷`     | `9 ÷ 2 = 4.5`     |
| 5     | Potência        | `**`    | `2 ** 8 = 256`    |
| 6     | Raiz quadrada   | `√`     | `√144 = 12`       |
| 7     | Módulo          | `%`     | `17 % 5 = 2`      |
| 8     | Divisão inteira | `//`    | `17 // 5 = 3`     |
| 0     | Sair            | —       | —                 |

## Funcionalidades

**Cálculos contínuos** — após cada resultado, o programa pergunta se você quer usá-lo como primeiro operando da próxima operação, permitindo encadear cálculos sem redigitar valores.

**Validação de entradas** — aceita vírgula (`,`) ou ponto (`.`) como separador decimal. Entradas não numéricas geram uma mensagem de erro e solicitam nova entrada, sem encerrar o programa.

**Erros tratados:**

| Situação                        | Mensagem exibida                                      |
|---------------------------------|-------------------------------------------------------|
| Divisão / módulo / `//` por zero | `[ERRO] Divisão por zero não é permitida.`           |
| Raiz de número negativo         | `[ERRO] Raiz quadrada de número negativo não é suportada.` |
| Entrada não numérica            | `[!] 'abc' não é um número válido. Tente novamente.` |
| Resultado muito grande          | `[ERRO] Resultado muito grande para ser representado.` |

## Exemplos de uso

### Cálculo simples

```
Escolha uma operação: 3
Primeiro número: 7
Segundo número: 8

  7 × 8 = 56
```

### Encadeamento de operações

```
Escolha uma operação: 1
Primeiro número: 100
Segundo número: 44

  100 + 44 = 144

Escolha uma operação: 6
Usar resultado anterior (144)? [s/n]: s

  √144 = 12
```

### Erro e recuperação

```
Escolha uma operação: 4
Primeiro número: 9
Segundo número: 0

  [ERRO] Divisão por zero não é permitida.

  Pressione Enter para continuar...
```

## Estrutura do código

```
calculadora.py
├── Operações         somar, subtrair, multiplicar, dividir,
│                     potencia, raiz_quadrada, modulo, divisao_inteira
├── Interface         exibir_menu, ler_numero, ler_opcao, formatar_numero
└── Loop principal    main
```

Cada operação é isolada em sua própria função e lança exceções tipadas (`ZeroDivisionError`, `ValueError`), capturadas centralmente no loop principal.
