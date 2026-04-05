"""
🗄️  Database Layer — SQLite via aiosqlite
Tables: users, watched_videos, referrals
"""

import aiosqlite
from datetime import date
from config import DATABASE_PATH


# ── Schema ────────────────────────────────────────────────────────────────────
CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (
    user_id       INTEGER PRIMARY KEY,
    username      TEXT,
    full_name     TEXT,
    points        INTEGER  DEFAULT 0,
    videos_watched INTEGER DEFAULT 0,
    referred_by   INTEGER  DEFAULT NULL,
    last_daily    TEXT     DEFAULT NULL,   -- ISO date YYYY-MM-DD
    joined_at     TEXT     DEFAULT (date('now'))
);
"""

CREATE_WATCHED_TABLE = """
CREATE TABLE IF NOT EXISTS watched_videos (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id    INTEGER NOT NULL,
    video_key  TEXT    NOT NULL,           -- unique key per video
    watched_at TEXT    DEFAULT (datetime('now')),
    UNIQUE(user_id, video_key)
);
"""

CREATE_REFERRALS_TABLE = """
CREATE TABLE IF NOT EXISTS referrals (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    referrer_id INTEGER NOT NULL,
    new_user_id INTEGER NOT NULL,
    created_at  TEXT    DEFAULT (datetime('now'))
);
"""


async def init_db():
    """Create all tables if they don't exist."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(CREATE_USERS_TABLE)
        await db.execute(CREATE_WATCHED_TABLE)
        await db.execute(CREATE_REFERRALS_TABLE)
        await db.commit()


# ── User helpers ──────────────────────────────────────────────────────────────

async def get_or_create_user(user_id: int, username: str, full_name: str, referred_by: int = None) -> dict:
    """Return user row, creating it if it doesn't exist."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row

        # Try to fetch existing user
        async with db.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ) as cursor:
            row = await cursor.fetchone()

        if row is None:
            # New user → insert
            await db.execute(
                """INSERT INTO users (user_id, username, full_name, referred_by)
                   VALUES (?, ?, ?, ?)""",
                (user_id, username, full_name, referred_by),
            )
            await db.commit()
            async with db.execute(
                "SELECT * FROM users WHERE user_id = ?", (user_id,)
            ) as cursor:
                row = await cursor.fetchone()

        return dict(row)


async def get_user(user_id: int) -> dict | None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ) as cursor:
            row = await cursor.fetchone()
        return dict(row) if row else None


async def add_points(user_id: int, points: int):
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            "UPDATE users SET points = points + ? WHERE user_id = ?",
            (points, user_id),
        )
        await db.commit()


async def mark_video_watched(user_id: int, video_key: str) -> bool:
    """
    Mark video as watched.
    Returns True if this is a NEW watch (points should be awarded),
    False if already watched before.
    """
    async with aiosqlite.connect(DATABASE_PATH) as db:
        try:
            await db.execute(
                "INSERT INTO watched_videos (user_id, video_key) VALUES (?, ?)",
                (user_id, video_key),
            )
            await db.execute(
                "UPDATE users SET videos_watched = videos_watched + 1 WHERE user_id = ?",
                (user_id,),
            )
            await db.commit()
            return True
        except aiosqlite.IntegrityError:
            # Already watched
            return False


async def has_watched_video(user_id: int, video_key: str) -> bool:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        async with db.execute(
            "SELECT 1 FROM watched_videos WHERE user_id = ? AND video_key = ?",
            (user_id, video_key),
        ) as cursor:
            return await cursor.fetchone() is not None


async def count_watched_in_category(user_id: int, category: str) -> int:
    """Count how many videos from a specific category the user has watched."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        async with db.execute(
            "SELECT COUNT(*) FROM watched_videos WHERE user_id = ? AND video_key LIKE ?",
            (user_id, f"{category}_%"),
        ) as cursor:
            row = await cursor.fetchone()
            return row[0] if row else 0


async def claim_daily_reward(user_id: int, reward_points: int) -> bool:
    """
    Attempt to claim the daily reward.
    Returns True if successfully claimed, False if already claimed today.
    """
    today = date.today().isoformat()
    async with aiosqlite.connect(DATABASE_PATH) as db:
        async with db.execute(
            "SELECT last_daily FROM users WHERE user_id = ?", (user_id,)
        ) as cursor:
            row = await cursor.fetchone()

        if row and row[0] == today:
            return False  # Already claimed

        await db.execute(
            "UPDATE users SET last_daily = ?, points = points + ? WHERE user_id = ?",
            (today, reward_points, user_id),
        )
        await db.commit()
        return True


async def add_referral(referrer_id: int, new_user_id: int, bonus_points: int):
    """Record a referral and award points to the referrer."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        try:
            await db.execute(
                "INSERT INTO referrals (referrer_id, new_user_id) VALUES (?, ?)",
                (referrer_id, new_user_id),
            )
            await db.execute(
                "UPDATE users SET points = points + ? WHERE user_id = ?",
                (bonus_points, referrer_id),
            )
            await db.commit()
        except aiosqlite.IntegrityError:
            pass  # Duplicate referral, ignore


async def get_referral_count(user_id: int) -> int:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        async with db.execute(
            "SELECT COUNT(*) FROM referrals WHERE referrer_id = ?", (user_id,)
        ) as cursor:
            row = await cursor.fetchone()
            return row[0] if row else 0
