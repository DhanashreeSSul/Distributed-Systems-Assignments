import socket
import threading

HOST = "127.0.0.1"
PORT = 5001

clients = []

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()

print("Server 2 Started on Port 5001")


def handle_client(conn, addr):

    print(f"{addr} Connected to Server 2")

    while True:

        try:

            message = conn.recv(1024).decode()

            if not message:
                break

            print(f"\n[{addr}] : {message}")

            reply = input(f"Reply to {addr}: ")

            conn.send(reply.encode())

        except:
            break

    print(f"{addr} Disconnected")

    clients.remove(conn)

    conn.close()


while True:

    conn, addr = server.accept()

    clients.append(conn)

    thread = threading.Thread(target=handle_client, args=(conn, addr))

    thread.start()