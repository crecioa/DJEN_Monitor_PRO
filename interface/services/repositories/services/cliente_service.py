from repositories.cliente_repository import ClienteRepository
from models.cliente import Cliente


class ClienteService:

    def __init__(self):
        self.repository = ClienteRepository()

    def listar(self):
        return self.repository.listar()

    def pesquisar(self, nome: str):
        return self.repository.buscar_por_nome(nome)

    def salvar(self, cliente: Cliente):

        if not cliente.nome.strip():
            raise ValueError("O nome do cliente é obrigatório.")

        self.repository.inserir(cliente)

    def excluir(self, cliente_id: int):
        self.repository.excluir(cliente_id)