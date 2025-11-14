import aiohttp


async def call_scoring(url: str, payload: dict):
    async with aiohttp.ClientSession() as session:
        await session.post(url, json=payload)