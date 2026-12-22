from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, StringConstraints
from typing import Annotated
import sqlite3
from pathlib import Path 
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

class Tarefa(BaseModel):
    titulo: Annotated [
         str,
         StringConstraints(
              strip_whitespace=True,
              min_lenght=1,
              max_lenght=200
         )
    ]
app = FastAPI( 
    title="Gerenciador de Tarefas",
    description="API para gerenciamento de tarefas",
    version="1.0.0"
      )
class StatusTarefa(BaseModel):
     status: str

BASE_DIR = Path(__file__).resolve().parent
app.mount(
     "/static",
     StaticFiles(directory=BASE_DIR / "static"),
     name="static"
)

def conectar_banco():
        conexao = sqlite3.connect(BASE_DIR / "tarefas.db")
        conexao.row_factory = sqlite3.Row
        return conexao

def criar_tabela():
    conexao = conectar_banco()
    conexao.execute(""" CREATE TABLE IF NOT EXISTS tarefas ( id INTEGER PRIMARY KEY AUTOINCREMENT, 
    titulo TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Pendente')""")
    conexao.commit()
    conexao.close()

criar_tabela()

@app.get("/")
def inicio():
     return FileResponse(BASE_DIR / "templates" / "index.html")

@app.post("/tarefas")
def adicionar_tarefa(tarefa: Tarefa):
    conexao = conectar_banco()
    cursor = conexao.execute(
        "INSERT INTO tarefas (titulo) VALUES (?)", 
        (tarefa.titulo,)
    )
    conexao.commit()
    nova_tarefa = conexao.execute(
        "SELECT * FROM tarefas WHERE id = ?",
        (cursor.lastrowid,)
    ).fetchone()
    conexao.close()
    return {
        "mensagem": "Tarefa salva com sucesso!",
        "tarefa": dict(nova_tarefa)
    }

@app.get("/tarefas")
def listar_tarefas():
    conexao = conectar_banco()
    tarefas_banco = conexao.execute(
        "SELECT * FROM tarefas"
    ).fetchall()
    conexao.close()
    return [dict(tarefa) for tarefa in tarefas_banco]

@app.delete("/tarefas/{id}")
def excluir_tarefa(id: int):
     conexao = conectar_banco()
     resultado = conexao.execute(
          "DELETE FROM tarefas WHERE id = ?",
          (id,)
     )
     conexao.commit()
     if resultado.rowcount == 0:
          conexao.close()
          raise HTTPException(status_code=404, detail="Tarefa não encontrada")
     conexao.close()
     return {"mensagem": "Tarefa excluída com sucesso!"}

@app.put("/tarefas/{id}")
def atualizar_tarefa(id: int, tarefa: Tarefa):
    conexao = conectar_banco()
    resultado = conexao.execute(
        "UPDATE tarefas SET titulo = ? WHERE id = ?",
        (tarefa.titulo, id)
    )
    conexao.commit()
    if resultado.rowcount == 0:
        conexao.close()
        raise HTTPException(
             status_code=404,
             detail="Tarefa não encontrada"
        )
    conexao.close()
    return {"mensagem": "Tarefa atualizada com sucesso!"}

@app.patch("/tarefas/{id}/status")
def alterar_status(id: int, tarefa: StatusTarefa):
     if tarefa.status not in ["Pendente", "Concluída"]:
          raise HTTPException(
               status_code=400,
               detail="Status inválido"
          )
     conexao = conectar_banco()
     resultado = conexao.execute(
          "UPDATE tarefas SET status = ? WHERE id =?",
          (tarefa.status, id)
     )
     conexao.commit()
     if resultado.rowcount == 0:
          conexao.close()
          raise HTTPException(
               status_code=404,
               detail="Tarefa não encontrada"
          )
     conexao.close()
     return {"mensagem": "Status atualizado com sucesso!"}