import os
from pathlib import Path
from dotenv import load_dotenv
from utils import get_peer_type_new
from pyrogram import utils

ENV_PATH = Path(__file__).parent.parent / 'env_config' / '.env'
load_dotenv(ENV_PATH)

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
DISCUSSION_GROUP_ID = int(os.getenv("DISCUSSION_GROUP_ID"))
NOTIFICATION_GROUP_ID = int(os.getenv("NOTIFICATION_GROUP_ID"))

utils.get_peer_type = get_peer_type_new