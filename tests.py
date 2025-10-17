# test_tarefa.py

import unittest
from tarefa import GerenciadorDeTarefas


class TestGerenciadorDeTarefas(unittest.TestCase):

    def setUp(self):
        self.gerenciador = GerenciadorDeTarefas()
        self.gerenciador.adicionar_tarefa("Tarefa Padrão", "Descrição Padrão")

    def test_01_adicionar_tarefa_com_sucesso(self):
        self.assertEqual(len(self.gerenciador.tarefas), 1)
        self.assertEqual(self.gerenciador.tarefas[0].nome, "Tarefa Padrão")
        self.assertEqual(self.gerenciador.tarefas[0].status, "em andamento")

    def test_02_rejeitar_tarefa_sem_nome(self):
        with self.assertRaisesRegex(ValueError, "O nome da tarefa não pode ser vazio."):
            self.gerenciador.adicionar_tarefa("", "Descrição qualquer")  # <--- Adicione 4 espaços aqui

    def test_03_marcar_tarefa_como_concluida(self):
        self.gerenciador.marcar_como_concluida(0)
        self.assertEqual(self.gerenciador.tarefas[0].status, "concluída")

    def test_04_tarefas_concluidas_nao_podem_ser_marcadas_novamente(self):
        self.gerenciador.marcar_como_concluida(0) # Primeira marcação
        self.assertEqual(self.gerenciador.tarefas[0].status, "concluída")
        self.gerenciador.marcar_como_concluida(0) # Tentativa de remarcar
        self.assertEqual(self.gerenciador.tarefas[0].status, "concluída") # Status deve permanecer

    def test_05_marcar_tarefa_como_em_andamento(self):
        self.gerenciador.marcar_como_em_andamento(0)
        self.assertEqual(self.gerenciador.tarefas[0].status, "em andamento")

    def test_06_nao_marcar_em_andamento_tarefa_concluida(self):
        self.gerenciador.marcar_como_concluida(0)
        with self.assertRaises(ValueError):
            self.gerenciador.marcar_como_em_andamento(0)

    def test_07_editar_tarefa_existente(self):
        self.gerenciador.editar_tarefa(0, "Nome Atualizado", "Descrição Atualizada")
        self.assertEqual(self.gerenciador.tarefas[0].nome, "Nome Atualizado")
        self.assertEqual(self.gerenciador.tarefas[0].descricao, "Descrição Atualizada")

    def test_08_impedir_edicao_de_tarefa_inexistente(self):
        with self.assertRaisesRegex(IndexError, "Tarefa inexistente."):
            self.gerenciador.editar_tarefa(99, "Nome", "Desc")

    def test_09_remover_tarefa_com_sucesso(self):
        self.assertEqual(len(self.gerenciador.tarefas), 1)
        self.gerenciador.excluir_tarefa(0)
        self.assertEqual(len(self.gerenciador.tarefas), 0)

    def test_10_tratar_exclusao_de_tarefa_inexistente(self):
        with self.assertRaisesRegex(IndexError, "Tarefa inexistente."):
            self.gerenciador.excluir_tarefa(99)

if __name__ == '__main__':
    unittest.main(verbosity=2)
