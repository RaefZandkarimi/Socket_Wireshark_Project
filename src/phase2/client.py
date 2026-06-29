import socket
import time

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # اتصال به سرور (لوپ‌بک)
        client_socket.connect(('127.0.0.1', 8080))
        print("[CONNECTED] Connected to the server.")
        
        # ارسال پیام به سرور
        message = "Hello from Client!"
        client_socket.sendall(message.encode('utf-8'))
        
        # دریافت پاسخ
        response = client_socket.recv(1024)
        print(f"[RECEIVED] {response.decode('utf-8')}")
        
        # یک وقفه کوچک برای تست همزمانی
        time.sleep(5)
        
    except ConnectionRefusedError:
        print("[ERROR] Could not connect to the server. Is it running?")
    finally:
        client_socket.close()
        print("[DISCONNECTED] Client closed connection.")

if __name__ == "__main__":
    start_client()