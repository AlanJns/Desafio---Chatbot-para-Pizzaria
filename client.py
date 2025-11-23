import socket

HOST = '127.0.0.1'
PORT = 65432

# Cria o socket do cliente
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    print('Tentando conectar ao chatbot...')

    # Tenta se conectar ao servidor
    try:
        s.connect((HOST, PORT))
    except ConnectionRefusedError:
        print('Erro: Não foi possivel conectar ao servidor do chatbot.')
        print("Verifique se o 'server.py' está em execução")
        exit()

    print("Conectado! Digite 'sair' para terminar.")

    # Recebe a primeira mensagem (boas-vindas) do servidor
    data = s.recv(1024)
    print(f'{data.decode('utf-8')}')

    # Loop principal da conversa
    while True:
        mensagem = input('você: ')

        # Envia a mensagem do usuário (convertida para bytes)
        s.sendall(mensagem.encode('utf-8'))

        # Recebe a resposta do servidor
        data = s.recv(1024)

        # Decodifica e imprime a resposta do bot
        resposta_bot = data.decode('utf-8')
        print(f'chatbot: {resposta_bot}')

        # Se o usuário digitou 'sair', o cliente encerra o loop
        if mensagem.lower().strip() == 'sair':
            break

print('Conexão encerrada.')
