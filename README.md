# Hamburgueria Tia do Café — Sistema de Gestão de Pedidos (Fila Encadeada)

Projeto final da disciplina de **Estrutura de Dados** (Análise e Desenvolvimento de Sistemas - ADS).  
O sistema gerencia os pedidos de uma hamburgueria diretamente no terminal, garantindo atendimento justo por ordem de chegada usando uma **Fila (FIFO — *First In, First Out*)** implementada manualmente com **Lista Encadeada**.

---

## Estrutura de Dados Escolhida

Foi implementada uma **Fila com Lista Encadeada Simples** e dois ponteiros (`inicio` e `fim`), **sem utilizar estruturas prontas do Python** (`list`, `dict`, `deque`, etc.) para armazenar os pedidos.

```text
inicio                                                        fim
  |                                                            |
  v                                                            v
[ Pedido #1 | proximo ] -> [ Pedido #2 | proximo ] -> [ Pedido #3 | None ]
```

- **`Pedido`**: guarda os dados do pedido (`numero`, `cliente`, `item`, `valor` e `tempo_preparo`).
- **`No`**: encapsula um `Pedido` e mantém o ponteiro `proximo` apontando para o próximo nó da fila.
- **`FilaPedidos`**: controla a fila através dos ponteiros `inicio` (próximo a ser atendido) e `fim` (onde novos pedidos entram).

---

## Funcionalidades e Complexidade (Big-O)

| Operação | Método em `fila.py` | Complexidade |
| :--- | :--- | :--- |
| Inserir pedido no final da fila | `inserir_pedido` | **O(1)** |
| Atender/finalizar próximo pedido (FIFO) | `atender_pedido` | **O(1)** |
| Buscar pedido por número ou cliente | `buscar_pedido` | **O(n)** (melhor caso: O(1)) |
| Listar todos os pedidos na ordem de chegada | `listar_pedidos` | **O(n)** |
| Resumo da fila (pendentes, total em R$ e tempo) | `resumo_fila` | **O(n)** |

O menu no terminal também oferece uma opção para **carregar pedidos de teste** (opção `6`) para facilitar demonstrações rápidas, além de validar entradas inválidas e tratar fila vazia sem interromper a execução.

---

## Arquivos do Projeto

- `fila.py` — Implementação manual das classes `Pedido`, `No` e `FilaPedidos`.
- `main.py` — Interface interativa no terminal, validação de entradas e pedidos de teste.
- `README.md` — Documentação geral do repositório.
- `RELATORIO_BASE.md` — Texto-base para o relatório em PDF e roteiro de 12 minutos para o seminário.

---

## Como Executar

### Pré-requisitos
- **Python 3** instalado (não é necessária nenhuma biblioteca externa).

### Passo a passo
1. Clone ou baixe este repositório e abra o terminal na pasta do projeto.
2. Execute o comando abaixo:

```bash
python main.py
```

*(No Linux ou macOS, caso necessário, utilize `python3 main.py`.)*

3. Navegue pelas opções digitando o número desejado no menu:
   - Use a opção **`6`** para carregar 4 pedidos de exemplo rapidamente.
   - Use **`4`** para listar, **`5`** para ver o resumo, **`3`** para buscar e **`2`** para atender o primeiro da fila.
