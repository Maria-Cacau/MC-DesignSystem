"""Scenarios of docs_site/docstring.py:

- A full docstring is split into every part
- Text after a section goes back to the discussion
- A missing part comes empty
- A wrapped argument becomes one line
"""

from docs_site.docstring import parse

FULL = """Etiqueta com texto.

    Primeira discussão.

    Quando usar:
        - Para um estado.

    Quando evitar:
        - Para uma mensagem: use outro.

    Acessibilidade:
        - O texto diz o estado.

    Args:
        border: Liga a borda, em
            qualquer variante.
        size: Tamanho.

    ```python
    badge = DSBadge("Pago")
    ```

    Última discussão.
    """


class TestParse:
    def test_a_full_docstring_is_split_into_every_part(self):
        # When
        doc = parse(FULL)
        # Then
        assert doc.summary == "Etiqueta com texto."
        assert doc.use == "- Para um estado."
        assert doc.avoid == "- Para uma mensagem: use outro."
        assert doc.accessibility == "- O texto diz o estado."
        assert doc.example == 'badge = DSBadge("Pago")'

    def test_text_after_a_section_goes_back_to_the_discussion(self):
        # When
        discussion = parse(FULL).discussion
        # Then
        assert discussion.startswith("Primeira discussão.")
        assert discussion.endswith("Última discussão.")
        assert "Args" not in discussion

    def test_a_missing_part_comes_empty(self):
        # When
        doc = parse("Só o resumo.")
        # Then
        assert doc.summary == "Só o resumo."
        assert (doc.discussion, doc.example, doc.use) == ("", "", "")
        assert doc.arguments == {}

    def test_a_wrapped_argument_becomes_one_line(self):
        # When / Then
        assert parse(FULL).arguments == {
            "border": "Liga a borda, em qualquer variante.",
            "size": "Tamanho.",
        }
