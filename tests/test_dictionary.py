"""Unit tests for services/dictionary.py with mocked HTTP responses."""

from aioresponses import aioresponses

from services.dictionary import _FREEDICT_URL, _LINGVA_URL, lookup

WORD = "hello"
LINGVA_URL = _LINGVA_URL.format(word=WORD)
FREEDICT_URL = _FREEDICT_URL.format(word=WORD)

_FREEDICT_PAYLOAD = [
    {
        "meanings": [
            {
                "definitions": [
                    {"definition": "A greeting.", "example": "Hello, how are you?"}
                ]
            }
        ]
    }
]


class TestLookupSuccess:
    async def test_returns_translation_and_example(self):
        with aioresponses() as m:
            m.get(LINGVA_URL, payload={"translation": "Привет"})
            m.get(FREEDICT_URL, payload=_FREEDICT_PAYLOAD)
            translation, example = await lookup(WORD)
        assert translation == "привет"
        assert example == "Hello, how are you?"

    async def test_translation_is_lowercased(self):
        with aioresponses() as m:
            m.get(LINGVA_URL, payload={"translation": "ПРИВЕТ"})
            m.get(FREEDICT_URL, status=404)
            translation, _ = await lookup(WORD)
        assert translation == "привет"

    async def test_example_comes_from_first_definition_with_one(self):
        payload = [
            {
                "meanings": [
                    {
                        "definitions": [
                            {"definition": "No example here."},
                            {"definition": "Second def.", "example": "Second example."},
                        ]
                    }
                ]
            }
        ]
        with aioresponses() as m:
            m.get(LINGVA_URL, status=404)
            m.get(FREEDICT_URL, payload=payload)
            _, example = await lookup(WORD)
        assert example == "Second example."


class TestLookupPartialFailure:
    async def test_translation_404_returns_none(self):
        with aioresponses() as m:
            m.get(LINGVA_URL, status=404)
            m.get(FREEDICT_URL, payload=_FREEDICT_PAYLOAD)
            translation, example = await lookup(WORD)
        assert translation is None
        assert example is not None

    async def test_example_500_returns_none(self):
        with aioresponses() as m:
            m.get(LINGVA_URL, payload={"translation": "Привет"})
            m.get(FREEDICT_URL, status=500)
            translation, example = await lookup(WORD)
        assert translation == "привет"
        assert example is None

    async def test_translation_same_as_source_word_is_discarded(self):
        with aioresponses() as m:
            m.get(LINGVA_URL, payload={"translation": "hello"})
            m.get(FREEDICT_URL, status=404)
            translation, _ = await lookup(WORD)
        assert translation is None

    async def test_translation_same_as_source_word_case_insensitive(self):
        with aioresponses() as m:
            m.get(LINGVA_URL, payload={"translation": "HELLO"})
            m.get(FREEDICT_URL, status=404)
            translation, _ = await lookup(WORD)
        assert translation is None

    async def test_example_not_present_in_definitions(self):
        payload = [{"meanings": [{"definitions": [{"definition": "A greeting."}]}]}]
        with aioresponses() as m:
            m.get(LINGVA_URL, status=404)
            m.get(FREEDICT_URL, payload=payload)
            _, example = await lookup(WORD)
        assert example is None

    async def test_freedict_returns_non_list(self):
        with aioresponses() as m:
            m.get(LINGVA_URL, status=404)
            m.get(FREEDICT_URL, payload={"error": "Not found"})
            _, example = await lookup(WORD)
        assert example is None


class TestLookupTotalFailure:
    async def test_both_fail_returns_none_none(self):
        with aioresponses() as m:
            m.get(LINGVA_URL, status=500)
            m.get(FREEDICT_URL, status=500)
            translation, example = await lookup(WORD)
        assert translation is None
        assert example is None

    async def test_network_error_is_swallowed(self):
        from aiohttp import ClientConnectionError

        with aioresponses() as m:
            m.get(LINGVA_URL, exception=ClientConnectionError())
            m.get(FREEDICT_URL, exception=ClientConnectionError())
            translation, example = await lookup(WORD)
        assert translation is None
        assert example is None
