import asyncpg
import asyncio

async def wait_for_postgres():
    max_retries = 20  
    for i in range(max_retries):
        try:
            conn = await asyncpg.connect(
                user="postgres",
                password="postgres",
                database="spatial_db",
                host="db",
                port=5432,
            )
            await conn.close()
            print("DB is up bro.")
            return
        except Exception as e:
            print(f"DB not ready yet: {e}")
            await asyncio.sleep(2)  
    raise TimeoutError("DB never came online bro.")
