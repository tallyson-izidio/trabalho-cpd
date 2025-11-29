import pika

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
ch = conn.channel()
ch.queue_declare("bench")

ch.basic_consume(queue="bench", on_message_callback=lambda c,m,p,b: None, auto_ack=True)

print("Consumindo rapidamente...")
ch.start_consuming()
