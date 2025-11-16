import socket
import threading

def recv_message(client):
    try:
        while True:
            msg = client.recv(1024).decode()
            print(msg)
    finally:
        client.close()

def send_message(client):
    try:
        while True:
            msg = input("Client: ")
            client.sendall(msg.encode())
    finally:
        client.close()

def handle_client(client):
    try:
        recv_thread = threading.Thread(target=recv_message, args=(client,))
        send_thread = threading.Thread(target=send_message, args=(client,))
        recv_thread.start()
        send_thread.start()

        recv_thread.join()
        send_thread.join()
    finally:
        client.close()

if __name__ == "__main__":
    HOST = "127.0.0.1"
    PORT = 12345
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    print("connected to server...")
    handle_client(client=client)