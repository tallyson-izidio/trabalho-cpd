import time, requests, grpc, calculator_pb2, calculator_pb2_grpc

# REST
t0 = time.time()
for _ in range(100):
    requests.get("http://localhost:8000/soma?a=1&b=2")
t_rest = time.time() - t0

# gRPC
channel = grpc.insecure_channel("localhost:6000")
stub = calculator_pb2_grpc.CalculatorStub(channel)
t0 = time.time()
for _ in range(100):
    stub.Soma(calculator_pb2.Nums(a=1, b=2))
t_grpc = time.time() - t0

print("REST 100 reqs:", t_rest)
print("gRPC 100 reqs:", t_grpc)
