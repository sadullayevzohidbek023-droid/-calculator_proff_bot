import telebot
import sympy as sp
from collections import defaultdict

TOKEN = "8511249919:AAHEaLNPjxyFq2wh0uxWhptY5IL40Undj-Q"

bot = telebot.TeleBot(TOKEN)
history = defaultdict(list)

x = sp.Symbol('x')

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🧮 Assalomu alaykum, xush kelibsiz Zohidbek botga!\n\n"
        "✨ Marhamat, misollarni kiriting.\n\n"
        "Oddiy misol: 2+5*3\n"
        "Tenglama: solve(x**2-4)\n"
        "History: /history"
    )

@bot.message_handler(commands=['history'])
def show_history(message):
    user_id = message.from_user.id
    if history[user_id]:
        text = "\n".join(history[user_id][-10:])
        bot.reply_to(message, "📜 Oxirgi 10 ta amal:\n\n" + text)
    else:
        bot.reply_to(message, "History bo'sh.")

@bot.message_handler(func=lambda message: True)
def calculate(message):
    user_id = message.from_user.id
    text = message.text.strip()

    try:
        if text.startswith("solve"):
            expr = text.replace("solve", "").strip()
            result = sp.solve(sp.sympify(expr), x)
        else:
            result = sp.sympify(text).evalf()

        answer = f"{text} = {result}"
        history[user_id].append(answer)

        bot.reply_to(message, f"🧮 Natija:\n{result}")

    except Exception as e:
        bot.reply_to(message, "❌ Xatolik! To‘g‘ri matematik ifoda kiriting.")

