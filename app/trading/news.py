"""Optional headlines from NewsAPI. Headlines are untrusted text: they are passed to the model as data only."""

import logging

import httpx

logger = logging.getLogger("tradeagent.news")


def make_news(api_key: str):
    async def fetch(symbol: str) -> str:
        if not api_key:
            return "No news feed configured."
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                resp = await client.get("https://newsapi.org/v2/everything", params={
                    "q": f"{symbol} NSE India", "language": "en", "sortBy": "publishedAt", "pageSize": 5,
                }, headers={"X-Api-Key": api_key})
            articles = resp.json().get("articles", []) if resp.status_code == 200 else []
        except Exception as e:
            logger.warning(f"news fetch failed: {type(e).__name__}")
            return "News feed unavailable."
        lines = [f"- {a.get('title', '')[:200]} ({(a.get('source') or {}).get('name', '')})" for a in articles[:5]]
        return "\n".join(lines) or "No recent headlines."
    return fetch
