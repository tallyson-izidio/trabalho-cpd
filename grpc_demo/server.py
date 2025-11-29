import grpc
from concurrent import futures
import calculator_pb2, calculator_pb2_grpc

class CalcServ(calculator_pb2_grpc.CalculatorServicer):
    def Soma(self, request, context):
        return calculator_pb2.Result(result=request.a + request.b)

server = grpc.server(futures.ThreadPoolExecutor())
calculator_pb2_grpc.add_CalculatorServicer_to_server(CalcServ(), server)
server.add_insecure_port("[::]:6000")
print("Servidor gRPC rodando...")
server.start()
server.wait_for_termination()
