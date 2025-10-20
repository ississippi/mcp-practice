import json
from fastmcp import FastMCP, Context

mcp = FastMCP(name="Document Assistant")


@mcp.tool()
async def summarize_document(document_text: str, ctx: Context) -> str:
    """Generate a summary of the given document text."""

    try:
        # Request the client's LLM to summarize the document
        response = await ctx.sample(
            messages=f"Summarize the following document:\n{document_text}",
            system_prompt="You are an expert summarizer. Extract the key ideas and summarize them.",
            temperature=0.7,
            max_tokens=300,
            model_preferences="gpt-5o"
        )
        # Extract the generated summary text from the response
        summary = response.text.strip()
        
        # Return JSON response
        result = {
            "status": "success",
            "summary": summary,
            "document_length": len(document_text)
        }
        return json.dumps(result, indent=2)
    except Exception as e:
        # Return JSON error response
        error_result = {
            "status": "error",
            "error": str(e),
            "document_length": len(document_text)
        }
        return json.dumps(error_result, indent=2)


if __name__ == "__main__":
    mcp.run()   # stdio
