import socket
import threading
from pynput.keyboard import Controller as KeyboardController, Key
# from pynput.mouse import Controller as MouseController, Button

HOST = '192.168.1.247'
PORT = 8000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))
print(f"Connected to server at {HOST}:{PORT}")

def listen_to_server():
    while True:
        data = client_socket.recv(1024)
        if not data:
            break
        message = data.decode('utf-8').strip()
        print(f"Received: {message}")
        if message.startswith("KEY_PRESS:"):
            key_str = message.split("KEY_PRESS:")[1]
            try:
                if len(key_str) == 1:
                    print(key_str)
                else:
                    special_key = getattr(Key, key_str, None)
                    if special_key:
                        print(special_key)
            except Exception as e:
                print(f"Error processing key {key_str}: {e}")

keyboard_controller = KeyboardController()
keyboard_t = threading.Thread(target=listen_to_server)
keyboard_t.start()
keyboard_t.join()
client_socket.close()
