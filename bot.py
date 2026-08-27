import os
import random

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing")


# =========================================================
# 133 የአማርኛ ጥያቄዎች
# =========================================================

QUESTIONS = {

    "❤️ ፍቅር": [
        "ፍቅር ማለት በአንተ አገላለጽ ምንድነው?",
        "ፍቅር ማለት በአንቺ አገላለጽ ምንድነው?",
        "ፍቅር ይዞህ ያውቃል? አሁንስ?",
        "ፍቅር ይዞሽ ያውቃል? አሁንስ?",
        "ስለምትወደው ሰው ብዙ ጊዜ ታስባለህ?",
        "ስለምትወጂው ሰው ብዙ ጊዜ ታስቢያለሽ?",
        "በፍቅር ታምናለህ?",
        "በፍቅር ታምኚያለሽ?",
        "ስለኔ ምን ታስባለህ?",
        "ስለኔ ምን ታስቢያለሽ?",
        "ለኔ ምን ትመኛለህ?",
        "ለኔ ምን ትመኛለሽ?",
        "ከኔ ጋር ምን ማድረግ ትፈልጋለህ?",
        "ከኔ ጋር ምን ማድረግ ትፈልጊያለሽ?",
        "ነገ ተገናኝተን ወክ ብናደርግ የት ትመርጣለህ?",
        "ነገ ተገናኝተን ወክ ብናደርግ የት ትመርጫለሽ?",
        "ስንት ልጆች እንዲኖርህ ትፈልጋለህ?",
        "ስንት ልጆች እንዲኖርሽ ትፈልጊያለሽ?",
        "ምን አይነት Surprise ያስደስትሃል?",
        "ምን አይነት Surprise ያስደስትሻል?",
        "ለኔ ምን ቦታ አለህ?",
        "ለኔ ምን ቦታ አለሽ?",
        "ታፈቅረኛለህ?",
        "ታፈቅረኛለሽ?",
        "የሚመችህ የKiss አይነት ምንድነው?",
        "የሚመችሽ የKiss አይነት ምንድነው?",
        "በፍቅር የሚያስደስትህ ነገር ምንድነው?",
        "በፍቅር የሚያስደስትሽ ነገር ምንድነው?",
        "የልደት ቀንህ መቼ ነው?",
        "የልደት ቀንሽ መቼ ነው?",
        "ለምትወደው ሰው የምትሰጠው ምርጥ ስጦታ ምንድነው?",
        "ለምትወጂው ሰው የምትሰጪው ምርጥ ስጦታ ምንድነው?",
        "በፍቅር ላይ ቅናተኛ ነህ?",
        "በፍቅር ላይ ቅናተኛ ነሽ?",
        "የፍቅር ግጥም ለኔ ግጠምልኝ።",
    ],

    "🎯 እውነት": [
        "ስምህ ማን ነው?",
        "ስምሽ ማን ነው?",
        "ተማሪ ነህ ወይስ ሰራተኛ?",
        "ተማሪ ነሽ ወይስ ሰራተኛ?",
        "ምን ያዝናናሃል?",
        "ምን ያዝናናሻል?",
        "ጓደኛ አለህ?",
        "ጓደኛ አለሽ?",
        "የሚመችህ የስራ አይነት ምንድነው?",
        "የሚመችሽ የስራ አይነት ምንድነው?",
        "አሪፍ ወንድ ነኝ ብለህ ታስባለህ? ምክንያቱ?",
        "አሪፍ ሴት ነኝ ብለሽ ታስቢያለሽ? ምክንያቱ?",
        "ሙሉ ማንነትህን አስተዋውቀኝ።",
        "ሙሉ ማንነትሽን አስተዋውቂኝ።",
        "ውሎህ እንዴት ነበር?",
        "ውሎሽ እንዴት ነበር?",
        "እድሜህ ስንት ነው?",
        "እድሜሽ ስንት ነው?",
        "የት ሀገር ልጅ ነህ?",
        "የት ሀገር ልጅ ነሽ?",
        "የት ሰፈር ልጅ ነህ?",
        "የት ሰፈር ልጅ ነሽ?",
        "የምትወደው የአማርኛ ፊልም ምንድነው?",
        "የምትወጂው የአማርኛ ፊልም ምንድነው?",
        "በጣም የምትፈራው ነገር ምንድነው?",
        "በጣም የምትፈሪው ነገር ምንድነው?",
        "የማትረሳው አጋጣሚ ምንድነው?",
        "የማትረሺው አጋጣሚ ምንድነው?",
        "ዋሽተህ ታውቃለህ? ምን ላይ?",
        "ዋሽተሽ ታውቂያለሽ? ምን ላይ?",
        "የህይወትህ ትልቁ ህልም ምንድነው?",
        "የህይወትሽ ትልቁ ህልም ምንድነው?",
        "በራስህ የምትወደው ባህሪ ምንድነው?",
        "በራስሽ የምትወጂው ባህሪ ምንድነው?",
    ],

    "🤫 ሚስጥር": [
        "ለማንም ያልነገርከው ሚስጥር አለ?",
        "ለማንም ያልነገርሽው ሚስጥር አለ?",
        "ሰዎች ስለአንተ የማያውቁት ነገር ምንድነው?",
        "ሰዎች ስለአንቺ የማያውቁት ነገር ምንድነው?",
        "በሰዎች ፊት ያሳፈረህ አጋጣሚ ምንድነው?",
        "በሰዎች ፊት ያሳፈረሽ አጋጣሚ ምንድነው?",
        "ለተሳሳተ ሰው message ልከህ ታውቃለህ?",
        "ለተሳሳተ ሰው message ልከሽ ታውቂያለሽ?",
        "አንድ ሰውን ለመማረክ ያደረግከው ነገር?",
        "አንድ ሰውን ለመማረክ ያደረግሽው ነገር?",
        "የምትጸጸትበት ውሳኔ አለ?",
        "የምትጸጸቺበት ውሳኔ አለ?",
        "ለጓደኛህ ሚስጥር ነግረህ ታውቃለህ?",
        "ለጓደኛሽ ሚስጥር ነግረሽ ታውቂያለሽ?",
        "በስህተት የላክከው አሳፋሪ message ምንድነው?",
        "በስህተት የላክሽው አሳፋሪ message ምንድነው?",
        "ለራስህ ብቻ የምታውቀው ልማድ አለ?",
        "ለራስሽ ብቻ የምታውቂው ልማድ አለ?",
        "ሰዎች ስለአንተ በስህተት የሚያስቡት ነገር?",
        "ሰዎች ስለአንቺ በስህተት የሚያስቡት ነገር?",
        "በሚስጥር የምትወደው ሰው አለ?",
        "በሚስጥር የምትወጂው ሰው አለ?",
        "ማንንም ሳትነግር ያደረግከው ነገር?",
        "ማንንም ሳትነግሪ ያደረግሽው ነገር?",
        "የልጅነትህ ትልቁ ሚስጥር ምንድነው?",
        "የልጅነትሽ ትልቁ ሚስጥር ምንድነው?",
        "አሁን ማንን በሚስጥር ታስባለህ?",
        "አሁን ማንን በሚስጥር ታስቢያለሽ?",
        "ከሰው የደበቅከው ስሜት አለ?",
        "ከሰው የደበቅሽው ስሜት አለ?",
    ],

    "👥 ጓደኞች": [
        "ከጓደኞችህ መካከል ሚስጥር ማቆየት የማይችለው ማነው?",
        "ከጓደኞችሽ መካከል ሚስጥር ማቆየት የማትችለው ማነው?",
        "ከጓደኞችህ መካከል በጣም አስቂኙ ማነው?",
        "ከጓደኞችሽ መካከል በጣም አስቂኟ ማነው?",
        "እውነተኛ ጓደኛ ምን ማለት ነው?",
        "ለጓደኛህ ምን ያህል ታምነዋለህ?",
        "ለጓደኛሽ ምን ያህል ታምኚዋለሽ?",
        "ከጓደኞችህ ጋር ያደረግከው በጣም አስቂኝ ነገር?",
        "ከጓደኞችሽ ጋር ያደረግሽው በጣም አስቂኝ ነገር?",
        "ከጓደኞችህ መካከል በጣም ታማኙ ማነው?",
        "ከጓደኞችሽ መካከል በጣም ታማኟ ማነው?",
        "በጣም ቅናተኛ ጓደኛ አለህ?",
        "በጣም ቅናተኛ ጓደኛ አለሽ?",
        "ከጓደኞችህ ጋር የምትወደው መዝናኛ ምንድነው?",
        "ከጓደኞችሽ ጋር የምትወጂው መዝናኛ ምንድነው?",
        "ጓደኛህ ስህተት ቢሰራ በቀጥታ ትነግረዋለህ?",
        "ጓደኛሽ ስህተት ቢሰራ በቀጥታ ትነግሪዋለሽ?",
        "ጓደኛህን በጣም የምታምነው ለምንድነው?",
        "ጓደኛሽን በጣም የምታምኚው ለምንድነው?",
        "ከጓደኛህ ጋር መጣላት ብትኖር እንዴት ትፈታዋለህ?",
        "ከጓደኛሽ ጋር መጣላት ብትኖር እንዴት ትፈቺዋለሽ?",
        "ጓደኛህ ሚስጥርህን ቢያወጣ ምን ታደርጋለህ?",
        "ጓደኛሽ ሚስጥርሽን ቢያወጣ ምን ታደርጊያለሽ?",
    ],
}


# =========================================================
# የጥያቄዎች ዝግጅት
# =========================================================

ALL_QUESTIONS = []

for category, questions in QUESTIONS.items():
    for question in questions:
        ALL_QUESTIONS.append((category, question))

# 133 ካልሆኑ በተደጋጋሚ እንዲሞሉ
while len(ALL_QUESTIONS) < 133:
    category, question = random.choice(ALL_QUESTIONS)
    ALL_QUESTIONS.append((category, question))


# =========================================================
# USER DATA
# =========================================================

games = {}


# =========================================================
# /START
# =========================================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [
            InlineKeyboardButton(
                "🎮 ጨዋታ ጀምር",
                callback_data="start"
            )
        ],
        [
            InlineKeyboardButton(
                "ℹ️ መመሪያ",
                callback_data="help"
            )
        ]
    ]

    await update.message.reply_text(
        "🎮❤️ **Love & Friends Game**\n\n"
        "👤 አንድ ሰው ብቻ ይጫወታል።\n"
        "🔢 133 ጥያቄዎች\n"
        "❤️ ፍቅር\n"
        "🎯 እውነት\n"
        "🤫 ሚስጥር\n"
        "👥 ጓደኞች\n\n"
        "👇 ለመጀመር ተጫን",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# =========================================================
# GAME START
# =========================================================

async def start_game(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    questions = random.sample(
        ALL_QUESTIONS,
        133
    )

    games[user_id] = {
        "questions": questions,
        "index": 0,
        "score": 0
    }

    await send_question(
        query.message.chat_id,
        context,
        user_id
    )


# =========================================================
# SEND QUESTION
# =========================================================

async def send_question(chat_id, context, user_id):

    game = games[user_id]

    if game["index"] >= 133:
        await finish_game(
            chat_id,
            context,
            user_id
        )
        return

    category, question = game["questions"][game["index"]]

    keyboard = [
        [
            InlineKeyboardButton(
                "➡️ ቀጣይ ጥያቄ",
                callback_data="next"
            )
        ]
    ]

    await context.bot.send_message(
        chat_id=chat_id,
        text=(
            f"🎮 **ጥያቄ {game['index'] + 1}/133**\n\n"
            f"📂 {category}\n\n"
            f"❓ **{question}**\n\n"
            "✍️ መልስህን ጻፍ።"
        ),
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# =========================================================
# NEXT QUESTION
# =========================================================

async def next_question(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    if user_id not in games:
        await query.message.reply_text(
            "❗ መጀመሪያ /start ብለህ ጀምር።"
        )
        return

    games[user_id]["score"] += 1
    games[user_id]["index"] += 1

    await send_question(
        query.message.chat_id,
        context,
        user_id
    )


# =========================================================
# ANSWER
# =========================================================

async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.effective_user.id

    if user_id not in games:
        await update.message.reply_text(
            "🎮 መጀመሪያ /start ብለህ ጨዋታውን ጀምር።"
        )
        return

    games[user_id]["score"] += 1
    games[user_id]["index"] += 1

    await update.message.reply_text(
        "✅ **መልስህ ተመዝግቧል!** ❤️\n\n"
        "⏭️ ቀጣዩ ጥያቄ እየመጣ ነው..."
    )

    await send_question(
        update.effective_chat.id,
        context,
        user_id
    )


# =========================================================
# FINISH
# =========================================================

async def finish_game(chat_id, context, user_id):

    game = games[user_id]

    score = game["score"]

    if score >= 120:
        level = "🔥 አስደናቂ!"
    elif score >= 100:
        level = "😍 በጣም ጥሩ!"
    elif score >= 70:
        level = "👍 ጥሩ!"
    else:
        level = "😄 እንደገና ሞክር!"

    await context.bot.send_message(
        chat_id=chat_id,
        text=(
            "🏆❤️ **ጨዋታው ተጠናቋል!**\n\n"
            "🔢 ጥያቄዎች: **133**\n"
            f"⭐ Score: **{score}/133**\n\n"
            f"{level}\n\n"
            "🎮 እንደገና ለመጫወት /start ብለህ ጀምር።"
        )
    )

    del games[user_id]


# =========================================================
# HELP
# =========================================================

async def help_button(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    await query.message.reply_text(
        "ℹ️ **የጨዋታው መመሪያ**\n\n"
        "👤 አንድ ሰው ብቻ ይጫወታል።\n"
        "❓ ጥያቄውን አንብብ።\n"
        "✍️ እውነተኛ መልስህን ጻፍ።\n"
        "➡️ ቀጣዩ ጥያቄ ይመጣል።\n"
        "🏆 133 ጥያቄ ሲጠናቀቅ ውጤትህን ታያለህ።"
    )


# =========================================================
# BOT
# =========================================================

app = Application.builder().token(TOKEN).build()

app.add_handler(
    CommandHandler("start", start)
)

app.add_handler(
    CallbackQueryHandler(
        start_game,
        pattern="^start$"
    )
)

app.add_handler(
    CallbackQueryHandler(
        help_button,
        pattern="^help$"
    )
)

app.add_handler(
    CallbackQueryHandler(
        next_question,
        pattern="^next$"
    )
)

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        answer
    )
)

print("Bot is running...")

app.run_polling()
