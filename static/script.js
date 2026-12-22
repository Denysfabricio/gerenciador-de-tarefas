
const campoTitulo = document.getElementById("titulo-tarefa");
const botaoAdicionar = document.getElementById("botao-adicionar");
const listarTarefas = document.getElementById("tarefas");

async function carregarTarefas() {
    try {
        const resposta = await fetch("/tarefas");

        if (!resposta.ok) {
            throw new Error(`Erro ao carregar tarefas (HTTP ${resposta.status}).`);
        }

        const tarefas = await resposta.json();

        if (!Array.isArray(tarefas)) {
            throw new Error("Formato de resposta inválido ao carregar tarefas.");
        }

        listarTarefas.innerHTML = "";

        tarefas.forEach(tarefa => {
            const item = document.createElement("div");

            const titulo = document.createElement("p");
            titulo.textContent = `${tarefa.titulo} - ${tarefa.status}`;

            // botão de conclusão ou reabertura
            const botaoStatus = document.createElement("button");

            botaoStatus.textContent =
                tarefa.status === "Pendente" ? "Concluir" : "Reabrir";

            botaoStatus.addEventListener("click", () => {
                alterarStatus(tarefa.id, tarefa.status);
            });

            // Botão de edição
            const botaoEditar = document.createElement("button");
            botaoEditar.textContent = "Editar";

            botaoEditar.addEventListener("click", () => {
                editarTarefa(tarefa.id, tarefa.titulo);
            });

            // Botão de exclusão
            const botaoExcluir = document.createElement("button");
            botaoExcluir.textContent = "Excluir";

            botaoExcluir.addEventListener("click", () => {
                excluirTarefa(tarefa.id);
            });

            item.appendChild(titulo);
            item.appendChild(botaoStatus);
            item.appendChild(botaoEditar);
            item.appendChild(botaoExcluir);

            listarTarefas.appendChild(item);
        });

    } catch (erro) {
        console.error("Erro ao carregar tarefas:", erro);
        listarTarefas.innerHTML = "";
        const mensagemErro = document.createElement("p");
        mensagemErro.textContent = "Não foi possível carregar as tarefas. Tente novamente.";
        listarTarefas.appendChild(mensagemErro);
    }
}

async function adicionarTarefa() {
    const titulo = campoTitulo.value.trim();

    if (!titulo) {
        alert("Digite o título da tarefa!");
        return;
    }

    try {
        const resposta = await fetch("/tarefas", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ titulo: titulo })
        });

        if (!resposta.ok) {
            throw new Error("Não foi possível adicionar a tarefa.");
        }

        campoTitulo.value = "";
        await carregarTarefas();

    } catch (erro) {
        console.error("Erro ao adicionar tarefa:", erro);
        alert("Não foi possível adicionar a tarefa.");
    }
}

async function excluirTarefa(id) {
    const confirmar = confirm("Deseja realmente excluir esta tarefa?");

    if (!confirmar) return;

    try {
        const resposta = await fetch(`/tarefas/${id}`, {
            method: "DELETE"
        });

        if (!resposta.ok) {
            throw new Error("Não foi possível excluir a tarefa.");
        }

        await carregarTarefas();

    } catch (erro) {
        console.error("Erro ao excluir tarefa:", erro);
        alert("Não foi possível excluir a tarefa.");
    }
}

async function editarTarefa(id, tituloAtual) {
    const novoTitulo = prompt("Digite o novo título:", tituloAtual);

    if (novoTitulo === null) return;

    if (!novoTitulo.trim()) {
        alert("O título não pode ficar vazio!");
        return;
    }

    try {
        const resposta = await fetch(`/tarefas/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                titulo: novoTitulo.trim()
            })
        });

        if (!resposta.ok) {
            throw new Error("Não foi possível editar a tarefa.");
        }

        await carregarTarefas();

    } catch (erro) {
        console.error("Erro ao editar tarefa:", erro);
        alert("Não foi possível editar a tarefa.");
    }
}

async function alterarStatus(id, statusAtual) {
    const novoStatus =
        statusAtual === "Pendente" ? "Concluída" : "Pendente";

    try {
        const resposta = await fetch(`/tarefas/${id}/status`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                status: novoStatus
            })
        });

        if (!resposta.ok) {
            throw new Error("Não foi possível alterar o status.");
        }

        await carregarTarefas();

    } catch (erro) {
        console.error("Erro ao alterar status:", erro);
        alert("Não foi possível alterar o status.");
    }
}

botaoAdicionar.addEventListener("click", adicionarTarefa);

carregarTarefas();
