# MC-DesignSystem — instruções para IA

Design system da Maria Cacau como pacote Python (`mc-designsystem` no PyPI, import `mc_designsystem`).

- **Como contribuir** (branches, PR, CI, testes, release): [CONTRIBUTING.md](CONTRIBUTING.md)
- **Regras de código:** [`docs_site/pages/regras/`](docs_site/pages/regras/)
- **Decisões:** [`docs_site/pages/decisoes/`](docs_site/pages/decisoes/index.md) — não reabrir decisão registrada sem motivo novo.

## Regras específicas da IA

- **Autoria:** trabalho 100% IA sai como `kings-agent[bot]` (`GH_TOKEN="$(kings agent-token Maria-Cacau)"`); se o dono participou, usa a conta dele.
- **Um git worktree por branch**; testes rodam com `PYTHONPATH=src`.
- **Divisão de modelos:** decisão e revisão no Opus, código no Sonnet, conferência de formato no Haiku.
- **Revisão cega** por um agente sem contexto antes de abrir o PR.
