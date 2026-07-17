import grpc

import chat_pb2
import chat_pb2_grpc


def run():

    channel = grpc.insecure_channel("localhost:50051")

    stub = chat_pb2_grpc.ChatServiceStub(channel)

    while True:

        message = input("\nEnter message (type 'exit' to quit): ")

        if message.lower() == "exit":
            break

        request = chat_pb2.ChatRequest(message=message)

        response = stub.SendMessage(request)

        print("Server replied:", response.reply)


if __name__ == "__main__":
    run()