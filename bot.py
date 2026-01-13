import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# 🔐 REMPLACE ICI PAR TON TOKEN (celui de BotFather)
TOKEN = "8061880713:AAHghX_atEeOpAnFPPD0Dt1mOmtCa-pU2r4"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# Commande /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Bienvenue !\n\n"
        "Je suis ton bot Telegram.\n"
        "Commande disponible :\n"
        "/start – démarrer le bot"
    )

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    print("🤖 Bot lancé...")
    app.run_polling()

if __name__ == "__main__":
    main()
