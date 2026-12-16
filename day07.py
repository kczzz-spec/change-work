# Day 07: asyncio 併發與限流
# 題目: fetch_all(urls, limit) 用 Semaphore 限制同時進行數
import asyncio

async def fetch(url):
    await asyncio.sleep(0.1)
    return url

async def fetch_all(urls, limit):
    # TODO
    pass

# print(asyncio.run(fetch_all(['a','b','c'], 2)))
