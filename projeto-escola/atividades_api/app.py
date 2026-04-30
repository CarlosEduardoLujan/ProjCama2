from flask import Flask, jsonify, request

app = Flask(__name__)

# Base de dados em memória
atividades = [
    {
        "id": 1,
        "titulo": "Lista de Docker",
        "descricao": "Criar Dockerfile",
        "aluno_id": 1,
        "status": "pendente"
    }
]

@app.route("/atividades", methods=["GET"])
def listar_atividades():
    """Retorna todas as atividades cadastradas."""
    return jsonify(atividades)

@app.route("/atividades", methods=["POST"])
def cadastrar_atividade():
    """Cadastra uma nova atividade."""
    dados = request.get_json()
    nova = {
        "id": len(atividades) + 1,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "aluno_id": dados["aluno_id"],
        "status": dados.get("status", "pendente")
    }
    atividades.append(nova)
    return jsonify(nova), 201

@app.route("/atividades/aluno/<int:aluno_id>", methods=["GET"])
def listar_por_aluno(aluno_id):
    """Filtra atividades por um aluno específico."""
    filtro = [a for a in atividades if a["aluno_id"] == aluno_id]
    return jsonify(filtro)

@app.route("/atividades/<int:id>/concluir", methods=["PUT"])
def concluir(id):
    """Atualiza o status de uma atividade para 'concluida'."""
    for a in atividades:
        if a["id"] == id:
            a["status"] = "concluida"
            return jsonify(a)
    return jsonify({"erro": "não encontrada"}), 404

if __name__ == "__main__":
    # Rodando na porta 5001 conforme seu código original
    app.run(host="0.0.0.0", port=5001)