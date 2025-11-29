import socket, json

def handle_request(data):
    req = json.loads(data)
    if req["op"] == "soma":
        return json.dumps({"result": req["a"] + req["b"]})
    return json.dumps({"error": "operação inválida"})

HOST, PORT = "127.0.0.1", 5000
sock = socket.socket()
sock.bind((HOST, PORT))
sock.listen(1)

print("Servidor RPC iniciado...")

while True:
    conn, addr = sock.accept()
    data = conn.recv(1024).decode()
    response = handle_request(data)
    conn.send(response.encode())
    conn.close()
