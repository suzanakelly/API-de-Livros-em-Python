from Flask import Flask, request, jsonify

app = Flask(__name__)

livros = [
    {'id':1, 'titulo': 'Python1'},
    {'id':2, 'titulo': 'Python2'},
]

@app.route('/livros', methods=['GET'])
def get_livro():
    livro = [livro for livro in livros if livro['id'] == id] 
    if len(livro) == 0:
        return jsonify({'mensagem': 'Livro não encontrado'}), 404
    return jsonify({'livro:': livro[0]})

@app.route('/livros', methods=['POST'])
def add_livro():
    novo_livro = request.json
    livros.append(novo_livro)
    return jsonify({'mensagem': 'Livro adicionado com sucesso'}), 201

@app.route('/livros/<int:id>', methods=['PUT'])
def update_livro(livro_id):
    livro = [livro for livro in livros if livros['id'] == livro_id]
    if len(livro) == 0:
        return jsonify({'mensagem': 'Livro não encontrado'}), 404
    livro[0]['titulo'] = request.json.get('titulo', livro[0]['titulo'])
    livro[0]['autor'] = request.json.get('autor', livro[0]['autor'])
    return jsonify({'mensaggem': 'Livro atualizado com sucesso'})

@app.route('/livros/<int:livro_id>', methods=['DELETE'])
def delete_livro(livro_id):
    livro = [livro for livro in livros if livro['id'] == livro_id]
    if len(livro) == 0:
        return jsonify({'mensagem': 'Livro não encontrado'}), 404
    livros.remove(livros[0])
    return jsonify({'mensagem': 'Livro deletado com sucesso'})


if __name__ == '__main__':
    app.run(debug=True)
    







