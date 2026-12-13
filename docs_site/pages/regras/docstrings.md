# Docstrings

Todo item público (módulo, classe, função, método, propriedade) tem docstring. Decisão: [ADR 0008](../decisoes/0008-docstrings-pt-br.md).

Inspirado na documentação da Apple: **resumo de uma linha que diz o que a coisa é/faz**, discussão
curta só quando acrescenta algo, exemplo só nos tipos principais. PEP 257 na forma; texto em pt-BR,
identificadores em inglês.

## Regras

1. **Resumo** (obrigatório): uma linha, termina em ponto, descreve o que é — não repete o nome nem a
   assinatura. Classe/dataclass/enum → substantivo ("Botão de comando com…"); função/método → verbo
   ("Aplica o estado…"); propriedade → o que ela representa ("Ação que fechou o diálogo…").
2. **Discussão** (opcional, após linha em branco): quando usar, como se relaciona com outros tipos,
   comportamento não óbvio (estado que bloqueia clique, Enter que aciona `Cancelar`). Se não há nada
   disso, não existe.
3. **Exemplo** (só tipos principais — componentes e tokens de entrada): bloco ```` ```python ```` curto,
   que mostra o uso típico. Markdown cercado, não doctest: os exemplos dependem de `QApplication`.
4. **Parâmetros do construtor vão na docstring da classe, na seção `Args:`**, depois da discussão e
   antes do exemplo. É dela que o gerador de documentação tira a descrição de cada um. Entram só os que
   não são óbvios: `title`, `label` e `placeholder` ficam sem texto, e o que já tem propriedade com
   docstring não se repete. `__init__` não leva docstring (D107 ignorado).
5. **Em funções, `Args:`/`Returns:`/`Raises:`** só quando a prosa não dá conta (vários parâmetros não
   óbvios, exceção que o chamador deve tratar). Palavras-chave **em inglês**: são as que IDE,
   Sphinx/napoleon e mkdocstrings reconhecem; o conteúdo segue em pt-BR.

    **Todo componente tem as seções `Quando usar:`, `Quando evitar:` e `Acessibilidade:`**, com itens em
    `- `, antes de `Args:`, e um exemplo em `python`. O site de documentação lê dali, e a CI falha sem elas.
    Em `Quando evitar:`, diga o que usar no lugar; em `Acessibilidade:`, só o que foi testado.
6. **Módulo e pacote**: uma linha dizendo o que reúnem (D100/D104). Módulo `_privado` também leva,
   por consistência — o ruff não exige.
7. **Tipo público definido em módulo `_privado`** (ex.: `DSPalette` em `_palette.py`, reexportado em
   `tokens`) é documentado como público. O ruff não o enxerga (trata como privado) — vale pela revisão.
8. **Membros de enum e campos de dataclass**: sem docstring; o significado vai na docstring do tipo,
   e só para os não óbvios (o ruff não verifica esses itens).
9. **Override de método Qt** (`paintEvent`, `sizeHint`, `event`, `reject`…): marcar com
   `@typing.override` (Python ≥ 3.12; o pacote exige 3.13). O ruff isenta de D102 todo método com
   `@override` — confirmado na 0.17.7. Se o override muda o contrato (ex.: `DSDialog.exec` devolve a
   ação), ganha docstring mesmo assim.
10. **Comentário ≠ docstring**: o porquê de implementação continua em comentário (`#`) no corpo.

## Configuração do ruff

Configuração que o repositório usa (`pyproject.toml`): `extend-select = ["D"]`, D105 e D107 ignoradas, `convention = "google"` e testes fora da checagem.

`convention = "google"`: já desliga as regras que conflitam entre si e com a forma acima
(D203/D213, D401 "modo imperativo" — inútil em pt-BR —, D407 etc.) e só valida `Args:` quando a
seção existe (D417).

```toml
[tool.ruff.lint]
extend-select = ["D"]
# D105 (dunder) e D107 (__init__): parâmetros ficam na docstring da classe
extend-ignore = ["D105", "D107"]

[tool.ruff.lint.pydocstyle]
convention = "google"

[tool.ruff.lint.per-file-ignores]
"__init__.py" = ["F401"]
"tests/**" = ["D"]
"src/mc_designsystem/tokens/_palette.py" = ["RUF009"]
```

Pesquisa: `ignore-decorators` isentaria qualquer decorador listado, mas `@override` já é isento
nativamente — não precisa. `property-decorators` só serve para decoradores de propriedade próprios
(não temos); propriedades exigem docstring (D102). `ignore-var-parameters` só afeta D417 (`*args`/
`**kwargs`) — irrelevante sem seções `Args:` obrigatórias.

## Faça / não faça

```python
# Não: repete o nome            # Faça: diz o que é e o não óbvio
class DSButtonState(Enum):      class DSButtonState(Enum):
    """Estados do botão."""         """Estado do botão, aplicado com `DSButton.update_state`.

                                    `LOADING` troca o texto por uma animação e ignora cliques.
                                    """
```

```python
# Não: Args óbvios                       # Faça: uma linha basta
def set_action(self, callback):          def set_action(self, callback):
    """Define a ação.                        """Conecta `callback` ao clique."""

    Args:
        callback: a função de callback.
    """
```

```python
# Não: docstring no override Qt          # Faça: marca o override
def paintEvent(self, event):             @override
    """Desenha o botão."""               def paintEvent(self, event):
```
