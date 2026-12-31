# Como contribuir

Guia de contribuição do `mc-designsystem`. As regras de código ficam no [style guide](https://github.com/Maria-Cacau/MC-DesignSystem/wiki/Home); o porquê de cada decisão, nas [decisões](https://github.com/Maria-Cacau/MC-DesignSystem/wiki/Decisões).

## O que é obrigatório em todo PR

Todo PR que muda código precisa ter, sem exceção:

- **Testes unitários** do que foi criado ou alterado, no [padrão de testes](https://github.com/Maria-Cacau/MC-DesignSystem/wiki/Testes)
- **Testes de UI (snapshot)**: componente novo ou com visual alterado ganha ou atualiza as stories, e o job de snapshot fica verde
- **As regras do [style guide](https://github.com/Maria-Cacau/MC-DesignSystem/wiki/Home)**: arquitetura, componentes, docstrings e testes
- **Todos os checks verdes**: nenhum PR entra com check vermelho ou pendente

PRs só de documentação ou de CI ficam isentos dos testes, mas não das regras do style guide. O resto deste guia detalha cada etapa.

## Branches

| Branch | Uso | Base |
|---|---|---|
| `main` | O que está publicado | — |
| `epic/<nome>` | Trabalho de uma versão MAJOR | `main` |
| `feature/<nome>`, `fix/<nome>`, `docs/<nome>`, `ci/<nome>` | Uma unidade de trabalho | A épica, se o trabalho pertence a ela; senão a `main` |

- PR para uma **épica** entra com **merge commit** (o histórico da épica fica preservado).
- PR para a **`main`** entra só com **squash**: um commit por PR, com o título do PR.

Detalhes em [ADR 0010](https://github.com/Maria-Cacau/MC-DesignSystem/wiki/ADR-0010-Fluxo-de-branches).

Quando os testes novos tomam boa parte do diff, a entrega vira dois PRs em pilha (demanda e testes), no [padrão da organização](https://github.com/Maria-Cacau/.github/blob/main/.github/CONTRIBUTING.md#pull-requests-em-pilha).

## Pull request

**Título:** `[KTK-n][MAJOR|MINOR|PATCH|NONE] Tipo: texto`, curto e sem a área (o repo já é o design system), como `[KTK-239][MINOR] Feature: DSProgressBar` — ou a label `no-version` quando o PR não gera versão. O job `Verify` do `pr` valida o título.

**Corpo:** segue o [template](.github/pull_request_template.md) e cita o card do Notion (KTK) em **Infos**. Seções:

1. **Infos** — card KTK com link
2. **Overview** — o que muda e por quê
3. **Como funciona** — exemplo de código do uso
4. **Ajustes feitos**
5. **Bugs found** — só quando houver (bug achado por teste e corrigido na aplicação)
6. **Evidências**

**Evidência:** uma página na base **[Kings] Evidências** (EVD) do Notion, ligada ao card e ao PR, aprovada pelo dono. PR de CI ou Docs usa a label `no-evidence` — e só eles.

**Aprovação e merge:** o dono aprova ([CODEOWNERS](.github/CODEOWNERS)). Um PR pronto para review roda um workflow
só, o `pr` (em rascunho nada roda; passar para pronto inicia a execução), e o `Result` é o único check obrigatório:

| Job | O que faz |
|---|---|
| `Verify` | Título, dependência de pré-release e auditoria dos workflows |
| `Lint` | `ruff check`, `ruff format --check` e `pylint` (código repetido, código inalcançável, nome que repete o de fora); bloqueia o `Tests` |
| `Tests` | `pytest` e build do pacote |
| `Snapshot` | Compara os snapshots dos componentes |
| `Site` | Monta o site de documentação, sem publicar, para revisão |
| `Evidence` | Evidência aprovada, ou a label `no-evidence` |
| `Result` | Verde só se os jobs acima passaram |
| `Self-update` | Depois do `Result`, mergeia sozinho um PR do Kings Agent que só mexe em `.github/` e não pede release; não é obrigatório |
| `actions-flow-diff` | Comenta no PR o desenho dos workflows que ele muda; não é obrigatório |

Fora do `pr`, o `recheck` (nunca obrigatório) reexecuta só o título ou a evidência quando uma edição do PR muda o veredito, e o `pre-merge` reexecuta a `Evidence` dos PRs abertos quando o Notion avisa que uma EVD mudou.

**Nunca mergear com check vermelho ou pendente.**

**Wiki junto com o PR:** mudança na wiki vai na branch `pr-<número do PR>` da wiki (`MC-DesignSystem.wiki.git`), nunca direto na `master`; o `wiki-sync` publica e apaga a branch quando o PR é mergeado.

## Testes locais

```bash
pip install -e ".[test]"
QT_QPA_PLATFORM=offscreen pytest
```

- Os testes de snapshot **pulam fora do Windows**. Para uma prévia local: `MC_SNAPSHOT_ANY_OS=1` (a imagem pode diferir da do runner — não serve de baseline).
- Convenções de teste: [página de testes](https://github.com/Maria-Cacau/MC-DesignSystem/wiki/Testes).

## Snapshots no PR

1. O job `Snapshot` roda no runner Windows e compara cada story com sua imagem.
2. **Imagem nova** (story sem baseline): gerada e commitada pelo bot na branch do PR.
3. **Imagem alterada**: aparece no comentário fixo do bot; o dono marca "Aceitar" no comentário.
4. Para regerar uma imagem, apague o arquivo dela na branch do PR: o bot cria de novo.

## Site de documentação

```bash
pip install -e ".[docs]"
QT_QPA_PLATFORM=offscreen python -m docs_site   # gera em build/docs-site/site
```

- As páginas saem do código: docstrings, stories, imagens aprovadas e tokens. Nada gerado entra no repositório.
- As regras e as decisões vêm da [wiki](https://github.com/Maria-Cacau/MC-DesignSystem/wiki), baixada na montagem. O `_Sidebar.md` dela é o índice do site: define as abas, a ordem e os nomes. Página fora dele não vai para o site. `DOCS_WIKI=<pasta>` usa uma cópia local.
- Página da wiki precisa de um parágrafo logo abaixo do título: a primeira frase dele descreve a página no `llms.txt`, e sem ele a montagem falha.
- O site também sai em texto para quem lê com uma IA ([llms.txt](https://llmstxt.org)): `llms.txt`, `llms-full.txt` e uma cópia em Markdown de cada página.
- Estado que se mexe (carregando, piscando, deslizando) é uma `DSMotionStory` na lista `MOTION` do módulo da story. O site grava a animação; ela não tem imagem aprovada.
- O código de cada variação sai do que a story chama para montá-la, e um teste confere que ele desenha a mesma imagem. Por isso, monte na própria story (dentro de `build`) o que deve aparecer no código.
- Componente novo: as seções de uso na docstring, uma story e uma linha em `docs_site/catalog.py` (nome e grupo). A CI cobra as três.

## Versões e release

- A versão vem da **tag git** (hatch-vcs) — nada de versão escrita em arquivo.
- **Release** no push da `main`: tag, GitHub Release e publicação no PyPI.
- O [site](https://maria-cacau.github.io/MC-DesignSystem/) é publicado depois da release, montado a partir da tag. Mudança só na wiki aparece na versão seguinte.
- **Site por versão:** cada release guarda o próprio site no arquivo `site.zip`, e o publicado mostra as 5 versões mais novas (2.1, 2.2...), cada uma com a última correção. Para mudar esse número, crie a variável `SITE_VERSIONS` no repositório; para manter no ar uma versão mais antiga, `SITE_PINNED_VERSIONS` (ex.: `2.2`). Depois rode o workflow [`site-publish`](.github/workflows/site-publish.yml), que também refaz o site de uma release que já saiu.
- **Versões de desenvolvimento** (PEP 440, `X.Y.Z.devN`) saem pelo workflow `dev-release`.

## Estilo

- `ruff format` e `ruff check`, na versão usada pela CI. As regras e as exceções, cada uma com o motivo, estão no `ruff.toml`; o `pylintrc.toml` tem as três regras do pylint. Exceção nova entra o mais estreita possível (`# noqa: REGRA  # motivo` na linha) e só com motivo.
- Docstring obrigatória em todo item público — padrão em [página de docstrings](https://github.com/Maria-Cacau/MC-DesignSystem/wiki/Docstrings).
