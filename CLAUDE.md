# MC-DesignSystem — instruções pra IA

- **O que é:** o design system da Maria Cacau como pacote Python (`mc-designsystem` no PyPI, import `mc_designsystem`), consumido pelo Maria-Cacau-App com a versão travada.
- **Plano:** card KTK-169 no [Kings] Board (Notion) → "Plano técnico — MC-DesignSystem (aprovado)".

## Regras

- Código, comentários, docstrings e README em **inglês**; PR na língua dos PRs da Maria Cacau (skill `git-flow`).
- Layout `src/mc_designsystem/`, `pyproject.toml` com hatchling + hatch-vcs: **a versão vem da tag** (`x.y.z`, sem prefixo) — nada de versão escrita em arquivo.
- Testes unitários em `tests/` (pytest; `pytest-qt` offscreen pros componentes).

## Git e entrega

- Trunk-based: branch curta a partir da `main`, **squash** com o título do PR.
- Título: `[KTK-n][MAJOR|MINOR|PATCH|NONE] Tipo - Área: texto` (ou label `no-version`); o `pre-merge` checa título e evidência.
- PR aberto pelo **Kings Agent** (`GH_TOKEN="$(kings agent-token)"`), sempre em draft até estar pronto; o Gui aprova (CODEOWNERS) e mergeia.
- **Nunca mergear com check vermelho ou pendente.**
- **Wiki junto com o PR:** mudança na wiki vai na branch `pr-<número do PR>` da wiki (`<repo>.wiki.git`), nunca direto na `master`; o `wiki-sync` publica e apaga a branch quando o PR é mergeado.
- Release no push da `main`: tag + GitHub Release + pacote; o job `publish` do `release.yml` publica no PyPI por trusted publishing (environment `pypi`, só a `main`).
