import asyncio
from fastmcp import Client

app_uri = "file:///home/user/projects/app"
roots_list = [app_uri]

async def sample_client():
    async with Client("server.py", roots=roots_list) as client:
        result = await client.call_tool(
            "process_file", 
            {"filename": "data.csv"}
        )
        print(result)

if __name__ == "__main__":
    asyncio.run(sample_client())