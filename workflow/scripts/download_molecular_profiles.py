import asyncio
import aiohttp

CHUNK_SIZE = 1024 * 64  # 64 KiB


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
    # Optional timeout so jobs don't hang forever on slow endpoints
    timeout = aiohttp.ClientTimeout(total=60 * 60)  # 60 minutes total
    async with aiohttp.ClientSession(timeout=timeout) as session:
        tasks = [
            download_file(session, snakemake.params.variantcall, snakemake.output.variantcall),
            download_file(session, snakemake.params.rnaseq, snakemake.output.rnaseq),
            download_file(session, snakemake.params.atacseq, snakemake.output.atacseq),
            download_file(session, snakemake.params.acgh, snakemake.output.acgh),
        ]
        await asyncio.gather(*tasks)


asyncio.run(download_all())
