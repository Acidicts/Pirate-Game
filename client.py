import socket
import threading

def listen_for_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(4096)
            if message:
                print(f"Received: {message.decode('utf-8')}")
        except Exception as e:
            print(f"Error receiving message: {e}")
            break

def send_messages(client_socket, client_key):
    while True:
        message = input("Enter your message: ")
        if message == "/exit":
            break
        try:
            client_socket.send(message.encode('utf-8'))
        except OSError as e:
            print(f"Socket error: {e}")
            break

def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_key = None  # Initialize client_key, will be set by server if needed
    try:
        client_socket.connect(("127.0.0.1", 5000))
        threading.Thread(target=listen_for_messages, args=(client_socket,)).start()
        send_messages(client_socket, client_key)
    except Exception as e:
        print(f"Connection error: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    main()