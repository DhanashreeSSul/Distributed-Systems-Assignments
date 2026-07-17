import socket
import threading

HOST = "127.0.0.1"
PORT = 5000


def handle_client(conn, addr):
    print(f"\nConnected with {addr}")

    while True:
        try:
            message = conn.recv(1024).decode()

            if not message:
                break

            print(f"Client {addr}: {message}")

            reply = input(f"Reply to {addr}: ")

            conn.send(reply.encode())

        except:
            break

    print(f"Client {addr} disconnected")

    conn.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))

server.listen()

print("Server Started...")
print("Waiting for clients...\n")

while True:

    conn, addr = server.accept()

    thread = threading.Thread(target=handle_client, args=(conn, addr))

    thread.start()