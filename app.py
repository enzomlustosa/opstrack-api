from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/')
def home():
    return jsonify({'servico': 'OpsTrack API', 'status': 'online'})


@app.route('/status')
def status():
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    app.run(debug=True)
