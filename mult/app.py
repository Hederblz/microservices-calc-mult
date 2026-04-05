from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/mult', methods=['GET', 'POST'])
def multiply():
    # Pega os valores via query params (ex: /mult?op1=2&op2=3) ou JSON
    op1 = request.args.get('op1') or request.json.get('op1')
    op2 = request.args.get('op2') or request.json.get('op2')
    
    try:
        resultado = float(op1) * float(op2)
        # Pegar o hostname do container nos ajuda a provar qual container respondeu
        container_id = os.environ.get('HOSTNAME', 'Desconhecido')
        
        return jsonify({
            'resultado': resultado,
            'container_que_respondeu': container_id
        }), 200
    except (TypeError, ValueError):
        return jsonify({'erro': 'Por favor, envie op1 e op2 como números.'}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)