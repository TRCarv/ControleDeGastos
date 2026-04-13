import customtkinter as ctk

def button_callback():
    print("Botão pressionado!")

    if campo_texto:
        texto = campo_texto.get()
        print(texto)
        campo_texto.delete(0,'end')
        campo_texto.focus()

def opcao_selecionada(escolha):
    print(f"Tu escolheu a opção {escolha}")

gastos = ["Mercado", "Recorrente", "Gasolina"]

app = ctk.CTk()
app.title("Sistema Financeiro")
app.geometry("500x500")
app.grid_columnconfigure((0,2), weight = 1)
label_menu_principal = ctk.CTkLabel( app,text = "Menu Principal")
label_menu_principal.grid(row = 0, column = 0, columnspan=2, pady = 15)
dropdown = ctk.CTkOptionMenu(app,
values=gastos)
dropdown.grid(row = 1,column = 0)

campo_texto = ctk.CTkEntry(app,placeholder_text="Digite o gasto", placeholder_text_color="gray")
campo_texto.grid(row = 1, column = 1, padx = 20, pady=(10,10),sticky = "w")
botao_adicionar_gastos = ctk.CTkButton(app,text="Adicionar Gastos", command=button_callback)
botao_adicionar_gastos.grid(row = 1, column = 2, padx = 20, pady=(10,10),sticky = "w")




app.mainloop()