# importa o módulo socket para criar um cliente TCP
from socket import *

# define o nome do servidor e a porta para se conectar
serverName = 'localhost'
serverPort = 12000

# cria um socket TCP e se conecta ao servidor
clientSocket = socket(AF_INET, SOCK_STREAM)

# conecta o socket ao servidor usando o nome do servidor e a porta
clientSocket.connect((serverName,serverPort))

# solicita ao usuário uma frase em minúsculas para enviar ao servidor
sentence = input('Input lowercase sentence:')

# envia a mensagem para o servidor e aguarda a resposta
clientSocket.send(sentence.encode())

# recebe a resposta do servidor e imprime na tela
modifiedSentence = clientSocket.recv(1024)
print ('From Server:', modifiedSentence.decode())

clientSocket.close()