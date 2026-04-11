"""Dictionary API helpers.

- Translation suggestion: MyMemory API (free, no key required for light use)
- Example sentence: Free Dictionary API (dictionaryapi.dev)

All functions return None on any failure so callers can treat suggestions as optional.
"""

from __future__ import annotations

import asyncio
import logging
from typing import Optional, Tuple

import aiohttp

logger = logging.getLogger(__name__)

_MYMEMORY_URL = "https://api.mymemory.translated.net/get"
_FREEDICT_URL = "https://api.dictionaryapi.dev/api/v2/entries/en/{word}"

_TIMEOUT = aiohttp.ClientTimeout(total=5)


async def _fetch_translation(session: aiohttp.ClientSession, word: str) -> Optional[str]:
    try:
        async with session.get(
            _MYMEMORY_URL,
            params={"q": word, "langpair": "en|ru"},
            timeout=_TIMEOUT,
        ) as resp:
            if resp.status != 200:
                return None
            data = await resp.json(content_type=None)
            translation: str = data.get("responseData", {}).get("translatedText", "")
            if translation and translation.upper() != word.upper():
                return translation.lower()
    except Exception as exc:
        logger.debug("Translation lookup failed: %s", exc)
    return None


async def _fetch_example(session: aiohttp.ClientSession, word: str) -> Optional[str]:
    try:
        url = _FREEDICT_URL.format(word=word.lower())
        async with session.get(url, timeout=_TIMEOUT) as resp:
            if resp.status != 200:
                return None
            data = await resp.json(content_type=None)
            if not isinstance(data, list):
                return None
            for entry in data:
                for meaning in entry.get("meanings", []):
                    for definition in meaning.get("definitions", []):
                        ex = definition.get("example")
                        if ex:
                            return ex
    except Exception as exc:
        logger.debug("Example lookup failed: %s", exc)
    return None


async def lookup(word: str) -> Tuple[Optional[str], Optional[str]]:
    """Return (suggested_translation, suggested_example) for an English word.

    Either value may be None if the API call fails or returns nothing useful.
    """
    async with aiohttp.ClientSession() as session:
        translation, example = await asyncio.gather(
            _fetch_translation(session, word),
            _fetch_example(session, word),
        )
    return translation, example
