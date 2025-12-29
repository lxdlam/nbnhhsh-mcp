from collections.abc import Iterable

import httpx
from cachetools import TTLCache

word_cache = TTLCache(maxsize=102400, ttl=3600)


def guess_with_cache(words: Iterable[str]) -> dict[str, list[str]]:
    result = {}

    unseen = []
    for word in words:
        if word in word_cache:
            result[word] = word_cache[word]
            continue

        unseen.append(word)

    if unseen:
        response = httpx.post(
            "https://lab.magiconch.com/api/nbnhhsh/guess",
            json={"text": ",".join(unseen)},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()

        for item in data:
            word = item["name"]
            meanings = item.get("trans", [])
            result[word] = meanings
            word_cache[word] = meanings

    return result
