from telethon.sync import TelegramClient
import os
from dotenv import load_dotenv

load_dotenv()

api_id = int(os.getenv("TELEGRAM_API_ID"))
api_hash = os.getenv("TELEGRAM_API_HASH")
phone_number = os.getenv("TELEGRAM_PHONE")  # Add this to .env

if not api_id or not api_hash or not phone_number:
    print("Error: Set TELEGRAM_API_ID, TELEGRAM_API_HASH, and TELEGRAM_PHONE in .env")
    exit(1)

# Create a TelegramClient instance
client = TelegramClient('osint_session', api_id, api_hash)

# Connect to the Telegram server
client.connect()

# Check if the user is not authorized
if not client.is_user_authorized():
    client.send_code_request(phone_number)
    code = input('Enter the code sent to your Telegram: ')
    client.sign_in(phone_number, code)

print("Telegram authentication successful!")