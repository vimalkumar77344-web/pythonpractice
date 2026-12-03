import asyncio
async def call_ai(question:str):
    print(f"sending question:{question}")
    await asyncio.sleep(2)
    print(f"answer is:{question}")
async def main():
    await asyncio.gather(
        call_ai("what is ai ?"),
        call_ai("what is RAG ?")
    )
asyncio.run(main())