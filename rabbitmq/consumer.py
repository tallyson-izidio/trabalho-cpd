import pika

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
ch = conn.channel()
ch.queue_declare("fila_test")

def callback(ch, method, props, body):
    print("Mensagem recebida:", body.decode())

ch.basic_consume(queue="fila_test", on_message_callback=callback, auto_ack=True)
print("Aguardando mensagens...")
ch.start_consuming()
