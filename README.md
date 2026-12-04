# acerto-de-contas-receitas-despesas
Programa em Python (terminal) que controla serviços prestados, vales e despesas de um prestador de serviço, com situação das despesas e saldo previsto. Projeto de Algoritmos.
# Acerto de Contas: receitas, despesas e vales

Projeto "Código que Resolve" da disciplina de Algoritmos (Profa. Andrea Marques).

**Grupo:** [número do grupo]

| Integrante | Papel |
|---|---|
| Jairo Santos | Pesquisador de campo |
| Murilo Miranda | Projetista do algoritmo |
| Paulo Rodrigues | Testador |
| Lia Hevilyn | Comunicadora |

## O problema

O cliente é um familiar de um integrante do grupo (pai), prestador de serviço terceirizado que recebe por serviço entregue.

Hoje ele faz o acerto de contas à mão, no papel, com as somas na calculadora. Por isso:

- um serviço entregue pode passar despercebido na hora de cobrar;
- um vale pode ser esquecido no desconto;
- contas como luz e água podem vencer por esquecimento de algum boleto pendente.

Isso pode causar prejuízo financeiro: dinheiro que ele deixa de receber e contas pagas com atraso.

## O que o programa faz

- **Registra serviços (receitas):** descrição, valor, quantidade de vezes e data de entrega. O total do serviço é calculado automaticamente.
- **Registra vales:** valor e data de recebimento. O valor é descontado do total.
- **Cadastra despesas:** descrição, valor e dia do vencimento.
- **Mostra a situação de cada despesa:** `VENCIDA`, `ATENÇÃO` (vence em até 3 dias), `EM DIA` ou `PAGA`.
- **Marca uma despesa como paga**, descontando o valor do saldo.
- **Mostra o resumo de receitas e despesas:** valor atual, despesas pendentes e saldo previsto, com **alerta** quando o saldo previsto fica negativo.
- **Gera o relatório final:** serviços realizados, vales recebidos e valores bruto e líquido.

## Como executar

Requisitos: Python 3.6 ou mais novo. Não é preciso instalar nenhuma biblioteca.

1. Baixe o arquivo `main.py` (ou clone o repositório):
   ```
   git clone https://github.com/[usuario]/acerto-de-contas-receitas-despesas.git
   cd acerto-de-contas-receitas-despesas
   ```
2. Execute no terminal:
   ```
   python main.py
   ```
3. Informe o valor que você tem atualmente e o dia de hoje (1 a 31). Depois escolha as opções do menu até finalizar.

## Exemplo de uso (dados fictícios)

| Passo | Entrada |
|---|---|
| Valor atual | R$ 100,00 |
| Dia de hoje | 10 |
| Serviço | "Pintura", R$ 50,00, 3 vezes |
| Vale | R$ 40,00 |
| Despesa | "Luz", R$ 80,00, vencimento no dia 12 |

Resultado esperado:

- Luz aparece como **ATENÇÃO**, porque vence em 2 dias.
- Saldo previsto: R$ 210,00 (100 + 150 − 40) menos R$ 80,00 de despesa pendente = **R$ 130,00**.
- No relatório final: valor bruto R$ 150,00 e valor líquido R$ 110,00.

## Conteúdos de Algoritmos utilizados

- Menu em laço `while`, que repete até o usuário finalizar
- Laço `for` para listar e somar
- Condicionais `if / elif / else` (situação das despesas, alerta de saldo negativo)
- Listas e dicionários para guardar serviços, vales e despesas
- Strings, f-strings e formatação de valores

## Observações

- Os dados ficam na memória enquanto o programa está aberto, pois ainda não vimos arquivos.
- Todos os nomes e valores usados nos exemplos e nos testes são **fictícios**.
- O programa usa apenas recursos nativos do Python, sem bibliotecas externas.
