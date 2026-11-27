import socket

HOST = "127.0.0.1"
PORT = 2222

def start_listener():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()

        print(f"Listening on {HOST}:{PORT}")

        conn, addr = s.accept()
        print(f"Connection established with {addr}")

        with conn:
            while True:
                data = conn.recv(1024)

                if not data:
                    print("Client disconnected.")
                    break

                print(f"Received: {data!r}")
                conn.sendall(data)
                print("Data echoed back.")

start_listener()