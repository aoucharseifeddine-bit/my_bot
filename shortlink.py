"""
🔗 Short Link Service — ShrinkMe.io integration
Direct YouTube links for first FREE_VIDEO_LIMIT videos,
short links for everything after.
"""

import aiohttp
import logging
from config import SHRINKME_API_KEY, SHRINKME_API_URL, FREE_VIDEO_LIMIT

logger = logging.getLogger(__name__)


async def shorten_url(long_url: str) -> str:
    """
    Call ShrinkMe API to shorten a URL.
    Falls back to original URL if the API call fails.
    """
    params = {
        "api":  SHRINKME_API_KEY,
        "url":  long_url,
    }
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(SHRINKME_API_URL, params=params, timeout=aiohttp.ClientTimeout(total=10)) as resp:
                if resp.status == 200:
                    data = await resp.json(content_type=None)
                    # ShrinkMe returns {"status":"success","shortenedUrl":"..."}
                    if data.get("status") == "success":
                        return data["shortenedUrl"]
    except Exception as e:
        logger.warning(f"ShrinkMe API error: {e}")

    # Fallback: return original URL
    return long_url


async def get_video_url(youtube_url: str, videos_watched_in_category: int) -> str:
    """
    Decide whether to return a direct link or a shortened link
    based on how many videos the user has already watched in this category.
    """
    if videos_watched_in_category < FREE_VIDEO_LIMIT:
        # First N videos: direct link
        return youtube_url
    else:
        # After N videos: monetized short link
        return await shorten_url(youtube_url)
