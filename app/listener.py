import socket
import threading
from app.logger import log_event

HOST = "127.0.0.1"
PORT = 2222

def handle_client(conn, addr):
    with conn:
        
        conn.sendall(b"SSH-2.0-OpenSSH_8.9\r\n")
        conn.sendall(b"login: ")
        login = conn.recv(1024).decode('utf-8').strip() # recebe o login do cliente
        print(f"Client {addr} logged in with username: {login}")
        
        if not login:
            print(f"Client {addr} did not provide a username.")
            
        print(f"Client {addr} logged in with username: {login}")
        
        conn.sendall(b"password:")
        password = conn.recv(1024) # recebe a senha do cliente
        
        conn.sendall(b"Login incorrect \r\n")
        
        if password:
            print("A password attempt was made.")
            
        log_event(
            "authentication_attempt",
            {
                "source_ip": addr[0],
                "source_port": addr[1],
                "username": login
            }
        )


def start_listener():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: #criação do socket TCP
        s.bind((HOST, PORT)) # associa o socket a um endereço e a uma porta
        s.listen() # escuta por conexões de entrada

        print(f"Listening on {HOST}:{PORT}")

        while True:
            conn, addr = s.accept() # aceita uma conexão de entrada
            print(f"Connection established with {addr}")
        
            client_thread = threading.Thread( # cria uma nova thread para lidar com o cliente
                target=handle_client, 
                args=(conn, addr),
                name=f"client-{addr[0]}-{addr[1]}"
                ) 
            
            client_thread.start() # inicia thread para lidar com o cliente

