from flask import Flask
from prometheus_client import generate_latest, Counter

app = Flask(__name__)
REQUESTS = Counter('http_requests_total', 'Total HTTP requests')

@app.route('/')
def home():
    REQUESTS.inc()
    return "Hello World"

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': 'text/plain; version=0.0.4'}

app.run(host='0.0.0.0', port=8081)

