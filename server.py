import game
import socket
import logging
import threading

clients = {}
dict_lock = threading.Lock()

game = game.Game()

def handle_client(client_socket, addr):
    global clients
    try:
        with dict_lock:
            clients[addr] = client_socket
        logging.info(f"Client {addr} connected.")

        while True:
            message = game.get_player_by_sock(client_socket).receive_message().decode('utf-8')
            print(f"Client {addr} received message: {message}")
    except Exception as e:
        logging.error(f"Error with {addr}: {e}")
    finally:
        game.get_player_by_sock(addr).close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('127.0.0.1', 5000))
    server.listen(5)

    while True:
        client_socket, addr = server.accept()
        logging.info(f"Accepted connection from {addr}")
        game.add_player(client_socket)
        threading.Thread(target=handle_client, args=(client_socket, addr)).start()

if __name__ == '__main__':
    threading.Thread(target=main).start()
    threading.Thread(target=game.run()).start()