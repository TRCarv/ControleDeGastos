import customtkinter as ctk
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import sqlite3

class AbaDashboard(ctk.CTkFrame):
    def __init__(self, master, db):
        super().__init__(master, fg_color="transparent")
        self.db = db
        
        ctk.CTkLabel(self, text="Análise de Gastos", font=("Arial", 20, "bold")).pack(pady=10)
        
        self.btn_atualizar = ctk.CTkButton(self, text="Atualizar Gráfico", command=self.atualizar_grafico)
        self.btn_atualizar.pack(pady=10)

        self.frame_grafico = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_grafico.pack(fill="both", expand=True, padx=20, pady=20)

    def atualizar_grafico(self):
        for widget in self.frame_grafico.winfo_children():
            widget.destroy()

        try:
            con = sqlite3.connect("dados.db")
            df = pd.read_sql_query("SELECT categoria, SUM(valor) as total FROM Gastos GROUP BY categoria", con)
            con.close()

            if df.empty: return

            fig, ax = plt.subplots(figsize=(5, 4), dpi=100)
            fig.patch.set_facecolor('#2b2b2b')
            ax.pie(df['total'], labels=df['categoria'], autopct='%1.1f%%', textprops={'color':"w"})
            
            canvas = FigureCanvasTkAgg(fig, master=self.frame_grafico)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
        except Exception as e:
            print(f"Erro: {e}")