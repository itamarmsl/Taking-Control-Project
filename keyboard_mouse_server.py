import socket
from pynput.keyboard import Listener as LeyboardListener, Key
# from pynput.mouse import Listener as MouseListener, Button

HOST = '192.168.1.247'
PORT = 8000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"Server listening on {HOST}:{PORT}")

client_socket, client_address = server_socket.accept()
print(f"Connection from {client_address} has been established.")

def on_key_press(key):
    try:
        message = f"KEY_PRESS:{key.char}\n"
        if key == Key.esc:
            client_socket.close()
            server_socket.close()
            exit(0)
    except AttributeError:
        message = f"KEY_PRESS:{key.name}\n"
    print(message)
    client_socket.sendall(message.encode('utf-8'))

keyboard_listener = LeyboardListener(on_press=on_key_press)
keyboard_listener.start()
keyboard_listener.join()
client_socket.close()
server_socket.close() 