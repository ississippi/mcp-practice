from fastmcp import FastMCP

# Initialize the MCP server
mcp = FastMCP(
        name=Sample Server",
        on_duplicate_resource="error"
    )
# "warn" (default): Logs a warning, and the new resource/template replaces the old one.
# "error": Raises a ValueError, preventing a duplicate registration of resources under the same URI.
# "replace": Silently replaces the existing resource/template with the new one.
# "ignore": Keeps the original resource/template and ignores the new registration attempt.

@mcp.resource("file://about")
def get_about_info() -> str:

    """Reads and returns contents of a static text file."""

    with open("about.txt", "r", encoding="utf-8") as f:
        return f.read()

@mcp.resource("file://{path}/data.json")
def read_file(path: str) -> str:
    
    """Read the contents of a file at the given path."""
    
    with open(f"{path}/data.json", 'r') as f:
        return f.read()

@mcp.resource(
    uri="data://app-status",
    name="ApplicationStatus",
    description="Provides the current status of the application.",
    mime_type="application/json",
    tags={"monitoring", "status"}
)
def get_application_status() -> dict:
    
    """
    Internal function description docstring


    (this is ignored if description is provided above)
    """
    
    return {"status": "ok", "uptime": 12345, "version": "1.2.0"}

@mcp.resource("jobs://saved")
def get_saved_jobs() -> str:

    """
    Return markdown listing of all saved jobs.
    """
    content = "# Saved Jobs\n\n"

    for file in JOBS_DIR.glob("**/*.json"):

        try:
            with open(file, "r") as f:
                job = json.load(f)
                content += f"## {job.get('title', 'Untitled')}\n"
                content += f"- **Company**: {job.get('company')}\n"
                content += f"- **Location**: {job.get('location')}\n"
                content += f"- **Description**: {job.get('description')}\n"
                content += f"- **Employment Type**: {job.get('employment_type')}\n"
                content += f"- **Apply**: [Link]({job.get('apply_link')})\n"
                content += f"- **Salary**: {job.get('salary')}\n\n"

        except Exception:
            continue

    if content.strip() == "# Saved Jobs":
        return "# No saved jobs found."
        
    return content

@mcp.resource("resume://default")
def candidate_resume() -> str:
    
    """
    Extract text from resume.pdf and return as markdown.
    """
    
    try:
        reader = PdfReader(str(RESUME_PATH))
        
        text = "\n\n".join(page.extract_text()
                           for page in reader.pages if page.extract_text())
        
        return f"# Resume Content\n\n{text.strip() or 'No readable content.'}"
    
    except Exception as e:
        return f"Error reading resume: {e}"
        
# Run the server
if __name__ == "__main__":
    mcp.run()
    # mcp.run(transport="sse", host="127.0.0.1", port=8000)