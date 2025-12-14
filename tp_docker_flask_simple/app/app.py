from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return "👋 Bonjour depuis Flask dans un conteneur Docker !"

@app.route('/hello/<name>')
def hello(name):
    return jsonify({"message": f"Salut {name}, ton application fonctionne bien !"})

@app.route('/add', methods=['POST'])
def add_numbers():
    data = request.get_json()
    a = data.get("a", 0)
    b = data.get("b", 0)
    result = a + b
    return jsonify({"a": a, "b": b, "resultat": result})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)