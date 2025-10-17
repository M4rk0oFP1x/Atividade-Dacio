# tarefa.py

class Tarefa:
    def __init__(self, nome, descricao):
        if not nome or not nome.strip():
            raise ValueError("O nome da tarefa não pode ser vazio.")
        self.nome = nome
        self.descricao = descricao
        self.status = "em andamento"

class GerenciadorDeTarefas:
    def __init__(self):
        self.tarefas = []

    def _validar_indice(self, indice):
        if not 0 <= indice < len(self.tarefas):
            raise IndexError("Tarefa inexistente.")

    def adicionar_tarefa(self, nome, descricao):
        nova_tarefa = Tarefa(nome, descricao)
        self.tarefas.append(nova_tarefa)

    def marcar_como_concluida(self, indice_tarefa):
        self._validar_indice(indice_tarefa)
        if self.tarefas[indice_tarefa].status == "concluída":
            return
        self.tarefas[indice_tarefa].status = "concluída"

    def marcar_como_em_andamento(self, indice_tarefa):
        self._validar_indice(indice_tarefa)
        if self.tarefas[indice_tarefa].status == "concluída":
             raise ValueError("Não é possível marcar como 'em andamento' uma tarefa já concluída.")
        self.tarefas[indice_tarefa].status = "em andamento"

    def editar_tarefa(self, indice_tarefa, nome, descricao):
        self._validar_indice(indice_tarefa)
        if not nome or not nome.strip():
            raise ValueError("O nome da tarefa não pode ser vazio.")
        self.tarefas[indice_tarefa].nome = nome
        self.tarefas[indice_tarefa].descricao = descricao

    def excluir_tarefa(self, indice_tarefa):
        self._validar_indice(indice_tarefa)
        self.tarefas.pop(indice_tarefa)