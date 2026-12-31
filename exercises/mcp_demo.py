
import sys
from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("Glowminds MCP Server")


# Tool 1: Calculator
@mcp.tool()
def calculator(a: float, b: float, operation: str) -> str:
    """Perform basic mathematical calculations."""

    if operation == "add":
        return str(a + b)
    elif operation == "subtract":
        return str(a - b)
    elif operation == "multiply":
        return str(a * b)
    elif operation == "divide":
        if b == 0:
            return "Cannot divide by zero"
        return str(a / b)

    return "Invalid operation"


# Tool 2: AI Knowledge Search
@mcp.tool()
def knowledge_search(topic: str) -> str:
    """Search basic AI knowledge."""

    knowledge = {
        "artificial intelligence":
            "AI enables machines to perform tasks requiring human intelligence.",

        "machine learning":
            "ML allows computers to learn patterns from data.",

        "deep learning":
            "Deep Learning uses multi-layered neural networks.",

        "rag":
            "RAG retrieves relevant documents and generates answers using context."
    }

    return knowledge.get(
        topic.lower(),
        "No matching information found."
    )


# Start MCP server
if __name__ == "__main__":
    print("Starting Glowminds MCP Server...", file=sys.stderr)
    mcp.run(transport="stdio")
