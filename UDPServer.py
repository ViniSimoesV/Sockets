# importa o módulo socket para criar um server UDP
from socket import *

# define a porta para o servidor escutar
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))

# informa que o servidor está pronto para receber mensagens
print('The server is ready to receive')

# o servidor entra em um loop infinito para receber mensagens
# dos clientes
while True:
    # recebe a mensagem do cliente, 
    # converte para maiúsculas e envia de volta
    message, clientAddress = serverSocket.recvfrom(2048)
    modifiedMessage = message.decode().upper()
    serverSocket.sendto(modifiedMessage.encode(), clientAddress)