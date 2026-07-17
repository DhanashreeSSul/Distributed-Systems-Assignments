from concurrent import futures
import grpc

import chat_pb2
import chat_pb2_grpc


class ChatService(chat_pb2_grpc.ChatServiceServicer):

    def SendMessage(self, request, context):

        print("\nClient says:", request.message)

        reply = input("Enter reply for client: ")

        return chat_pb2.ChatResponse(reply=reply)


def serve():

    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    chat_pb2_grpc.add_ChatServiceServicer_to_server(
        ChatService(),
        server
    )

    server.add_insecure_port("[::]:50051")

    server.start()

    print("gRPC Server Started...")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()