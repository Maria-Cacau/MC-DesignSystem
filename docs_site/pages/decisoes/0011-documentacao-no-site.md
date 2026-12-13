# 0011 · Documentação num site gerado do código

- **Data:** 2026-12-13
- **Status:** aceita

## Contexto

Para saber o que o design system tem e como usar, era preciso ler o código. As regras e as decisões ficavam numa wiki à parte, que não era revisada junto com ele.

## Decisão

O site nasce do código a cada versão: docstrings, stories, imagens aprovadas e tokens. Quando usar, quando evitar e acessibilidade ficam na docstring do componente. As regras e as decisões são páginas Markdown do repositório, em `docs_site/pages/`. A wiki deixa de existir.

O motor é o Zensical, com as imagens e as tabelas geradas por um script nosso, para não depender dele. Nenhum HTML entra no repositório.

## Consequências

- Cada informação tem uma casa só e é revisada no PR que a muda.
- Componente novo sem documentação falha na CI.
- Mexer no componente dentro da página não é possível: PyQt não roda no navegador.
