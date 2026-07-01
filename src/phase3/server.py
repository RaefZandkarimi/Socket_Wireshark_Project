import socket
import threading

HOST = '127.0.0.1'
PORT = 8080

# لیست کلاینت‌ها و قفل برای امنیت تریدها
clients = []
clients_lock = threading.Lock()

def broadcast(message, sender_socket):
    with clients_lock:
        for client in clients:
            # پیام به همه کلاینت‌ها ارسال می‌شود، به جز فرستنده
            if client != sender_socket:
                try:
                    client.send(message)
                except:
                    # اگر ارسال به کلاینتی شکست خورد، آن را حذف می‌کنیم
                    clients.remove(client)

def handle_client(client_socket, client_address):
    print(f"[NEW CONNECTION] {client_address} connected.")
    
    with clients_lock:
        clients.append(client_socket)
    
    try:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            print(f"[{client_address}] {data.decode('utf-8')}")
            # بازنشر پیام برای دیگران
            broadcast(data, client_socket)
    except:
        pass
    finally:
        with clients_lock:
            clients.remove(client_socket)
        client_socket.close()
        print(f"[DISCONNECTED] {client_address} disconnected.")

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f"[LISTENING] Server on {HOST}:{PORT}")
    
    while True:
        client_socket, client_address = server_socket.accept()
        thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
        thread.start()

if __name__ == "__main__":
    start_server()