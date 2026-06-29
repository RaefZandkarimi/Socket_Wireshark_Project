import socket

HOST = '127.0.0.1'  # IP لوپ‌بک برای تست روی یک سیستم
PORT = 8080        # پورت سرور

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # فعال‌سازی قابلیت استفاده مجدد از پورت برای جلوگیری از خطای اشغال بودن (Address already in use)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server_socket.bind((HOST, PORT))
        server_socket.listen(1)
        print(f"[*] Server is listening on {HOST}:{PORT}...")
        
        client_socket, client_address = server_socket.accept()
        print(f"[+] Connected to client: {client_address[0]}:{client_address[1]}")
        
        # دریافت پیام از کلاینت
        data = client_socket.recv(1024).decode('utf-8')
        print(f"[Received] Client says: {data}")
        
        # ارسال پاسخ به کلاینت
        response = "Hello Client! Your message was received."
        client_socket.sendall(response.encode('utf-8'))
        
    except Exception as e:
        print(f"[-] Error: {e}")
    finally:
        if 'client_socket' in locals():
            client_socket.close()
        server_socket.close()
        print("[*] Server shutdown cleanly.")

if __name__ == "__main__":
    start_server()