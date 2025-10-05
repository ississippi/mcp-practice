from fastmcp import FastMCP
from fastmcp.prompts.prompt import PromptMessage, TextContent
from pydantic import Field
from typing import Literal, Optional

# Initialize the MCP server
mcp = FastMCP(
        name=Sample Server",
        on_duplicate_prompts="error"
    )
    # on_duplicate_prompts are:
    # "warn" (default): Logs a warning, and the new prompt replaces the old one.
    # "error": Raises a ValueError, preventing a duplicate registration.
    # "replace": Silently replaces the existing prompt with the new one.
    # "ignore": Keeps the original prompt and ignores the new registration    

@mcp.prompt(enabled=True,
    name="analyze_data_request",
    
    description="Creates a request to analyze data",
    
    tags={"analysis", "data"}
)
def data_analysis_prompt(...) -> str:
    ...
    
@mcp.prompt()
def content(topic: str = Field(description="The subject to cover"),
            formatting: Literal["blog", "email", "social"] = "blog",
            tone: str = "professional",
            word_count: Optional[int] = None
            ) -> str:
            
    """Create a request for generating content in a specific format."""
    
    prompt = f"Please write a {formatting} post about {topic} in a {tone} tone."
    
    if word_count:
        prompt += f" It should be approximately {word_count} words long."
        
    return prompt

@mcp.prompt()
def roleplay(character: str) -> list[PromptMessage]:

    return [
        PromptMessage(role="user",
                      content=TextContent(text=f"Behave like {character}.")),
                      
        PromptMessage(role="assistant",
                      content=TextContent(text="Understood. I’m ready."))
    ]

# Prompt returning a specific message type
@mcp.prompt()
def generate_code_request(language: str,
                          task_description: str) -> PromptMessage:
    
    """Generates a user message requesting code generation."""
    
    content = f"""Write a {language} function that
                  performs the following task: 
                  {task_description}
               """
                
    return PromptMessage(role="user",
                         content=TextContent(type="text", text=content))


# "warn" (default): Logs a warning, and the new resource/template replaces the old one.
# "error": Raises a ValueError, preventing a duplicate registration of resources under the same URI.
# "replace": Silently replaces the existing resource/template with the new one.
# "ignore": Keeps the original resource/template and ignores the new registration attempt.

@mcp.prompt()
def ask_about_topic(topic: str) -> str:

    """Ask for an explanation of a topic."""
    
    return f"Can you explain the concept of '{topic}'?"


@mcp.prompt()
def analyze_job_market(role: str, location: str, num_jobs: int = 5) -> str:
    """
    Analyze the job market for top {num_jobs} jobs for '{role}' in '{location}'.
    """

    return f"""Analyze the job market for top {num_jobs} jobs for '{role}' in '{location}'.

Steps:
1. Run job search mcp tool with suitable roles and locations.
2. Review fields like title, company, type, and description.
3. Summarize:
   - Most common roles
   - Repeated skills or keywords
   - Salary trends (if any)
   - Remote vs onsite distribution

Structure insights clearly in markdown format."""

# === Prompt: Personalized Job Recommender ===


@mcp.prompt()
def personalized_job_recommender() -> str:
    """
    Use the resume to extract key skills, interests, and preferred job types.
    """

    return """Use the resume to extract key skills, interests, and preferred job types.
Then:
1. Call job search mcp tool with suitable roles and locations.
2. Review descriptions and recommend jobs.
3. Optionally call save job mcp tool on top matches.

Output sections:
- Top Matches
- Stretch Roles
- Company Highlights
"""

# prompt to use the saved jobs to create a concise summary of requirements and rewards


@mcp.prompt()
def create_match_report() -> str:
    """
    Given the attached jobs data and resume, create a concise and accurate summary of how well the resume matches the jobs.
    """

    return """Given the attached jobs data and resume, create a concise and accurate summary of how well the resume matches the jobs.

Output sections:
- Job Summary
- Resume Summary
- Job Match Summary
"""


# Run the server
if __name__ == "__main__":
    mcp.run(transport="stdio")
    # mcp.run(transport="sse", host="127.0.0.1", port=8000)