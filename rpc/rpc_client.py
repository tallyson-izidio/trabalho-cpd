import socket, json

req = {"op": "soma", "a": 2, "b": 3}
sock = socket.socket()
sock.connect(("127.0.0.1", 5000))
sock.send(json.dumps(req).encode())

resp = sock.recv(1024)
print("Resposta:", resp.decode())
sock.close()
