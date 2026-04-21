import socket
import threading
import sys

running = True


def receive_messages(client_socket):
    """Поток для приёма сообщений от сервера."""
    global running
    while running:
        try:
            data = client_socket.recv(1024)
            if not data:
                print('\nСоединение с сервером разорвано.')
                running = False
                break
            print('\n' + data.decode('utf-8'))
        except Exception:
            if running:
                print('\nОшибка соединения с сервером.')
                running = False
            break


def send_messages(client_socket):
    """Поток для отправки сообщений на сервер (основной поток)."""
    global running
    while running:
        try:
            message = input()
            if not running:
                break
            client_socket.send(message.encode('utf-8'))
        except (EOFError, KeyboardInterrupt):
            running = False
            break
        except Exception:
            running = False
            break


client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client_socket.connect(('127.0.0.1', 5001))
except ConnectionRefusedError:
    print('Не удалось подключиться к серверу.')
    sys.exit(1)

print('Подключено к серверу 127.0.0.1:5001')

receive_thread = threading.Thread(target=receive_messages, args=(client_socket,), daemon=True)
receive_thread.start()

send_messages(client_socket)

client_socket.close()
print('Отключено от сервера.')
