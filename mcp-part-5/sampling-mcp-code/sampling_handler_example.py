from fastmcp.client.sampling import SamplingMessage, SamplingParams, RequestContext
from litellm import acompletion

async def sampling_handler(messages: list[SamplingMessage],
                           params: SamplingParams,
                           ctx: RequestContext) -> str:

    """Handle sampling requests using LiteLLM and OpenAI GPT-4o."""

    chat_messages = []
    
    if params.systemPrompt:
        chat_messages.append({"role": "system", 
                              "content": params.systemPrompt})
                              
    for m in messages:
        if m.content.type == "text":
            chat_messages.append({"role": m.role, 
                                  "content": m.content.text})

    try:
        response = await acompletion(model="gpt-4o",
                                     messages=chat_messages,
                                     api_key="your_api_key",
        )
        generated_text = response["choices"][0]["message"]["content"]
    
    except Exception as e:
        generated_text = f"[Error: LLM failed: {e}]"

    return generated_text

    from fastmcp import Client
import asyncio

client = Client("path/to/server_file_name.py",
                sampling_handler=sampling_handler)

async def main():
    async with client:
        result = await client.call_tool("summarize_document",
                                        {"document_text": "Your text here"})
        print(result)

if __name__ == "__main__":
    asyncio.run(main())