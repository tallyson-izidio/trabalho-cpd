import pika, time

N = 5000  # quantidade de mensagens
conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
ch = conn.channel()
ch.queue_declare("bench")

start = time.time()
for _ in range(N):
    ch.basic_publish(exchange="", routing_key="bench", body=b"msg")
end = time.time()

print(f"Tamanho do lote: {N}")
print("Tempo total:", end - start)
print("Throughput msgs/seg:", N / (end - start))

conn.close()
