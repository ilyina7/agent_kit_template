# tests/env/check_env.py
import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
from pymilvus import connections
from sqlalchemy import text
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

# 项目根目录 = tests/env/check_env.py 往上两级
ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env.local")


async def check_postgresql():
    print("测试pg的数据库连接")
    url = (
        f"postgresql+asyncpg://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
    )
    engine = create_async_engine(url)
    try:
        Session = async_sessionmaker(engine)
        async with Session() as session:
            res = await session.execute(text("select 10"))
            assert res.scalar() == 10
        print("pg连接成功")
    finally:
        await engine.dispose()


async def check_milvus():
    print("测试milvus的数据库连接")
    connections.connect(
        host=os.getenv("MILVUS_HOST", "localhost"),
        port=int(os.getenv("MILVUS_PORT", "19531")),
        alias="default",
    )
    print("milvus连接成功")


async def main():
    await asyncio.gather(check_postgresql(), check_milvus())


if __name__ == "__main__":
    asyncio.run(main())