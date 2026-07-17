import socket
import threading

HOST = "127.0.0.1"

print("Choose Server")
print("1. Server 1")
print("2. Server 2")

choice = input("Enter Choice : ")

if choice == "1":
    PORT = 5000
elif choice == "2":
    PORT = 5001
else:
    print("Invalid Choice")
    exit()

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Connected Successfully")


def receive():

    while True:

        try:

            message = client.recv(1024).decode()

            print("\nServer :", message)

        except:
            break


def send():

    while True:

        message = input()

        if message.lower() == "exit":
            client.close()
            break

        client.send(message.encode())


threading.Thread(target=receive).start()
threading.Thread(target=send).start()