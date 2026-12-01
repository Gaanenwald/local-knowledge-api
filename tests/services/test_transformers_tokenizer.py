import pytest

from services.transformers_tokenizer import TransformersTokenizer


@pytest.fixture(scope="module")
def tokenizer():
    return TransformersTokenizer(model_name="BAAI/bge-m3")


@pytest.mark.parametrize(
    "text",
    [
        "Привет, мир! Hello, world!",
        "Текст с несколькими\nпереносами строк.",
        "   ",
        "",
    ],
)
def test_encode_with_offsets(tokenizer, text):
    token_ids, offsets = tokenizer.encode_with_offsets(text)

    # Количество токенов должно совпадать с количеством offsets.
    assert len(token_ids) == len(offsets)

    # Все offsets должны находиться в пределах исходной строки.
    assert all(
        0 <= start <= end <= len(text)
        for start, end in offsets
    )

    # Для пустого текста ожидаем пустые результаты.
    if not text:
        assert token_ids == []
        assert offsets == []


def test_encode_with_offsets_matches_encode(tokenizer):
    text = "Проверяем соответствие токенов и offsets."

    token_ids, _ = tokenizer.encode_with_offsets(text)

    assert token_ids == tokenizer.encode(text)
