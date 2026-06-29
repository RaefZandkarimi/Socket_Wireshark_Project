import socket
import threading

HOST = '127.0.0.1'
PORT = 8080

def handle_client(client_socket, client_address):
    print(f"[NEW CONNECTION] Client connected from {client_address[0]}:{client_address[1]}")
    
    try:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            print(f"[{client_address[0]}:{client_address[1]}] Sent: {data.decode('utf-8')}")
            client_socket.sendall(b"Message received by server")
    except ConnectionResetError:
        pass
    finally:
        client_socket.close()
        print(f"[DISCONNECTED] Connection closed for {client_address[0]}:{client_address[1]}")

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f"[LISTENING] Server is listening on {HOST}:{PORT}...")
    
    while True:
        client_socket, client_address = server_socket.accept()
        thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
        thread.start()

if __name__ == "__main__":
    start_server()