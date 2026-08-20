import json
from telegram import Update
from telegram.ext import ContextTypes, Application, CommandHandler


data = {"notes": [], "expenses": []}

def save_data():
    with open("data.json", "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
data = {"notes": [], "expenses": [
    {"amount": 150.0, "category": "еда"},
    {"amount": 2500.0, "category": "транспорт"}
]}

async def note_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        if not context.args:
            await update.message.reply_text("Использование: /note текст")
            return
        text = " ".join(context.args)
        data["notes"].append(text)
        save_data()
        await update.message.reply_text(f"Заметка добавлена: {text}")
    except json.JSONDecodeError:
        await update.message.reply_text("Ошибка чтения данных. Попробуй позже.")
    except Exception as e:
        await update.message.reply_text(f"Что-то пошло не так: {e}")
