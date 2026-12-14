from fastapi import FastAPI
from pydantic import BaseModel

class Tarefa(BaseModel):
    titulo: str

app = FastAPI(
    title="Gerenciador de Tarefas",
    description="API para gerenciamento de tarefas",
    version="1.0.0"
)

tarefas = []
proximo_id = 1


@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo ao gerenciador de Tarefas!",
        "status": "online"
    }


@app.post("/tarefas")
def adicionar_tarefa(tarefa: Tarefa):
    global proximo_id

    nova_tarefa = {
        "id": proximo_id,
        "titulo": tarefa.titulo
    }

    tarefas.append(nova_tarefa)
    proximo_id += 1

    return nova_tarefa


@app.get("/tarefas")
def listar_tarefas():
    return tarefas


@app.put("/tarefas/{id}")
def atualizar_tarefa(id: int, tarefa: Tarefa):
    for item in tarefas:
        if item["id"] == id:
            item["titulo"] = tarefa.titulo

            return {
                "mensagem": "Tarefa atualizada!",
                "tarefa": item
            }

    return {"erro": "Tarefa não encontrada"}


@app.delete("/tarefas/{id}")
def excluir_tarefa(id: int):
    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefas.remove(tarefa)

            return {"mensagem": "Tarefa excluída!"}

    return {"erro": "Tarefa não encontrada"}
