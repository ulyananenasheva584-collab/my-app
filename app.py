from flask import Flask, jsonify
from prometheus_client import Counter, generate_latest, REGISTRY

app = Flask(__name__)

requests_total = Counter('app_requests_total', 'Total requests to /')
likes_total = Counter('app_likes_total', 'Total likes')

@app.route('/')
def index():
    requests_total.inc()
    return "Hello from my-app!"

@app.route('/like', methods=['POST'])
def like():
    likes_total.inc()
    return jsonify({'likes': likes_total._value.get()})

@app.route('/metrics')
def metrics():
    return generate_latest(REGISTRY)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
