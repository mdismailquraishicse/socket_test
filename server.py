import socket
import threading

def receive_message(client_socket, addr):
    while True:
        try:
            msg = client_socket.recv(1024).decode()
            if not msg:
                print(f"[disconnected] {addr}")
                break
            else:
                print(msg)
        except:
            print("Exception occured!")
            break

def send_message(client_socket, addr):
    while True:
        try:
            msg = input("Server: ")
            client_socket.sendall(msg.encode())
        except:
            break

def handle_client(client_socket, addr):
    recv_thread = threading.Thread(target=receive_message, args=(client_socket, addr))
    send_thread = threading.Thread(target=send_message, args=(client_socket, addr))
    recv_thread.start()
    send_thread.start()

    recv_thread.join()
    send_thread.join()

    client_socket.close()

if __name__ == "__main__":
    HOST = "0.0.0.0"
    PORT = 12345

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print("Server is listening...")

    while True:
        client_socket, addr = server.accept()
        threading.Thread(target=handle_client, args=(client_socket, addr)).start()