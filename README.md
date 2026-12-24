# Gerenciador de Tarefas

Uma aplicação web desenvolvida para organizar tarefas de maneira simples e prática, utilizando Python no back-end e tecnologias web no front-end.

## Sobre o projeto

O Gerenciador de Tarefas é um projeto pessoal desenvolvido com o objetivo de colocar em prática meus estudos de programação e desenvolvimento web.

A aplicação permite criar, visualizar, editar e excluir tarefas, além de acompanhar seu andamento por meio dos status Pendente e Concluída.

O projeto também utiliza um banco de dados SQLite para armazenar as informações, mantendo as tarefas salvas mesmo após o encerramento da aplicação.

## Funcionalidades

- **Cadastro de tarefas:** adicione novas tarefas à lista.
- **Visualização:** consulte todas as tarefas cadastradas.
- **Edição:** altere o título de uma tarefa.
- **Exclusão:** remova tarefas que não são mais necessárias.
- **Controle de status:** alterne entre Pendente e Concluída.
- **Persistência de dados:** mantenha suas tarefas armazenadas no banco de dados.

## Tecnologias utilizadas

| Tecnologia | Utilização no projeto |
|---|---|
| Python | Linguagem principal do projeto |
| FastAPI | Desenvolvimento do back-end e da API |
| Uvicorn | Servidor ASGI para execução da aplicação |
| Pydantic | Validação dos dados |
| SQLite | Armazenamento das tarefas |
| HTML | Estrutura da interface |
| CSS | Estilização da aplicação |
| JavaScript | Interatividade e comunicação com a API |
| Git e GitHub | Versionamento e organização do projeto |

## Estrutura do projeto

```text
gerenciador-de-tarefas/
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── gerenciador.py      # Versão inicial do projeto via terminal
├── main.py             # Aplicação FastAPI, rotas da API e acesso ao banco
├── requirements.txt    # Dependências do projeto
├── README.md
└── .gitignore
```

## Endpoints da API

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/` | Exibe a interface web da aplicação |
| `GET` | `/tarefas` | Lista todas as tarefas cadastradas |
| `POST` | `/tarefas` | Cria uma nova tarefa |
| `PUT` | `/tarefas/{id}` | Atualiza o título de uma tarefa |
| `PATCH` | `/tarefas/{id}/status` | Altera o status para `Pendente` ou `Concluída` |
| `DELETE` | `/tarefas/{id}` | Exclui uma tarefa |

## Como executar

Clone o repositório e acesse a pasta do projeto:

```bash
git clone https://github.com/Denysfabricio/gerenciador-de-tarefas.git
cd gerenciador-de-tarefas
```

Crie um ambiente virtual (recomendado):

```bash
python -m venv .venv
```

Para ativar o ambiente virtual, é necessário executar o comando correspondente ao seu sistema operacional:

- **Windows (PowerShell):**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- **Linux/macOS:**
  ```bash
  source .venv/bin/activate
  ```

Com o projeto disponível localmente, instale as dependências:

```bash
pip install -r requirements.txt
```

Inicie o servidor:

```bash
uvicorn main:app --reload
```

O banco de dados SQLite (`tarefas.db`) é criado automaticamente ao iniciar a aplicação.

Acesse a aplicação:

- **Aplicação:** http://127.0.0.1:8000
- **Documentação da API:** http://127.0.0.1:8000/docs

## Aprendizados

Durante o desenvolvimento deste projeto, pude praticar conceitos de programação com Python, criação de APIs, integração com banco de dados, desenvolvimento de interfaces web e utilização do Git para versionamento.

Este projeto faz parte da minha jornada de aprendizado em programação e representa um passo importante na minha evolução como desenvolvedor.

## Autor

**Denys Fabricio**

Estudante de Programação | Back-end Developer in Progress

[GitHub](https://github.com/Denysfabricio)
