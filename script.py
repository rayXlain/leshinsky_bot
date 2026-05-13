import telebot
import random

TOKEN = "8605311696:AAFgixfE6z1Tjh1FwqPFD4YuQUNUZ2WBO78"

bot = telebot.TeleBot(TOKEN)

opush_count = 0

responses = [
    "Лёха — конченый водолаз, сосёт лучше пылесоса",
    "Лёха — хуесос года, чемпион мира по глубокому горлу",
    "Это тот самый Лёха, который ебётся с мужиками за шоколадку",
    "Лёха — шлюха района, берёт в рот и в жопу без вопросов",
    "Лёха? Да это же местная спермоприёмница",
    "Лёха — пидор с опытом, уже третий год в пассиве",
    "Лёха-хуеплот, рекордсмен по глотанию",
    "Лёха — профессиональный ковёрный ныряльщик 24/7",
    "Лёха — ходячий унитаз для спермы",
    "Лёха сосал, сосёт и будет сосать",
    "Лёха — официальная блядь нашего чата",
    "Пиздец, опять этот ебаный Лёха вылез",
    "Лёха, иди нахуй, но сначала отсоси",
    "Наш главный хуесос активировался",
    "Лёха — мастер спорта по приседаниям на толстый хуй",
]

def normalize_text(text: str) -> str:
    if not text:
        return ""
    return ''.join(text.lower().split())

# ==================== КОМАНДЫ ====================
@bot.message_handler(commands=['opush'])
def cmd_opush(message):
    global opush_count
    bot.reply_to(message, f"🔥 Лёху опустили уже <b>{opush_count}</b> раз.\n"
                          f"Продолжаем ебать эту шлюху.", parse_mode='HTML')

# ==================== ОСНОВНОЙ ТРИГГЕР ====================
@bot.message_handler(func=lambda m: True)
def who_leha(message):
    global opush_count
    
    if not message.text or message.text.startswith('/'):
        return
    
    norm = normalize_text(message.text)
    
    if "ктолёха" in norm or "ктолеха" in norm:
        response = random.choice(responses)
        bot.reply_to(message, response)
        opush_count += 1

print("Бот запущен...")
bot.infinity_polling(none_stop=True)