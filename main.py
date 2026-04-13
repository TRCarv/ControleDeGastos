import customtkinter as ctk
from tkcalendar import DateEntry
from datetime import date
from banco import BancoDeDados



class MenuPrincipal(ctk.CTk):
    def __init__(self):
        super().__init__()


        self.db = BancoDeDados()
        gastos = ["Mercado", "Recorrente", "Gasolina"]

        # self.tabview = ctk.CTkTabview(self)
        # self.tabview.add("Lançamentos")
        # self.tabview.add("Dashboard")
        # self.tabview.tab("Lançamentos").grid_columnconfigure((0, 1, 2, 3), weight=1)
        # self.tabview.tab("Dashboard").grid_columnconfigure(0, weight=1)


        # self.setup_aba_lancamentos()
        # self.setup_aba_dashboard()



        self.title("Sistema Financeiro")
        self.geometry("750x250")
        self.grid_columnconfigure((0,1,2,3), weight = 1)
        self.label_menu_principal = ctk.CTkLabel(self, text = "Controle de Gastos")
        self.label_menu_principal.grid(row = 0, column = 0, columnspan=4, pady = 15)
        self.dropdown = ctk.CTkOptionMenu( self, values = gastos)
        self.dropdown.grid(row = 1,column = 0, padx = 10)

        self.campo_data = DateEntry(
            self, 
            width=12, 
            background='#2b2b2b', 
            foreground='white', 
            borderwidth=2,
            date_pattern='dd/mm/yyyy'
        )
        self.campo_data.grid(row=1, column=1, padx=10)
        
        self.campo_valor = ctk.CTkEntry(self,placeholder_text="Digite o gasto", placeholder_text_color="gray")
        self.campo_valor.grid(row = 1, column = 2, padx = 10)
        self.botao_adicionar_gastos = ctk.CTkButton(self,text="Adicionar Gastos", command=self.button_callback)
        self.botao_adicionar_gastos.grid(row = 1, column = 3, padx = 20, pady=(10,10),sticky = "w")
        

    def button_callback(self):
        print("Tentando Salvar...")
        valor_digitado = self.campo_valor.get()
        categoria = self.dropdown.get()
        data_obj = self.campo_data.get_date()
        data_formatada = data_obj.strftime("%Y-%m-%d")

        try:
            valor_final = float(valor_digitado.replace(",","."))
            sucesso = self.db.inserir_gasto(categoria,data_formatada,valor_final)

            if sucesso:
                print("Dado salvo com sucesso")
                self.campo_valor.delete(0,"end")
                self.campo_data.set_date(date.today())
                self.focus()

            else:
                print("Erro ao salvar no banco")
        except Exception as e:
            print(f"Erro: Valor inválido: {e}")
        




if __name__ == "__main__":
    app = MenuPrincipal()
    app.mainloop()

