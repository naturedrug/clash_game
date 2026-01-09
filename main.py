from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import logging
import asyncio
import random_choice
import os

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

TOKEN = "7850774087:AAFU77ESTYTiMnVRtq4o3jU6x2iHcAqnHR0"

playing = False
players = []
current_player = 0

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет. Чтобы начать игру используйте команду /new <количество игроков>")

async def new_game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global playing, players, current_player

    if not context.args:
        await update.message.reply_text("Ты должен дать количество игроков")
        return

    try:
        players_len = int(context.args[0])
    except ValueError:
        await update.message.reply_text("Количество игроков должно быть числом")
        return

    players = random_choice.choice(players_len=players_len)
    current_player = 0
    playing = True

    await update.message.reply_text("Игра началась")

async def next_player(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global current_player, players, playing

    if not playing:
        await update.message.reply_text("Игра не запущена")
        return

    if current_player >= len(players):
        playing = False
        await update.message.reply_text("Все игроки получили карты")
        return

    player = players[current_player]

    if (not player.imposter):
        msg = await update.message.reply_photo(
            photo=player.card["iconUrls"],
            caption=f"Твоя карта: {player.card['name']}"
        )

        await asyncio.sleep(3)

        await context.bot.delete_message(
            chat_id=update.effective_chat.id,
            message_id=msg.message_id
        )
    else:
        msg = await update.message.reply_text("Ты - шпион")

        await asyncio.sleep(3)

        await context.bot.delete_message(
            chat_id=update.effective_chat.id,
            message_id=msg.message_id
        )

    current_player += 1

async def stop_game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global playing
    playing = False
    await update.message.reply_text("Игра остановлена")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("new", new_game))
app.add_handler(CommandHandler("next_player", next_player))
app.add_handler(CommandHandler("stop_game", stop_game))

app.run_polling()
