import telebot
# import sqlite3
from datetime import date
from dotenv import load_dotenv
import os
from banco import BancoDeDados



load_dotenv()

CHAVE_API = os.getenv("TOKEN_TELEGRAM_BOT")

bot = telebot.TeleBot(CHAVE_API)
db = BancoDeDados()


@bot.message_handler(func=lambda mensagem:True)
def receber_mensagem(mensagem):
    texto = mensagem.text.strip()
    partes = texto.rsplit(' ', 1)
    
    if len(partes) == 2:
        categoria = partes[0].capitalize() # Deixa a primeira letra maiúscula
        valor_str = partes[1]
        
        try:
            
            valor_final = float(valor_str.replace(',', '.'))
            data_hoje = date.today().strftime("%Y-%m-%d")
            
            #boolean que testa inserir no db
            sucesso = db.inserir_gasto(categoria, data_hoje, valor_final)
            
            if sucesso:
                bot.reply_to(mensagem, f"✅ Salvo com sucesso!\nCategoria: {categoria}\nValor: R$ {valor_final:.2f}")
                print("Mensagem salva no DB!")
            else:
                bot.reply_to(mensagem, "❌ Erro ao tentar salvar no banco de dados local.")
                
        except ValueError:
            bot.reply_to(mensagem, "❌ Ops! Não consegui entender o valor. Digite algo como: Mercado 150,50")
    else:
        bot.reply_to(mensagem, "ℹ️ Formato incorreto. Por favor, envie a Categoria e o Valor separados por um espaço.\nExemplo: Padaria 25,90")

print("🤖 Bot iniciado! Aguardando mensagens...")
# Fica em loop procurando mensagens
bot.polling()