import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/')
def home():
    return jsonify({
        'servico': 'OpsTrack API',
        'status': 'online',
        'mensagem': 'Servico operacional e no ar',
    })


@app.route('/status')
def status():
    return jsonify({'status': 'ok'})


@app.route('/tickets')
def tickets():
    chamados = [
        {'id': 1, 'titulo': 'Impressora do 3o andar sem toner'},
        {'id': 2, 'titulo': 'VPN caindo para usuarios remotos'},
    ]
    return jsonify({'tickets': chamados})


@app.route('/usuarios')
def usuarios():
    lista = [
        {'id': 1, 'nome': 'Ana Silva'},
        {'id': 2, 'nome': 'Carlos Souza'},
    ]
    return jsonify({'usuarios': lista})


@app.route('/version')
def version():
    return jsonify({'versao': '0.1.0'})


if __name__ == '__main__':
    app.run(debug=True)
