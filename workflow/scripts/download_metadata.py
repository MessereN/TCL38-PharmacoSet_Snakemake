import asyncio
import aiohttp

async def download_metadata():
    async with aiohttp.ClientSession() as session:
        async with session.get(snakemake.params.samplemetadata) as r:
            r.raise_for_status()
            with open(snakemake.output.samplemetadata, "wb") as f:
                f.write(await r.read())

        async with session.get(snakemake.params.treatment_syn_rds) as r:
            r.raise_for_status()
            with open(snakemake.output.treatment_syn_rds, "wb") as f:
                f.write(await r.read())

asyncio.run(download_metadata())
