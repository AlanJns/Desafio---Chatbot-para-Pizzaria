import socket

HOST = '127.0.0.1'
PORT = 65432

respostas_bot = {
    'oi': "Olá! Bem vindo a Pizzaria PySocket. Como posso ajudar? (Tente 'cardapio' ou 'horario')",
    'tudo bem?': 'Tudo ótimo! Pronto pra anotar seu pedido.',
    'cardapio': 'Nossas pizzas são: Calabresa (R$40), Mussarela (R$35) e Portuguesa (R$45).',
    'calabresa': 'A pizza de Calabresa custa R$ 40,00.',
    'mussarela': 'A pizza de Mussarela custa R$ 35,00.',
    'portugresa': 'A pizza de Portuguesa custa R$ 45,00.',
    'horario': 'Funcionamos todos os dias, das 18h ás 23h.',
    'sair': 'Obrigado pelo seu contato! Volte sempre.',
}

#Resposta padrão: Quando o bot não entende a pergunta.
resposta_padrão = "Desculpe, não entendi sua pergunta. Pode reformular? (Tente 'cardapio', 'horario' ou 'sair')"
#-----------------------------------------------------

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    print('Iniciando o servidor do chatbot...')
    s.bind((HOST, PORT))
    s.listen()
    print(f'Servidor executado em {HOST}:{PORT}')
    conn, addr = s.accept()

    with conn:
        print(f'Usuário conectado pelo endereço: {addr}')

        #Enviar uma mensagem de boas vindas ao cliente
        conn.sendall('Chatbot: Olá! Sou o assistente virtual da Pizzaria PySocket. Em que posso ajudar?' .encode('utf-8'))

        #Loop principal da conversa
        while True:
            #Recebe os dados do cliente (até 1024 bytes)
            data = conn.recv(1024)
            
            #Se não receber dados (data = b''), o cliente desconectou
            if not data:
                print('Cliente desconectou.')
                break

            # Converte os dados recebidos (bytes) para string
            # .strip() remove espaços em branco extras
            # .lower() converte para minúsculas para facilitar a busca no dicionário
            pergunta = data.decode('utf-8').strip().lower()

            print(f'Usuário perguntou: {pergunta}')

            # --- Lógica do Chatbot ---
            # Busca a resposta no dicionário.
            # Se a 'pergunta' não for encontrada, usa a 'resposta_padrao'
            resposta = respostas_bot.get(pergunta, resposta_padrão)

            # Envia a resposta (convertida de string para bytes)
            conn.sendall(resposta.encode('utf-8'))

            # Se a pergunta for 'sair', o servidor envia a resposta e fecha o loop
            if pergunta == 'sair':
                print('Encerrando conexão com o cliente')
                break
                
    print('Servidor do chatbot finalizado')
    