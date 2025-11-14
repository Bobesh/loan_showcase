import aiohttp


async def notify_rejected(url: str, app_id: int, reason: str):
    async with aiohttp.ClientSession() as session:
        await session.post(url, json={"id": app_id, "reason": reason})