import socket
import threading

def receive_messages(client_socket):
    """ترید دریافت پیام از سرور"""
    while True:
        try:
            message = client_socket.recv(1024)
            if not message:
                break
            print(f"\n[RECEIVED] {message.decode('utf-8')}")
        except:
            break

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect(('127.0.0.1', 8080))
        print("[CONNECTED] Connected to the broadcast server.")
        
        # استارت کردن ترید برای گوش دادن به پیام‌های بقیه
        receive_thread = threading.Thread(target=receive_messages, args=(client_socket,))
        receive_thread.daemon = True # با بستن برنامه، این ترید هم بسته می‌شود
        receive_thread.start()
        
        # حلقه اصلی برای ارسال پیام توسط کاربر
        while True:
            msg = input("> ")
            if msg.lower() == 'exit':
                break
            client_socket.sendall(msg.encode('utf-8'))
            
    except Exception as e:
        print(f"[ERROR] {e}")
    finally:
        client_socket.close()
        print("[DISCONNECTED] Connection closed.")

if __name__ == "__main__":
    start_client()