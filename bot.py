import os
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

REPLY = """درود بر تو هموطن، بنده چایی‌باتِ شخصیِ ستایشم ☕️
فعلاً در دسترس نیستم؛ شاید خوابم، شاید حوصلتو ندارم 🫩
فعلاً رفع زحمت کنید تا خودم برگردم 🧏🏻‍♀️"""

async def handle_business_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.business_message

    if message.from_user and message.from_user.is_bot:
        return

    await context.bot.send_message(
        chat_id=message.chat.id,
        text=REPLY,
        business_connection_id=message.business_connection_id
    )

def main():
    token = os.environ["BOT_TOKEN"]

    app = Application.builder().token(token).build()

    app.add_handler(
        MessageHandler(
            filters.ALL,
            handle_business_message
        )
    )

    app.run_polling(
        allowed_updates=["business_message"]
    )

if __name__ == "__main__":
    main()
