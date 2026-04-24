# importa o módulo socket para criar um server TCP
from socket import *

# define a porta para o servidor escutar
serverPort = 12000
serverSocket = socket(AF_INET,SOCK_STREAM)

# vincula o socket a um endereço e porta específicos
serverSocket.bind(('',serverPort))

# coloca o socket em modo de escuta para aguardar conexões de clientes
serverSocket.listen(1)

# imprime uma mensagem indicando que o servidor está pronto para receber conexões
print('The server is ready to receive')

# entra em um loop infinito para aceitar conexões de clientes e processar suas mensagens
while True:
    # aceita uma conexão de um cliente e recebe a mensagem enviada por ele
    connectionSocket, addr = serverSocket.accept()
    sentence = connectionSocket.recv(1024).decode()
    capitalizedSentence = sentence.upper()
    
    # envia a resposta de volta para o cliente e fecha a conexão
    connectionSocket.send(capitalizedSentence.
    encode())
    
    # fecha a conexão com o cliente
    connectionSocket.close()