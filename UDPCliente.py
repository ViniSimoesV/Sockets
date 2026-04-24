# importa o módulo socket para criar um cliente UDP
from socket import *

# define o nome do servidor e a porta para se conectar
serverName = 'localhost'
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_DGRAM)

# solicita ao usuário uma frase em minúsculas para enviar ao servidor
message = input('Input lowercase sentence:')

# envia a mensagem para o servidor e aguarda a resposta
clientSocket.sendto(message.encode(), (serverName, serverPort))
modifiedMessage, serverAddress = clientSocket.recvfrom(2048)
print(modifiedMessage.decode())
clientSocket.close()