import grpc, calculator_pb2, calculator_pb2_grpc

channel = grpc.insecure_channel("localhost:6000")
stub = calculator_pb2_grpc.CalculatorStub(channel)

resp = stub.Soma(calculator_pb2.Nums(a=10, b=20))
print("Resultado gRPC:", resp.result)
