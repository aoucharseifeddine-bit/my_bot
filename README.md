# 🤖 Productivity & Learning Telegram Bot

A fully-featured Arabic Telegram bot combining **Pomodoro time management**, **YouTube-based learning**, **a points system**, **daily rewards**, and **a referral program**. Built with **aiogram 3.x** and **SQLite**.

---

## 📁 Project Structure

```
productivity_bot/
├── bot.py                  # Entry point
├── config.py               # All settings (tokens, timings, points)
├── database.py             # Async SQLite layer (aiosqlite)
├── keyboards.py            # All inline keyboard builders
├── content.py              # Video library (categories + URLs)
├── shortlink.py            # ShrinkMe.io short-link integration
├── requirements.txt
└── handlers/
    ├── start_handler.py    # /start, /help, welcome message
    ├── pomodoro_handler.py # 50-min study / 10-min break timers
    ├── learn_handler.py    # Category → Video → Done → Points
    ├── stats_handler.py    # User stats dashboard
    ├── referral_handler.py # Invite link generator
    └── daily_reward_handler.py  # Daily bonus points
```

---

## ⚙️ Setup Instructions

### 1. Create a Telegram Bot
1. Open Telegram → search **@BotFather**
2. Send `/newbot` → follow the prompts
3. Copy your **bot token**

### 2. Get a ShrinkMe.io API Key (optional)
1. Register at [shrinkme.io](https://shrinkme.io)
2. Go to **Dashboard → API**
3. Copy your API key

### 3. Configure the Bot
Open `config.py` and fill in:
```python
BOT_TOKEN        = "YOUR_BOT_TOKEN_HERE"
SHRINKME_API_KEY = "YOUR_SHRINKME_API_KEY"
```

### 4. Add Your Videos
Open `content.py` and replace the placeholder YouTube URLs with real ones:
```python
VIDEOS = {
    "english": [
        {
            "key":         "english_0",
            "title":       "🔤 تعلم الإنجليزية - المستوى المبتدئ",
            "youtube_url": "https://www.youtube.com/watch?v=REAL_VIDEO_ID",
        },
        ...
    ],
    ...
}
```

### 5. Install Dependencies
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 6. Run the Bot
```bash
python bot.py
```

---

## 🔗 ShrinkMe API Integration

The `shortlink.py` module calls the ShrinkMe API automatically:

```
GET https://shrinkme.io/api?api=YOUR_KEY&url=https://youtube.com/watch?v=...
```

**Response:**
```json
{
  "status": "success",
  "shortenedUrl": "https://shrinkme.io/abc123"
}
```

**How it works in the bot:**
- Videos 1–2 in each category → **direct YouTube link** (user-friendly)
- Videos 3+ → **ShrinkMe short link** (monetized)
- If the API fails → falls back to the original YouTube URL automatically

---

## 🏆 Points System

| Action              | Points |
|---------------------|--------|
| Watch a new video   | +10    |
| Daily reward        | +20    |
| Refer a friend      | +50    |

---

## 🔁 Referral System

1. User taps **👥 دعوة أصدقاء**
2. Bot generates a unique deep-link: `t.me/YourBot?start=<encoded_user_id>`
3. When a new user registers via the link:
   - Referrer instantly earns **50 points**
   - Referrer gets a Telegram notification

---

## ⏱️ Pomodoro Timer

| Phase   | Duration    |
|---------|-------------|
| Study   | 50 minutes  |
| Break   | 10 minutes  |

- Timer runs in the background (`asyncio.Task`) — the user can keep using the bot
- Only **one timer per user** at a time
- Stopping mid-session cancels the timer cleanly

---

## 🗄️ Database Schema

### `users`
| Column         | Type    | Description                  |
|----------------|---------|------------------------------|
| user_id        | INTEGER | Telegram user ID (PK)        |
| username       | TEXT    | @username                    |
| full_name      | TEXT    | Display name                 |
| points         | INTEGER | Total accumulated points     |
| videos_watched | INTEGER | Total videos completed       |
| referred_by    | INTEGER | user_id of referrer (or NULL)|
| last_daily     | TEXT    | ISO date of last daily claim |
| joined_at      | TEXT    | Registration date            |

### `watched_videos`
| Column     | Type    | Description                     |
|------------|---------|---------------------------------|
| user_id    | INTEGER | Foreign key → users             |
| video_key  | TEXT    | e.g. `english_2`, `islam_0`    |
| watched_at | TEXT    | Timestamp                       |

### `referrals`
| Column      | Type    | Description        |
|-------------|---------|--------------------|
| referrer_id | INTEGER | Who sent the link  |
| new_user_id | INTEGER | Who joined via it  |
| created_at  | TEXT    | Timestamp          |

---

## 🚀 Deployment (Production)

### Systemd (Linux VPS)
```ini
# /etc/systemd/system/productivitybot.service
[Unit]
Description=Productivity Telegram Bot
After=network.target

[Service]
WorkingDirectory=/path/to/productivity_bot
ExecStart=/path/to/venv/bin/python bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```
```bash
sudo systemctl enable productivitybot
sudo systemctl start productivitybot
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "bot.py"]
```

---

## 💡 Tips

- **Test locally first** with a test bot token
- **Back up `bot_database.db`** regularly in production
- Set `FREE_VIDEO_LIMIT` in `config.py` to control when monetization kicks in
- Adjust `POMODORO_WORK_SECONDS` / `POMODORO_BREAK_SECONDS` to change timer durations

---

*Built with ❤️ using aiogram 3.x*
