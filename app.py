from flask import Flask, render_template, request, redirect
import requests

app = Flask(__name__, template_folder='.')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/visitas')
def visitas():
    return render_template('Visitas.html')

@app.route('/api/token/', methods=['POST'])
def token_proxy():
    url = 'http://127.0.0.1:8000/api/token/'
    response = requests.post(url, json=request.json)
    return response.json(), response.status_code

@app.route('/api/visita/')
def visita_proxy():
    token = request.headers.get('Authorization')
    headers = {'Authorization': token} if token else {}
    url = 'http://127.0.0.1:8000/api/Visita/' 
    response = requests.get(url, headers=headers)
    return response.json(), response.status_code


if __name__ == "__main__":
    app.run(port=5000)

