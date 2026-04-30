from flask import Flask, jsonify, request

app = Flask(__name__)

# Base de dados fictícia (em memória)
alunos = [
    {"id": 1, "nome": "João Silva", "curso": "Sistemas de Informação"},
    {"id": 2, "nome": "Maria Oliveira", "curso": "Engenharia de Computação"}
]

@app.route("/alunos", methods=["GET"])
def listar_alunos():
    """Retorna a lista completa de alunos."""
    return jsonify(alunos)

@app.route("/alunos", methods=["POST"])
def cadastrar_aluno():
    """Cadastra um novo aluno com base no JSON enviado."""
    dados = request.get_json()
    novo_aluno = {
        "id": len(alunos) + 1,
        "nome": dados["nome"],
        "curso": dados["curso"]
    }
    alunos.append(novo_aluno)
    return jsonify(novo_aluno), 201

@app.route("/alunos/<int:id>", methods=["GET"])
def buscar_aluno(id):
    """Busca um aluno específico pelo ID."""
    for aluno in alunos:
        if aluno["id"] == id:
            return jsonify(aluno)
    return jsonify({"erro": "Aluno não encontrado"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)