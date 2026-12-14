
class Pedido:

    def __init__(self, numero, cliente, item, valor, tempo_preparo):
        self.numero = numero
        self.cliente = cliente
        self.item = item
        self.valor = valor
        self.tempo_preparo = tempo_preparo

    def __str__(self):
        
        valor_formatado = f"R$ {self.valor:.2f}".replace(".", ",")
        return (
            f"Pedido #{self.numero} | Cliente: {self.cliente} | "
            f"Item: {self.item} | Valor: {valor_formatado} | "
            f"Preparo: {self.tempo_preparo} min"
        )


class No:
    """
    Representa um nó da Lista Encadeada.
    Cada nó guarda um objeto Pedido e um ponteiro para o próximo nó da fila.
    """

    def __init__(self, pedido):
        self.pedido = pedido
        # Começa apontando para None porque ainda não existe um nó depois dele
        self.proximo = None


class FilaPedidos:
    
    def __init__(self):
      
        self.inicio = None
        self.fim = None
        self.proximo_numero = 1

    def esta_vazia(self):
        return self.inicio is None

    def inserir_pedido(self, cliente, item, valor, tempo_preparo):
        novo_pedido = Pedido(
            self.proximo_numero,
            cliente,
            item,
            valor,
            tempo_preparo
        )
        self.proximo_numero = self.proximo_numero + 1

        novo_no = No(novo_pedido)

        if self.esta_vazia():
           
            self.inicio = novo_no
            self.fim = novo_no
        else:
    
            self.fim.proximo = novo_no
            self.fim = novo_no

        return novo_pedido

    def atender_pedido(self):
        if self.esta_vazia():

            return None


        pedido_atendido = self.inicio.pedido

        self.inicio = self.inicio.proximo

        if self.inicio is None:
            self.fim = None

        return pedido_atendido

    def buscar_pedido(self, termo):

        if self.esta_vazia():
            return None

        termo_limpo = str(termo).strip()
        if termo_limpo == "":
            return None

        termo_minusculo = termo_limpo.lower()
        atual = self.inicio

        while atual is not None:
            pedido = atual.pedido
            if str(pedido.numero) == termo_limpo:
                return pedido

            if termo_minusculo in pedido.cliente.lower():
                return pedido

            atual = atual.proximo


        return None

    def listar_pedidos(self):

        if self.esta_vazia():
            print("\nA fila de pedidos está vazia no momento.")
            return

        print("\n--- PEDIDOS AGUARDANDO NA FILA (ORDEM DE CHEGADA) ---")

        atual = self.inicio
        posicao = 1

        while atual is not None:
            print(f"{posicao}º na fila -> {atual.pedido}")
            atual = atual.proximo
            posicao = posicao + 1

    def resumo_fila(self):

        quantidade = 0
        valor_total = 0.0
        tempo_total = 0

        atual = self.inicio
        
        while atual is not None:
            quantidade = quantidade + 1
            valor_total = valor_total + atual.pedido.valor
            tempo_total = tempo_total + atual.pedido.tempo_preparo
            atual = atual.proximo

        return quantidade, valor_total, tempo_total
