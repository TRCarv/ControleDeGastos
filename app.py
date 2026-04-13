import customtkinter as ctk
from banco import BancoDeDados
from dashboard import AbaDashboard
from lancamento import AbaLancamentos



class MenuPrincipal(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.db = BancoDeDados()
        self.title("Sistema Controle de Gastos")
        self.geometry("900x600")

        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(padx=20, pady=20, fill="both", expand=True)

        self.tabview.add("Lançamentos")
        self.tabview.add("Dashboard")

        
        self.tela_lancamentos = AbaLancamentos(self.tabview.tab("Lançamentos"), self.db)
        self.tela_lancamentos.pack(fill="both", expand=True) # Faz a classe ocupar todo o espaço da aba

       
        self.tela_dashboard = AbaDashboard(self.tabview.tab("Dashboard"), self.db)
        self.tela_dashboard.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = MenuPrincipal()
    app.mainloop()