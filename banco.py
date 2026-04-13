import sqlite3

class BancoDeDados:
    def __init__(self,nome_arquivo = "dados.db"):
        self.nome_arquivo = nome_arquivo
    
    def conectar(self):
        return sqlite3.connect(self.nome_arquivo)
    
    def inserir_gasto(self, categoria, data, valor):

        try:
            with self.conectar() as con:
                cur = con.cursor()
                query = "INSERT INTO Gastos (categoria, adicionado_em, valor) VALUES (?,?,?)"
                cur.execute(query, (categoria, data, valor))
            return True
        except Exception as e:
            print(f"Erro ao interagir com o banco: {e}")
            return False
    
    def inserir_receita(self, categoria, data, valor):
        
        try:
            with self.conectar() as con:
                cur = con.cursor()
                query = "INSERT INTO Receitas (categoria, adicionado_em, valor) VALUES(?,?,?)"
                cur.execute(query,(categoria,data,valor))
            return True
        except Exception as e:
            print(f"Erro ao inserir receita: {e}")   