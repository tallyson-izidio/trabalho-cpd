from flask import Flask, request, jsonify

app = Flask(__name__)

@app.get("/soma")
def soma():
    a = int(request.args.get("a"))
    b = int(request.args.get("b"))
    return jsonify({"result": a + b})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
