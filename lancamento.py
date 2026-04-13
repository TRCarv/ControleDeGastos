import customtkinter as ctk
from tkcalendar import DateEntry
from datetime import date

class AbaLancamentos(ctk.CTkFrame):
    def __init__(self, master, db):
        super().__init__(master, fg_color="transparent")
        self.db = db
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)

        
        ctk.CTkLabel(self, text="Registrar Gasto", font=("Arial", 18, "bold"), text_color="#ff7b7b").grid(row=0, column=0, columnspan=4, pady=(20, 10))
        
        self.drop_gastos = ctk.CTkOptionMenu(self, values=["Mercado", "Gasolina", "Saúde", "Lazer"])
        self.drop_gastos.grid(row=1, column=0, padx=10)
        
        self.data_gasto = DateEntry(self, width=12, background='#2b2b2b', foreground='white', date_pattern='dd/mm/yyyy')
        self.data_gasto.grid(row=1, column=1, padx=10)
        
        self.val_gasto = ctk.CTkEntry(self, placeholder_text="Valor R$")
        self.val_gasto.grid(row=1, column=2, padx=10)
        
        self.btn_gasto = ctk.CTkButton(self, text="Salvar Gasto", fg_color="#d32f2f", hover_color="#b71c1c",
                                      command=self.salvar_gasto)
        self.btn_gasto.grid(row=1, column=3, padx=10)

    
    
        ctk.CTkLabel(self, text="Registrar Receita", font=("Arial", 18, "bold"), text_color="#4caf50").grid(row=2, column=0, columnspan=4, pady=(40, 10))
        
        self.drop_receitas = ctk.CTkOptionMenu(self, values=["Salário", "Freelance", "Investimento", "Outros"])
        self.drop_receitas.grid(row=3, column=0, padx=10)
        
        self.data_receita = DateEntry(self, width=12, background='#2b2b2b', foreground='white', date_pattern='dd/mm/yyyy')
        self.data_receita.grid(row=3, column=1, padx=10)
        
        self.val_receita = ctk.CTkEntry(self, placeholder_text="Valor R$")
        self.val_receita.grid(row=3, column=2, padx=10)
        
        self.btn_receita = ctk.CTkButton(self, text="Salvar Receita", fg_color="#2e7d32", hover_color="#1b5e20",
                                        command=self.salvar_receita)
        self.btn_receita.grid(row=3, column=3, padx=10)

    def salvar_gasto(self):
        val = self.val_gasto.get()
        cat = self.drop_gastos.get()
        dat = self.data_gasto.get_date().strftime("%Y-%m-%d")
        try:
            if self.db.inserir_gasto(cat, dat, float(val.replace(",", "."))):
                self.val_gasto.delete(0, "end")
                print("Gasto salvo!")
        except ValueError: print("Valor de gasto inválido")

    def salvar_receita(self):
        val = self.val_receita.get()
        cat = self.drop_receitas.get()
        dat = self.data_receita.get_date().strftime("%Y-%m-%d")
        try:
            if self.db.inserir_receita(cat, dat, float(val.replace(",", "."))):
                self.val_receita.delete(0, "end")
                print("Receita salva!")
        except ValueError: print("Valor de receita inválido")