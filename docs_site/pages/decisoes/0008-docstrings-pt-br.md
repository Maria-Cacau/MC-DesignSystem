# 0008 · Docstrings em pt-BR, inspiradas na Apple

- **Data:** 2026-12-12
- **Status:** aceita

## Contexto

O pacote é público e precisa de API documentada; o time lê em português.

## Decisão

Docstrings em pt-BR (identificadores em inglês), no estilo da documentação da Apple — resumo de uma linha, discussão curta, exemplo só nos tipos principais — e PEP 257 na forma. Padrão em [Docstrings](../regras/docstrings.md).

## Consequências

- Docstring obrigatória em todo item público.
- Seções `Args:`/`Returns:`/`Raises:` só quando a prosa não dá conta, com palavras-chave em inglês.
  **Atualização (13/12/2026):** os parâmetros não óbvios do construtor vão sempre em `Args:`, na docstring
  da classe, porque o gerador de documentação lê a descrição dali.
