import socket

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 8080

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print(f"[+] Successfully connected to server at {SERVER_HOST}:{SERVER_PORT}")
        
        # ارسال پیام متنی ساده طبق داک پروژه
        message = "Hello Server!"
        client_socket.sendall(message.encode('utf-8'))
        print(f"[Sent] {message}")
        
        # دریافت پاسخ از سرور
        response = client_socket.recv(1024).decode('utf-8')
        print(f"[Received] Server response: {response}")
        
    except Exception as e:
        print(f"[-] Connection failed: {e}")
    finally:
        client_socket.close()
        print("[*] Client connection closed.")

if __name__ == "__main__":
    start_client()