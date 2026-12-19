"""Lista de tarefas simples em Python."""


def adicionar_tarefa(tarefas, tarefa):
    tarefas.append(tarefa)
    return tarefas


def listar_tarefas(tarefas):
    for numero, tarefa in enumerate(tarefas, start=1):
        print(f"{numero}. {tarefa}")


if __name__ == "__main__":
    tarefas = []
    adicionar_tarefa(tarefas, "Estudar Python")
    adicionar_tarefa(tarefas, "Criar repositórios no GitHub")
    listar_tarefas(tarefas)
