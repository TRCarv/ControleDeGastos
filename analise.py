import matplotlib.pyplot as plt
import sqlite3


def gerar_grafico_pizza_por_mes(mes, ano):
    try:
        # 1. Conecta ao banco de dados
        con = sqlite3.connect("dados.db")
        cur = con.cursor()

        # 2. Prepara a query SQL
        # Explicando: Soma os valores, agrupa por categoria, filtrando pelo mês e ano exatos.
        query = """
            SELECT categoria, SUM(valor) 
            FROM Gastos 
            WHERE strftime('%m', adicionado_em) = ? AND strftime('%Y', adicionado_em) = ?
            GROUP BY categoria
        """
        
        # Executa a query passando o mês e ano como strings (ex: '04' e '2026')
        cur.execute(query, (mes, ano))
        resultados = cur.fetchall() # Pega todos os resultados
        con.close()

        # 3. Verifica se existem dados naquele mês
        if not resultados:
            print(f"Nenhum gasto encontrado para o mês {mes}/{ano}.")
            return

        # 4. Separa os dados para o Matplotlib
        categorias = []
        valores = []
        
        for linha in resultados:
            categorias.append(linha[0]) # Nome da Categoria
            valores.append(linha[1])    # Soma dos Valores

        # 5. Configura e desenha o gráfico de pizza
        plt.figure(figsize=(7, 7)) # Tamanho da janela do gráfico
        
        # cores opcionais, se não colocar o plt escolhe sozinho
        cores = ['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0'] 
        
        plt.pie(
            valores, 
            labels=categorias, 
            colors=cores,
            autopct='%1.1f%%', # Mostra a porcentagem com 1 casa decimal
            startangle=140,    # Gira o gráfico para começar num ângulo mais bonito
            shadow=True        # Adiciona uma sombrinha 3D
        )
        
        plt.title(f"Distribuição de Gastos - {mes}/{ano}", fontsize=14)
        plt.axis('equal') # Garante que a pizza seja redonda e não oval
        
        # Mostra o gráfico na tela
        plt.show()

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

# --- Testando a função ---
# Lembre-se de colocar o mês com dois dígitos ('01', '02', ..., '12')
# Substitua pelos meses em que você já adicionou testes no seu app!
gerar_grafico_pizza_por_mes('04', '2026')