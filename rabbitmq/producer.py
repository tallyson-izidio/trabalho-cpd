import pika

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
ch = conn.channel()
ch.queue_declare("fila_test")

msg = "Olá, consumidor!"
ch.basic_publish(exchange="", routing_key="fila_test", body=msg)
print("Mensagem enviada:", msg)

conn.close()
