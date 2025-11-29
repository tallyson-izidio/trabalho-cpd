# 📡 Comunicação Distribuída em Python

**RPC • REST • gRPC • RabbitMQ**

Este repositório apresenta implementações simples e funcionais de quatro modelos de comunicação distribuída:

- **RPC manual** com sockets  
- **API REST** usando Flask  
- **gRPC** com Protocol Buffers  
- **Mensageria assíncrona** com RabbitMQ  

O objetivo é demonstrar, de maneira didática, diferentes abordagens de comunicação entre processos, incluindo comunicação síncrona, assíncrona, textual e binária.

---

## 🛠️ Ambiente de Desenvolvimento

### Requisitos

- Linux (Ubuntu/Debian recomendado)
- Python 3.10 ou superior
- RabbitMQ instalado e em execução
- Ambiente virtual Python (venv)

### Criar ambiente virtual
```bash
python3 -m venv venv
source venv/bin/activate
```

### Instalar dependências
```bash
pip install flask grpcio grpcio-tools pika requests
```

---

## 📂 Estrutura do Projeto
```
comunicacao-distribuida/
│
├── rpc/
│   ├── rpc_server.py
│   └── rpc_client.py
│
├── rest/
│   └── rest_server.py
│
├── grpc_demo/
│   ├── calculator.proto
│   ├── server.py
│   └── client.py
│
└── rabbitmq/
    ├── producer.py
    └── consumer.py
```

---

## 🔌 Executando RPC (Sockets)

**Terminal 1 – Servidor RPC**
```bash
cd rpc
python3 rpc_server.py
```

**Terminal 2 – Cliente RPC**
```bash
python3 rpc_client.py
```

---

## 🌐 Executando API REST (Flask)

**Iniciar servidor REST**
```bash
cd rest
python3 rest_server.py
```

**Testar endpoint**
```bash
curl "http://localhost:8000/soma?a=2&b=3"
```

---

## ⚡ Executando gRPC

**Gerar arquivos do .proto**
```bash
cd grpc_demo
python3 -m grpc_tools.protoc \
    --python_out=. --grpc_python_out=. \
    --proto_path=. calculator.proto
```

**Terminal 1 – Servidor gRPC**
```bash
python3 server.py
```

**Terminal 2 – Cliente gRPC**
```bash
python3 client.py
```

---

## 📩 Executando Mensageria com RabbitMQ

**Iniciar servidor RabbitMQ**
```bash
sudo systemctl start rabbitmq-server
```

**Terminal 1 – Consumidor**
```bash
cd rabbitmq
python3 consumer.py
```

**Terminal 2 – Produtor**
```bash
python3 producer.py
```

---

## 📊 Executando Benchmarks

### Benchmark de latência REST vs gRPC

1. Inicie o servidor REST
2. Inicie o servidor gRPC
3. Execute:
```bash
python3 benchmark_rest_grpc.py
```

### Benchmark de throughput RabbitMQ

1. Inicie o RabbitMQ
2. Inicie o consumidor rápido
3. Execute:
```bash
python3 rabbitmq_benchmark.py
```

---

## 📙 Licença

Uso livre para fins educacionais e acadêmicos.
