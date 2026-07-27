from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes
)

# BU YERGA BOT TOKENINGIZNI YOZING
TOKEN = "8986430960:AAGJoVipy38N2RNxrAMqKMdZj2q7P_tu4Q8"

users = {}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id not in users:
        users[user_id] = {
            "balance": 0,
            "history": []
        }

    await update.message.reply_text(
        "👋 Salom!\n\n"
        "Xarajat hisoblash botiga xush kelibsiz.\n\n"
        "Misollar:\n"
        "➕ +100000 - pul qo‘shish\n"
        "➖ -50000 ovqat - xarajat\n"
        "💰 balans - balansni ko‘rish\n"
        "📋 tarix - xarajatlar tarixi"
    )


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip()

    if user_id not in users:
        users[user_id] = {
            "balance": 0,
            "history": []
        }

    user = users[user_id]

    if text.lower() == "balans":
        await update.message.reply_text(
            f"💰 Balansingiz: {user['balance']:,} so‘m"
        )
        return


    if text.lower() == "tarix":
        if not user["history"]:
            await update.message.reply_text("📋 Hali xarajatlar yo‘q.")
            return

        result = "📋 Tarix:\n\n"
        for item in user["history"][-10:]:
            result += item + "\n"

        await update.message.reply_text(result)
        return


    try:
        amount = int(text.split()[0])
        comment = " ".join(text.split()[1:])

        if amount > 0:
            user["balance"] += amount
            user["history"].append(
                f"➕ {amount:,} so‘m {comment}"
            )

            await update.message.reply_text(
                f"✅ {amount:,} so‘m qo‘shildi\n"
                f"💰 Balans: {user['balance']:,} so‘m"
            )

        elif amount < 0:
            expense = abs(amount)

            user["balance"] -= expense
            user["history"].append(
                f"➖ {expense:,} so‘m {comment}"
            )

            await update.message.reply_text(
                f"💸 {expense:,} so‘m xarajat yozildi\n"
                f"💰 Balans: {user['balance']:,} so‘m"
            )

    except:
        await update.message.reply_text(
            "❌ Noto‘g‘ri format.\n\n"
            "Misol:\n"
            "+100000\n"
            "-50000 ovqat"
        )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT, message_handler)
    )

    print("Bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()