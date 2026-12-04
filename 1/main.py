import asyncio
from logger import logger

async def main():
    logger.info(f"TESTING...")

if __name__ == '__main__':
    asyncio.run(main())