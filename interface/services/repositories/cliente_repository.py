from models.cliente import Cliente
from core.database import conectar


class ClienteRepository:

    def listar(self):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                nome,
                cpf,
                cnpj,
                oab,
                razao_social,
                nome_fantasia,
                email,
                telefone,
                observacoes,
                ativo,
                data_cadastro
            FROM clientes
            ORDER BY nome
        """)

        clientes = []

        for row in cursor.fetchall():
            clientes.append(
                Cliente(
                    id=row[0],
                    nome=row[1],
                    cpf=row[2] or "",
                    cnpj=row[3] or "",
                    oab=row[4] or "",
                    razao_social=row[5] or "",
                    nome_fantasia=row[6] or "",
                    email=row[7] or "",
                    telefone=row[8] or "",
                    observacoes=row[9] or "",
                    ativo=bool(row[10]),
                    data_cadastro=row[11] or ""
                )
            )

        conn.close()

        return clientes


    def inserir(self, cliente: Cliente):

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO clientes(
                nome,
                cpf,
                cnpj,
                oab,
                razao_social,
                nome_fantasia,
                email,
                telefone,
                observacoes,
                ativo
            )
            VALUES (?,?,?,?,?,?,?,?,?,?)
        """, (
            cliente.nome,
            cliente.cpf,
            cliente.cnpj,
            cliente.oab,
            cliente.razao_social,
            cliente.nome_fantasia,
            cliente.email,
            cliente.telefone,
            cliente.observacoes,
            int(cliente.ativo)
        ))

        conn.commit()
        conn.close()


    def excluir(self, cliente_id: int):

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM clientes WHERE id=?",
            (cliente_id,)
        )

        conn.commit()
        conn.close()


    def buscar_por_nome(self, nome):

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                nome,
                cpf,
                cnpj,
                oab,
                razao_social,
                nome_fantasia,
                email,
                telefone,
                observacoes,
                ativo,
                data_cadastro
            FROM clientes
            WHERE nome LIKE ?
            ORDER BY nome
        """, (f"%{nome}%",))

        resultados = []

        for row in cursor.fetchall():
            resultados.append(
                Cliente(
                    id=row[0],
                    nome=row[1],
                    cpf=row[2] or "",
                    cnpj=row[3] or "",
                    oab=row[4] or "",
                    razao_social=row[5] or "",
                    nome_fantasia=row[6] or "",
                    email=row[7] or "",
                    telefone=row[8] or "",
                    observacoes=row[9] or "",
                    ativo=bool(row[10]),
                    data_cadastro=row[11] or ""
                )
            )

        conn.close()

        return resultados