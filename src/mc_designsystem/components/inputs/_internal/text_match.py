"""Comparação de texto da busca, sem diferenciar maiúsculas nem acentos."""

import unicodedata


def fold(text: str) -> str:
    """Texto em minúsculas e sem acentos, para comparar; pode ter outro tamanho."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(
        char for char in decomposed if not unicodedata.combining(char)
    ).casefold()


def find_match(text: str, term: str) -> tuple[int, int]:
    """Início e fim, em `text`, do trecho que casa com `term`; iguais quando nada casa."""
    needle = fold(term)
    if not needle:
        return 0, 0
    # Uma letra pode virar nenhuma ou várias ao comparar: guarda de qual cada uma veio.
    folded = [
        (char, index) for index, letter in enumerate(text) for char in fold(letter)
    ]
    start = "".join(char for char, _ in folded).find(needle)
    if start < 0:
        return 0, 0
    end = folded[start + len(needle) - 1][1] + 1
    while end < len(text) and unicodedata.combining(text[end]):
        end += 1
    return folded[start][1], end
