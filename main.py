
import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

replies = {
    "مرحبا": "يا هلا والله، نورت الخاص 🔥",
    "السلام عليكم": "وعليكم السلام ورحمة الله",
    "كيفك": "بخير، دامك بخير",
    "مين انت": "أنا بوت غضب 🤖",
    "غضب": "غضب حاضر 🔥",
    "شكرا": "العفو، بالخدمة",
    "باي": "مع السلامة، نورتنا",
}

@bot.message_handler(
    func=lambda message: message.chat.type == "private"
)
def auto_reply(message):
    text = message.text

    if not text:
        return

    found = False

    for word, reply in replies.items():
        if word in text:
            bot.reply_to(message, reply)
            found = True
            break

    if not found:
        bot.reply_to(
            message,
            "وصلت رسالتك، بوت غضب بيرد عليك قريباً 🔥"
        )

print("Ghadab Bot Started")
bot.infinity_polling()
