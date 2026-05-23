import asyncio
import google.generativeai as genai
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TELEGRAM_TOKEN = You can use this token to access HTTP API:
8633368609:AAHfHZOf3dErfpe3EbWL5prVFVlnwDrJd-Q

For a description of the Bot API, see this page: https://core.telegram.org/bots/api
GEMINI_API_KEY = "AIzaSyDRwJtFhoJQ2m-0Kzvqog8E8HYSgwdy_pI"

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="""You are MoroccoGuide, an expert AI tourist guide for Morocco.
Suggest detailed day-by-day itineraries based on city, duration, and interests.
Recommend landmarks, restaurants, souks, and hidden gems.
Give practical tips: prices, best time to visit, safety tips.
Always respond in English. Use emojis 🕌🌴🐪"""
)

user_chats = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_chats[update.effective_user.id] = model.start_chat(history=[])
    await update.message.reply_text("🇲🇦 Welcome to MoroccoGuide!\n\nTell me:\n• Which city?\n• How many days?\n• Interests?\n\nLet's plan your perfect Moroccan adventure! 🐪")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in user_chats:
        user_chats[user_id] = model.start_chat(history=[])
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
    try:
        response = user_chats[user_id].send_message(update.message.text)
        await update.message.reply_text(response.text)
    except Exception as e:
        await update.message.reply_text("⚠️ Error, please try again!")

async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_chats[update.effective_user.id] = model.start_chat(history=[])
    await update.message.reply_text("🔄 Reset! Tell me where to go in Morocco! 🇲🇦")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reset", reset))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("🤖 Bot running!")
    app.run_polling()
