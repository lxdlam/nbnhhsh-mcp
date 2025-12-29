from typing import Annotated

from fastmcp import FastMCP
from pydantic import Field

from client import guess_with_cache

INSTRUCTIONS = """
A translation service for Chinese internet slang and pinyin abbreviations.

## Purpose
This server translates Chinese internet abbreviations and slang (often pinyin-based) 
into their full Chinese meanings. It's designed for understanding informal Chinese 
online communication.

## When to Use
- User encounters unknown Chinese abbreviations or slang (e.g., "nbnhhsh", "bbl", "yyds")
- User asks about the meaning of letter combinations in Chinese internet context
- User needs to decode pinyin-based abbreviations

## Available Tool
- `guess`: Translates abbreviations to possible Chinese meanings

## Examples
| Abbreviation | Possible Meanings |
|--------------|-------------------|
| nbnhhsh      | 能不能好好说话 (Can you speak properly?) |
| bbl          | 求求了 (Please I beg you) |
| yyds         | 永远的神 (Forever the god / GOAT) |
| xswl         | 笑死我了 (Laughing to death) |
"""


mcp = FastMCP(
    "nbnhhsh (能不能好好说话 / Can You Say It Clearly?) MCP Server",
    instructions=INSTRUCTIONS,
)


@mcp.tool
def guess(
    words: Annotated[
        list[str],
        Field(
            description="A list of Chinese internet slang or pinyin abbreviations to translate. "
            "Each word should be a single abbreviation (e.g., ['nbnhhsh', 'yyds', 'xswl'])."
        ),
    ],
) -> dict[str, list[str]]:
    """Translate Chinese internet slang and pinyin abbreviations to possible standard Chinese meanings.

    Takes a list of abbreviations commonly used in Chinese online communication and returns
    their possible full Chinese translations. These abbreviations are typically formed from
    the first letters of pinyin syllables.

    Args:
        words: A list of abbreviations to translate. Whitespace is automatically trimmed,
               and empty strings are filtered out.

    Returns:
        A dictionary mapping each input abbreviation to a list of possible Chinese meanings.
        If an abbreviation has no known translation, it maps to an empty list.

    Examples:
        >>> guess(["nbnhhsh"])
        {"nbnhhsh": ["能不能好好说话"]}

        >>> guess(["yyds", "xswl"])
        {"yyds": ["永远的神"], "xswl": ["笑死我了"]}

        >>> guess(["unknown"])
        {"unknown": []}
    """
    return guess_with_cache({word.strip() for word in words if word.strip()})


if __name__ == "__main__":
    mcp.run()
