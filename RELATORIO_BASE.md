# Relatório Técnico — Sistema de Gestão de Pedidos "Tia do Café"

> **Nota para o grupo:** Este documento serve como base pronta para montar o relatório final em PDF e estudar para a apresentação do seminário de Estrutura de Dados.

---

## 1. Cenário do Projeto e Justificativa da Estrutura de Dados

### 1.1 O Cenário: Hamburgueria "Tia do Café"
A hamburgueria **"Tia do Café"** atende clientes presenciais que fazem pedidos de lanches, combos e cafés especiais. No horário de pico, a cozinha precisa de um controle simples e confiável para saber:
- qual pedido chegou primeiro e deve ser preparado agora;
- quais pedidos ainda estão aguardando;
- onde está o pedido de um cliente específico que veio perguntar no balcão;
- qual o volume de trabalho atual (quantidade de pedidos, valor total e tempo estimado de espera).

Cada pedido registra cinco informações:
1. `numero`: identificador sequencial gerado automaticamente (`1, 2, 3...`);
2. `cliente`: nome do cliente;
3. `item`: nome do lanche ou combo;
4. `valor`: preço do pedido em reais (`R$`);
5. `tempo_preparo`: tempo estimado de preparo em minutos.

### 1.2 Por que usar uma Fila (FIFO) com Lista Encadeada?
No atendimento de uma hamburgueria, a regra natural é **FIFO (*First In, First Out*)**: o primeiro cliente a fazer o pedido deve ser o primeiro a ser atendido. A estrutura de dados que modela exatamente essa regra é a **Fila**.

Para implementar essa fila manualmente sem usar estruturas prontas do Python (`list`, `dict`, `deque`), utilizamos uma **Lista Encadeada Simples** com dois ponteiros na classe `FilaPedidos`:
- **`inicio`**: aponta sempre para o primeiro nó da fila (o pedido mais antigo, pronto para sair).
- **`fim`**: aponta sempre para o último nó da fila (onde novos pedidos são encadeados).

Cada pedido fica guardado dentro de um objeto `No`, que possui dois atributos: `pedido` (os dados) e `proximo` (o ponteiro para o próximo nó, ou `None` quando é o último).

```text
self.inicio                                                  self.fim
    |                                                            |
    v                                                            v
[ Pedido #1 | proximo ] -> [ Pedido #2 | proximo ] -> [ Pedido #3 | None ]
```

Essa organização permite que a fila cresça dinamicamente conforme novos clientes chegam, sem precisar reservar um tamanho fixo na memória e sem precisar deslocar elementos quando um pedido é finalizado.

---

## 2. Análise de Complexidade (Big-O) das 5 Operações

Abaixo está a análise detalhada das cinco operações implementadas em `fila.py`, indicando o comportamento de **melhor**, **médio** e **pior caso** e apontando o trecho exato do código responsável pela complexidade (onde $n$ representa o número de pedidos atualmente na fila).

### Resumo Geral

| Operação | Melhor Caso | Caso Médio | Pior Caso | Possui laço? |
| :--- | :---: | :---: | :---: | :---: |
| `inserir_pedido` | $O(1)$ | $O(1)$ | $O(1)$ | Não |
| `atender_pedido` | $O(1)$ | $O(1)$ | $O(1)$ | Não |
| `buscar_pedido` | $O(1)$ | $O(n)$ | $O(n)$ | Sim (`while`) |
| `listar_pedidos` | $O(n)$ | $O(n)$ | $O(n)$ | Sim (`while`) |
| `resumo_fila` | $O(n)$ | $O(n)$ | $O(n)$ | Sim (`while`) |

---

### 2.1 `inserir_pedido(cliente, item, valor, tempo_preparo)` — Complexidade: $O(1)$
- **Melhor, médio e pior caso:** sempre **$O(1)$** (tempo constante).
- **Por quê?** Independentemente de a fila ter 1 ou 10.000 pedidos, não precisamos percorrê-la para achar o final, pois mantemos o ponteiro `self.fim`.
- **Trecho responsável em `fila.py`:**
  ```python
  if self.esta_vazia():
      self.inicio = novo_no
      self.fim = novo_no
  else:
      self.fim.proximo = novo_no
      self.fim = novo_no
  ```
  Como há apenas criação do nó e atribuição direta de ponteiros (sem nenhum laço `while` ou `for`), o número de passos é sempre fixo.

---

### 2.2 `atender_pedido()` — Complexidade: $O(1)$
- **Melhor, médio e pior caso:** sempre **$O(1)$** (tempo constante).
- **Por quê?** O pedido mais antigo está sempre diretamente em `self.inicio`. Para removê-lo, basta mover o ponteiro `self.inicio` para `self.inicio.proximo` (e zerar `self.fim = None` se a fila ficar vazia).
- **Trecho responsável em `fila.py`:**
  ```python
  pedido_atendido = self.inicio.pedido
  self.inicio = self.inicio.proximo

  if self.inicio is None:
      self.fim = None
  ```
  Não há laços e nenhum outro nó precisa ser deslocado na memória.

---

### 2.3 `buscar_pedido(termo)` — Complexidade: $O(n)$
Aqui faz diferença separar os casos, porque o método retorna imediatamente assim que encontra o pedido:
- **Melhor caso — $O(1)$:** o pedido procurado é logo o primeiro da fila (`self.inicio`). O laço executa apenas 1 iteração e já faz `return pedido`.
- **Caso médio — $O(n)$:** o pedido está aproximadamente no meio da fila, exigindo cerca de $n / 2$ comparações. Na notação Big-O, ignoramos a constante $\frac{1}{2}$, resultando em $O(n)$.
- **Pior caso — $O(n)$:** o pedido é o último da fila ou **não existe** na fila. O ponteiro auxiliar `atual` precisa passar por todos os $n$ nós até chegar em `None`.
- **Trecho responsável em `fila.py`:**
  ```python
  atual = self.inicio
  while atual is not None:
      pedido = atual.pedido
      if str(pedido.numero) == termo_limpo:
          return pedido
      if termo_minusculo in pedido.cliente.lower():
          return pedido
      atual = atual.proximo
  ```
  O laço `while atual is not None` cresce linearmente de acordo com a quantidade $n$ de nós na fila.

---

### 2.4 `listar_pedidos()` — Complexidade: $O(n)$
- **Melhor, médio e pior caso:** sempre **$O(n)$** (exceto no caso trivial de fila vazia, que termina imediatamente em $O(1)$).
- **Por quê?** Para mostrar todos os pedidos na ordem de chegada, o algoritmo é obrigado a visitar todos os $n$ nós, do `inicio` até o último nó que aponta para `None`.
- **Trecho responsável em `fila.py`:**
  ```python
  atual = self.inicio
  posicao = 1
  while atual is not None:
      print(f"{posicao}º na fila -> {atual.pedido}")
      atual = atual.proximo
      posicao = posicao + 1
  ```
  O laço `while` executa exatamente $n$ vezes.

---

### 2.5 `resumo_fila()` — Complexidade: $O(n)$
- **Melhor, médio e pior caso:** sempre **$O(n)$** (quando há $n$ pedidos na fila).
- **Por quê?** Para calcular a quantidade de pedidos pendentes, somar os valores em reais e somar o tempo total de preparo, o método precisa percorrer todos os $n$ nós da fila exatamente uma vez.
- **Trecho responsável em `fila.py`:**
  ```python
  atual = self.inicio
  while atual is not None:
      quantidade = quantidade + 1
      valor_total = valor_total + atual.pedido.valor
      tempo_total = tempo_total + atual.pedido.tempo_preparo
      atual = atual.proximo
  ```
  O laço `while` visita cada um dos $n$ nós realizando somas simples em tempo constante por iteração, totalizando $O(n)$.

---

## 3. Discussão Final e Comparação com Alternativas

### Por que a Fila Encadeada foi a escolha adequada?
Em uma hamburgueria, as duas operações mais frequentes durante o expediente são **registrar novos pedidos** (no final) e **finalizar o próximo pedido** (no início). Com a **Fila Encadeada usando ponteiros `inicio` e `fim`**, essas duas operações principais custam **$O(1)$**, garantindo máxima eficiência e respeitando naturalmente a ordem de chegada (FIFO).

### Comparação com outras estruturas de dados

1. **Vetor / Lista comum do Python (`list`)**
   - **Inserção no final (`append`):** $O(1)$ amortizado.
   - **Remoção no início (`pop(0)`):** **$O(n)$**, pois todos os demais elementos precisam ser deslocados uma posição para a esquerda na memória.
   - **Conclusão:** para uma fila com muitos pedidos, a Lista Encadeada leva vantagem na remoção do início ($O(1)$ contra $O(n)$), além de não exigir realocação de blocos contíguos de memória.

2. **Tabela Hash (`dict`)**
   - **Busca por chave (ex.: número do pedido):** **$O(1)$** no caso médio — muito mais rápida do que a busca linear $O(n)$ da lista encadeada.
   - **Limitação para o cenário:** uma tabela hash clássica é pensada para acesso rápido por chave, não para gerenciar uma fila FIFO com ponteiros de início/fim e remoção sequencial de atendimento.
   - **Conclusão:** se a prioridade principal do sistema fosse fazer milhares de buscas por número do pedido sem se preocupar com ordem, a Tabela Hash seria superior; porém, na "Tia do Café", a prioridade central é a **ordem de atendimento**, tornando a Fila Encadeada mais adequada.

3. **Pilha (LIFO — *Last In, First Out*)**
   - Embora também tenha inserção e remoção em $O(1)$ no topo, a Pilha atenderia sempre o **último** cliente que chegou, deixando o primeiro cliente esperando indefinidamente (injusto no contexto de uma hamburgueria).

---

## 4. Mini Roteiro de Apresentação (Seminário — 12 Minutos)

Dica: se o grupo tiver 2 ou 3 integrantes, basta dividir os blocos abaixo entre vocês.

### Bloco 1 — Introdução e Cenário (2 minutos)
- Apresentem o grupo e o tema: sistema de gestão de pedidos no terminal para a hamburgueria **"Tia do Café"**.
- Expliquem o problema real: em horários movimentados, é preciso respeitar a ordem de chegada (FIFO), consultar pedidos e saber quanto tempo de espera há na cozinha.
- Ressaltem a regra principal: **nenhuma estrutura pronta do Python (`list`, `dict`, `deque`) foi usada para gerenciar a fila** — tudo foi construído manualmente com nós e ponteiros.

### Bloco 2 — Explicação da Estrutura de Dados no Código `fila.py` (3 minutos)
- Mostrem no slide ou no editor as 3 classes de `fila.py`:
  1. `Pedido`: apenas guarda os 5 dados (`numero`, `cliente`, `item`, `valor`, `tempo_preparo`).
  2. `No`: uma "caixinha" que guarda um `Pedido` e o ponteiro `proximo`.
  3. `FilaPedidos`: controla apenas `inicio`, `fim` e `proximo_numero`.
- Desenhem no quadro (ou slide) o fluxo de ponteiros:
  - **Inserir (`inserir_pedido`):** `self.fim.proximo = novo_no` e depois `self.fim = novo_no`.
  - **Atender (`atender_pedido`):** `self.inicio = self.inicio.proximo` (e lembrar de explicar o caso de borda quando era o último elemento: `self.fim = None`).

### Bloco 3 — Demonstração Ao Vivo no Terminal (3 minutos)
Rode `python main.py` e siga esta sequência rápida:
1. **Mostrar tratamento de fila vazia:** aperte `2` (atender) ou `5` (resumo) com a fila vazia para provar que o sistema não dá erro.
2. **Carregar pedidos de teste:** aperte `6` para inserir 4 pedidos de uma vez e aperte `4` para listar na ordem de chegada.
3. **Inserir 1 pedido manual e testar validação:** aperte `1`, digite uma letra no valor ou um valor negativo para mostrar o `try/except ValueError` funcionando, e depois cadastre um pedido válido.
4. **Buscar e Resumo:** aperte `3` e busque por um nome (ex.: `Carla`) e depois por um nome inexistente; aperte `5` para mostrar quantidade, valor total e tempo total.
5. **Atender (FIFO):** aperte `2` e depois `4` para provar que o **Pedido #1** saiu e o **Pedido #2** virou o novo `inicio`.

### Bloco 4 — Complexidade Big-O e Discussão Final (3 minutos)
- Apresentem a tabela de Big-O apontando o motivo no código:
  - `inserir_pedido` e `atender_pedido`: **$O(1)$** (sem laço, acesso direto via `fim` e `inicio`).
  - `buscar_pedido`: **$O(1)$** no melhor caso (primeiro da fila) e **$O(n)$** no médio/pior caso (laço `while`).
  - `listar_pedidos` e `resumo_fila`: **$O(n)$** (sempre percorrem todos os nós).
- Fechem comparando com alternativas:
  - Por que não vetor/lista comum? Porque remover o primeiro elemento desloca todos os outros ($O(n)$).
  - Por que não Tabela Hash? Busca é $O(1)$, mas não modela o atendimento por ordem de chegada.

### Bloco 5 — Encerramento e Perguntas da Banca (1 minuto)
- Agradeçam e abram para perguntas.

#### Perguntas comuns do professor (e respostas prontas):
- **"Por que vocês precisam do ponteiro `fim`?"**  
  *Resposta:* Sem o ponteiro `fim`, para inserir no final teríamos que percorrer toda a fila do `inicio` até o último nó, mudando `inserir_pedido` de $O(1)$ para $O(n)$.
- **"Por que usar uma variável `atual = self.inicio` nos laços `while`?"**  
  *Resposta:* Porque se avançássemos `self.inicio` diretamente durante uma busca ou listagem, perderíamos a referência dos primeiros nós e apagaríamos a fila sem querer.
- **"O que acontece quando atendemos o único pedido restante na fila?"**  
  *Resposta:* `self.inicio` passa a ser `None`, e nosso `if self.inicio is None:` também coloca `self.fim = None`, deixando a fila limpa para futuras inserções.
