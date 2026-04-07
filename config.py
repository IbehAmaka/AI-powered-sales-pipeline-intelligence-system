import os
from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
EMAIL_SENDER      = os.getenv("EMAIL_SENDER")
EMAIL_PASSWORD    = os.getenv("EMAIL_PASSWORD")
EMAIL_RECIPIENT   = os.getenv("EMAIL_RECIPIENT")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT   = 587

MODEL = "claude-sonnet-4-20250514"