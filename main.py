import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters, CallbackQueryHandler

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Токен твоего бота. ЗАМЕНИ НА СВОЙ!
TOKEN = "8403948878:AAGvIugf4CwxHpzMh9mgYX4lMXHZS5tds_A"

def build_welcome_keyboard():
    keyboard = [
        [InlineKeyboardButton("Система войн", callback_data='system_war')],
        [InlineKeyboardButton("Карта", callback_data='map')],
        [InlineKeyboardButton("Правила", callback_data='rules')],
        [InlineKeyboardButton("Как правильно РПшить?", callback_data='how_to_rp')],
        [InlineKeyboardButton("Первые шаги", callback_data='first_steps')],
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = "Привет! Я бот-помощник для проекта PW/VPI. Используй кнопки ниже, чтобы узнать больше."
    await update.message.reply_text(welcome_text, reply_markup=build_welcome_keyboard())

async def new_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for user in update.message.new_chat_members:
        if user.id == context.bot.id:
            await update.message.reply_text("Спасибо, что добавили меня в группу! Я буду приветствовать здесь новых участников.")
            continue

        welcome_text = (
            f"Добро пожаловать в наше сообщество, {user.mention_markdown_v2()} \\!\n\n"
            "Здесь ты найдешь все необходимое, чтобы начать свое путешествие в нашем проекте\\. "
            "Выбери интересующий тебя раздел ниже, и я пришлю тебе нужную информацию\\."
        )
        await update.message.reply_text(
            welcome_text,
            reply_markup=build_welcome_keyboard(),
            parse_mode='MarkdownV2'
        )

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()  # Ответим на callback, чтобы убрать "часики" у кнопки

    data = query.data
    user_name = query.from_user.first_name

    if data == 'system_war':
        text = "📖 **Система войн**\n\nЗдесь будет описание системы ведения войн, механики боев, осад и т.д."
    elif data == 'map':
        text = "🗺 **Карта мира**\n\nСсылка на актуальную карту нашего мира: [ссылка на карту]"
    elif data == 'rules':
        text = "📜 **Правила проекта**\n\n1. Правило первое...\n2. Правило второе...\n3. Уважайте друг друга."
    elif data == 'how_to_rp':
        text = "🎭 **Как правильно РПшить?**\n\nЗдесь будет гайд по отыгрышу роли, созданию качественных постов и взаимодействию с другими игроками."
    elif data == 'first_steps':
        text = "👣 **Первые шаги**\n\n1. **Выбери фракцию**...\n2. **Создай персонажа**...\n3. **Напиши вводный пост**...\n4. **Знакомься с соседями**!"
    else:
        text = "Неизвестная команда."

    await query.edit_message_text(text=text, parse_mode='Markdown')

def main():
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, new_member))
    application.add_handler(CallbackQueryHandler(button_click))

    application.run_polling()

if __name__ == '__main__':
    main()
