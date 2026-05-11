from telethon import TelegramClient, events
import re

# =========================
# YOUR TELEGRAM API DETAILS
# =========================

api_id = 38136190
api_hash = 'YOUR_API_HASH'

# =========================
# CREATE CLIENT
# =========================

client = TelegramClient('session', api_id, api_hash)

# =========================
# SOURCE CHANNELS
# =========================

SOURCE_CHANNELS = [
    'Tinkerbell_ipo',
    'TheWealthMagnet',
    'anantladhaofficialid',
    'IPOwiz'
]

# =========================
# YOUR TARGET CHANNEL
# =========================

TARGET_CHANNEL = 'theipoupdates'

# =========================
# CLEAN TEXT FUNCTION
# =========================

def clean_text(text):

    # Remove links
    text = re.sub(r'http\S+', '', text)

    # Remove usernames
    text = re.sub(r'@\w+', '', text)

    # Remove hashtags
    text = re.sub(r'#\w+', '', text)

    # Remove extra spaces/new lines
    text = re.sub(r'\s+', ' ', text)

    # Remove unwanted promotional words
    bad_words = [
        'join now',
        'subscribe',
        'premium',
        'whatsapp',
        'telegram channel',
        'free tips'
    ]

    for word in bad_words:
        text = text.replace(word, '')

    return text.strip()

# =========================
# LISTEN FOR NEW MESSAGES
# =========================

@client.on(events.NewMessage(chats=SOURCE_CHANNELS))
async def handler(event):

    try:

        # Get message text
        text = event.message.message

        # Ignore empty messages
        if not text:
            return

        # Clean message
        cleaned = clean_text(text)

        # Ignore very short messages
        if len(cleaned) < 5:
            return

        print("\nNEW MESSAGE:")
        print(cleaned)

        # =========================
        # SEND TEXT ONLY
        # =========================

        await client.send_message(
            TARGET_CHANNEL,
            cleaned
        )

        print("POSTED TO CHANNEL")

    except Exception as e:
        print("ERROR:", e)

# =========================
# START BOT
# =========================

print("BOT RUNNING...")

client.start()

client.run_until_disconnected()