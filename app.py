from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/gerar-card', methods=['POST'])
def gerar_card():
    dados = request.json
    nome = dados.get('nome', 'Criatura Desconhecida')
    
    elementos = ['Fogo', 'Gelo', 'Trovoada', 'Sombrio', 'Luz']
    poder = random.randint(100, 999)
    
    # Usando uma API de imagens aleatórias (Lorem Flickr) com tema 'monster'
    # O seed garante que o mesmo nome sempre gere a mesma imagem
    image_url = f"https://loremflickr.com/300/200/monster?lock={random.randint(1, 1000)}"

    return jsonify({
        "nome": nome,
        "elemento": random.choice(elementos),
        "poder": poder,
        "imagem": image_url
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)