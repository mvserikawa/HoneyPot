import socket
import threading

HOST = "127.0.0.1"
PORT = 2222

def handle_client(conn, addr):
    with conn:
        while True:
            data = conn.recv(1024) # Recebe os dados enviados pelo cliente

            if not data:
                print("Client disconnected.")
                break

            print(f"Received: {data!r}")
            conn.sendall(data) # Envia os dados de volta para o cliente
            print("Data echoed back.")


def start_listener():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: #criação do socket TCP
        s.bind((HOST, PORT)) # associa o socket a um endereço e a uma porta
        s.listen() # escuta por conexões de entrada

        print(f"Listening on {HOST}:{PORT}")

        while True:
            conn, addr = s.accept() # aceita uma conexão de entrada
            print(f"Connection established with {addr}")
        
            client_thread = threading.Thread(target=handle_client, args=(conn, addr)) # cria uma nova thread para lidar com o cliente
            client_thread.start() # inicia thread para lidar com o cliente

start_listener()