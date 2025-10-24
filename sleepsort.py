import asyncio
import random

async def sleeper(x, output):
    await asyncio.sleep(x / 500)
    output.append((x, asyncio.get_event_loop().time()))

async def sleepsort(arr):
    output = []
    await asyncio.gather(*(sleeper(x, output) for x in arr))
    output.sort(key=lambda t: (t[1], t[0]))
    for x, _ in output:
        print(x)

arr = [random.randint(1, 1000) for _ in range(1000)]
asyncio.run(sleepsort(arr))
