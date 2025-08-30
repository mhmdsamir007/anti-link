"""
Telegram Link/Forward Blocker Bot (Arabic) — Produced by MSATech
Deletes any message containing a link OR a forwarded message in your group.
Sends Arabic warning after deletion (warning stays visible).
"""

import os
import re
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

# === Configuration ===
TOKEN = "8287095756:AAEuDV1jBxPRCEBn68NJGeljbBzjELo01bM"

# Arabic warning text
ARABIC_WARNING = (
    "⚠️ ممنوع توجيه الرسائل أو إرسال الروابط!\n"
)

# Regex to catch links (backup check)
LINK_REGEX = re.compile(
    r"(https?://|www\.|t\.me/|telegram\.me/|discord\.gg/|bit\.ly/)",
    re.IGNORECASE,
)


async def contains_link_or_forward(update: Update) -> bool:
    """Return True if the message has a link OR is forwarded."""
    msg = update.effective_message
    if not msg:
        return False

    # 1) If forwarded → block
    if msg.forward_date or msg.forward_from or msg.forward_from_chat:
        return True

    # 2) Telegram's built-in link detection
    try:
        entities = msg.entities or []
        if any(e.type in {"url", "text_link"} for e in entities):
            return True
    except Exception:
        pass

    # 3) Regex on text/caption
    text = msg.text or msg.caption or ""
    if LINK_REGEX.search(text):
        return True

    return False


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    msg = update.effective_message
    if not msg:
        return

    if await contains_link_or_forward(update):
        try:
            # Delete the user's message
            await msg.delete()
            # Send warning (يبقى ظاهر، ما ينمسح)
            await msg.reply_text(ARABIC_WARNING, quote=False)
        except Exception as e:
            print(f"Delete failed: {e}")


async def main() -> None:
    if not TOKEN or TOKEN == "PUT-YOUR-BOT-TOKEN-HERE":
        raise RuntimeError("Please set BOT_TOKEN with your bot token from @BotFather.")

    app = Application.builder().token(TOKEN).build()

    # Listen to all messages
    app.add_handler(MessageHandler(filters.ALL, handle_message))

    print("MSATech Link+Forward Blocker Bot is running…")
    await app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    import nest_asyncio, asyncio
    nest_asyncio.apply()
    asyncio.run(main())
