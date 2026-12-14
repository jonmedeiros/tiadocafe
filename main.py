from fila import FilaPedidos


def exibir_cabecalho():
    """Exibe o cabeçalho principal da hamburgueria no terminal."""
    print("\n" + "=" * 56)
    print("        HAMBURGUERIA TIA DO CAFÉ - GESTÃO DE PEDIDOS")
    print("=" * 56)


def exibir_menu():
    """Exibe as opções disponíveis para o atendente."""
    exibir_cabecalho()
    print("1 - Inserir novo pedido")
    print("2 - Atender próximo pedido (FIFO)")
    print("3 - Buscar pedido (por número ou nome do cliente)")
    print("4 - Listar todos os pedidos na fila")
    print("5 - Ver resumo da fila")
    print("6 - Carregar pedidos de teste (demonstração)")
    print("0 - Sair do sistema")
    print("-" * 56)


def ler_texto_obrigatorio(mensagem):
    """
    Lê um texto do teclado e impede que o usuário deixe o campo vazio.
    Repete a pergunta até receber um texto válido.
    """
    while True:
        texto = input(mensagem).strip()
        if texto == "":
            print("Erro: este campo não pode ficar vazio. Tente novamente.")
        else:
            return texto


def ler_valor_positivo(mensagem):
    """
    Lê um número decimal (float) positivo para o valor do pedido.
    Usa try/except ValueError para impedir erro se o usuário digitar letras.
    """
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(entrada)
            if valor <= 0:
                print("Erro: o valor do pedido deve ser maior que zero.")
            else:
                return valor
        except ValueError:
            print("Erro: digite um número válido para o preço (ex.: 29.90).")


def ler_tempo_positivo(mensagem):
    """
    Lê um número inteiro (int) positivo para o tempo estimado de preparo.
    Usa try/except ValueError para impedir erro se o usuário digitar letras.
    """
    while True:
        entrada = input(mensagem).strip()
        try:
            tempo = int(entrada)
            if tempo <= 0:
                print("Erro: o tempo de preparo deve ser um número inteiro positivo.")
            else:
                return tempo
        except ValueError:
            print("Erro: digite apenas números inteiros para os minutos (ex.: 15).")


def cadastrar_pedido(fila):
    """Solicita os dados do pedido com validação e insere no final da fila."""
    print("\n--- NOVO PEDIDO ---")
    cliente = ler_texto_obrigatorio("Nome do cliente: ")
    item = ler_texto_obrigatorio("Lanche ou combo: ")
    valor = ler_valor_positivo("Valor do pedido (R$): ")
    tempo_preparo = ler_tempo_positivo("Tempo estimado de preparo (min): ")

    pedido = fila.inserir_pedido(cliente, item, valor, tempo_preparo)
    print("\nPedido registrado com sucesso no final da fila!")
    print(pedido)


def atender_proximo(fila):
    """Remove e exibe o primeiro pedido da fila (ou avisa se estiver vazia)."""
    print("\n--- ATENDER PRÓXIMO PEDIDO ---")
    pedido_atendido = fila.atender_pedido()

    if pedido_atendido is None:
        print("A fila está vazia! Não há nenhum pedido para atender agora.")
    else:
        print("Pedido finalizado e entregue ao cliente:")
        print(pedido_atendido)


def consultar_pedido(fila):
    """Busca um pedido na fila pelo número ou pelo nome do cliente."""
    print("\n--- BUSCAR PEDIDO ---")

    if fila.esta_vazia():
        print("A fila está vazia! Não há pedidos cadastrados para buscar.")
        return

    termo = ler_texto_obrigatorio("Digite o número do pedido ou o nome do cliente: ")
    pedido_encontrado = fila.buscar_pedido(termo)

    if pedido_encontrado is None:
        print(f"Nenhum pedido encontrado para '{termo}'.")
    else:
        print("Pedido encontrado na fila:")
        print(pedido_encontrado)


def exibir_resumo(fila):
    """Calcula e exibe os totais da fila (quantidade, valor e tempo de espera)."""
    print("\n--- RESUMO DA FILA - TIA DO CAFÉ ---")

    if fila.esta_vazia():
        print("A fila está vazia no momento (0 pedidos pendentes).")
        return

    quantidade, valor_total, tempo_total = fila.resumo_fila()
    valor_formatado = f"R$ {valor_total:.2f}".replace(".", ",")

    print(f"Pedidos pendentes na fila : {quantidade}")
    print(f"Valor total em pedidos    : {valor_formatado}")
    print(f"Tempo total de espera     : {tempo_total} minutos")


def carregar_pedidos_teste(fila):
    """
    Insere alguns pedidos fictícios diretamente na fila encadeada
    para agilizar a demonstração ao vivo no seminário.
    """
    fila.inserir_pedido("Ana Paula", "Combo Café & Smash Burger", 34.90, 12)
    fila.inserir_pedido("Bruno Silva", "X-Tia Bacon Duplo", 38.50, 15)
    fila.inserir_pedido("Carla Mendes", "Hambúrguer Artesanal + Café Gelado", 42.00, 18)
    fila.inserir_pedido("Diego Rocha", "Cheeseburger Clássico + Batata", 29.00, 10)

    print("\n4 pedidos de teste foram adicionados ao final da fila com sucesso!")


def main():
    """Função principal que mantém o menu rodando até o usuário escolher sair."""
    fila = FilaPedidos()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_pedido(fila)
        elif opcao == "2":
            atender_proximo(fila)
        elif opcao == "3":
            consultar_pedido(fila)
        elif opcao == "4":
            fila.listar_pedidos()
        elif opcao == "5":
            exibir_resumo(fila)
        elif opcao == "6":
            carregar_pedidos_teste(fila)
        elif opcao == "0":
            print("\nEncerrando o sistema da Hamburgueria Tia do Café. Até logo!")
            break
        else:
            print("\nOpção inválida! Digite um número entre 0 e 6.")


if __name__ == "__main__":
    main()
