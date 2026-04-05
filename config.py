"""
⚙️  Bot Configuration
Replace placeholder values with your real credentials.
"""

# ── Telegram ──────────────────────────────────────────────────────────────────
BOT_TOKEN = "8616165030:AAGfYo1EnH6sgdIskDZ3qp1VJCgAez1wndc"          # @BotFather token

# ── Short-link API (ShrinkMe.io) ──────────────────────────────────────────────
SHRINKME_API_KEY = "ebad9fc651a3c5afed049d4f00fe7bcbbc4c1761"  # shrinkme.io dashboard → API
SHRINKME_API_URL = "https://shrinkme.io/api"

# ── Pomodoro timings (seconds) ────────────────────────────────────────────────
POMODORO_WORK_SECONDS  = 50 * 60   # 50 minutes
POMODORO_BREAK_SECONDS = 10 * 60   # 10 minutes

# ── Points ────────────────────────────────────────────────────────────────────
POINTS_PER_VIDEO    = 10
POINTS_DAILY_REWARD = 20
POINTS_REFERRAL     = 50           # awarded to referrer per new user

# ── Free videos before paywall ────────────────────────────────────────────────
FREE_VIDEO_LIMIT = 2               # first N videos use direct YouTube links

# ── Database ──────────────────────────────────────────────────────────────────
DATABASE_PATH = "bot_database.db"
