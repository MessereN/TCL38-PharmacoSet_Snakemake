import asyncio
import aiohttp
from pathlib import Path

CHUNK_SIZE = 1024 * 64  # 64 KiB


def ensure_parent_dirs():
    for p in snakemake.output:
        Path(p).parent.mkdir(parents=True, exist_ok=True)


async def download_file(session: aiohttp.ClientSession, url: str, dest: str) -> None:
    async with session.get(url) as response:
        response.raise_for_status()
        with open(dest, "wb") as f:
            while True:
                chunk = await response.content.read(CHUNK_SIZE)
                if not chunk:
                    break
                f.write(chunk)


async def download_all() -> None:
    timeout = aiohttp.ClientTimeout(total=60 * 60)  # 60 minutes
    async with aiohttp.ClientSession(timeout=timeout) as session:
        tasks = [
            download_file(session, snakemake.params.mono, snakemake.output.mono),
            download_file(session, snakemake.params.combo, snakemake.output.combo),
        ]
        await asyncio.gather(*tasks)


ensure_parent_dirs()
asyncio.run(download_all())
