import os
from flask import Flask, render_template_string, request, redirect
import redis
# Python et Flask pour la page web et gérer l'API
app = Flask(__name__)

# Connexion à Redis avec le nom d'hôte défini dans Docker Compose
redis_host = os.environ.get('REDIS_HOST', 'redis')
r = redis.Redis(host=redis_host, port=6379, decode_responses=True)

# Si pas de compteur existant, création d'un compteur
if not r.exists('counter'):
    r.set('counter', 0)

# Le front
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Docker Counter</title>
    <style>
        body { font-family: sans-serif; text-align: center; margin-top: 50px; }
        .count { font-size: 5em; font-weight: bold; color: #333; }
        button { font-size: 1.5em; padding: 10px 20px; margin: 10px; cursor: pointer; }
    </style>
</head>
<body>
    <h1>Compteur Docker Persistant</h1>
    <div class="count">{{ count }}</div>
    <form action="/increment" method="post" style="display:inline;">
        <button type="submit" style="background-color: #4CAF50; color: white;">+</button>
    </form>
    <form action="/decrement" method="post" style="display:inline;">
        <button type="submit" style="background-color: #f44336; color: white;">-</button>
    </form>
</body>
</html>
"""

@app.route('/')
def home():
    count = r.get('counter')
    return render_template_string(HTML_TEMPLATE, count=count)

@app.route('/increment', methods=['POST'])
def increment():
    r.incr('counter')
    return redirect('/')

@app.route('/decrement', methods=['POST'])
def decrement():
    r.decr('counter')
    return redirect('/')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)