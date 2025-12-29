from fastmcp import FastMCP

from client import guess_with_cache

mcp = FastMCP(
    "能不能好好说话(nbnhhsh, Can You Say It Clearly?) MCP Server",
    instructions="""
              This server provides several tools to help users translate internet slang and abbreviations into possible standard Chinese.
              For example, nbnhhsh means "能不能好好说话" (Can You Say It Clearly?), and bbl can be translated to "求求了".
              If you're encountering an unknown slang or abbreviation, you can use the 'guess_words' or 'guess_sentence' tools to get possible meanings.
              """,
)


@mcp.tool
def guess(words: list[str]) -> dict[str, list[str]]:
    """Guess the meanings of a list of internet slang or abbreviations into possible standard Chinese.
    If there are empty meanings, it means no guesses were found."""
    return guess_with_cache({word.strip() for word in words if word.strip()})
