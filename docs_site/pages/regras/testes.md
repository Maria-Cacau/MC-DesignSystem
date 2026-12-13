# Testes

Decisão: [ADR 0007](../decisoes/0007-testes-pytest-qt.md). Como rodar: [CONTRIBUTING.md](https://github.com/Maria-Cacau/MC-DesignSystem/blob/main/CONTRIBUTING.md#testes-locais).

## Unitários

- **pytest + pytest-qt** (exceção ao `unittest`, aceita por causa do `qtbot`).
- `tests/` espelha `src/`; **um arquivo por classe**: `test_<classe_sem_DS>.py` (ex.: `DSButton` → `test_button.py`).
- Classes `Test<Classe>` ou `Test<Classe><Fluxo>`.
- `# Given` / `# When` / `# Then` em todo teste.
- A docstring do módulo traz o mapa de cenários.
- **Dublês** em `tests/mocks/`, públicos e sem duplicata:
    - **Spy** herda do tipo real e substitui o que precisa observar;
    - **Mock** é um objeto novo.
- Utilitários em `tests/support/`.
- **Teste falhou → corrige-se a aplicação**, não o teste; o bug vai na seção "Bugs found" do PR.

## Snapshot

- Stories em `tests/stories/`, espelhando `components/`, num **registro único** (`tests/stories/registry.py`), que também alimenta este site.
- Imagens em `tests/snapshots/<componente>/<variante>-<estado>.png`.
- Geradas e comparadas **só no runner Windows** ([ADR 0004](../decisoes/0004-snapshots-so-no-windows.md)). Fluxo no PR: [CONTRIBUTING.md](https://github.com/Maria-Cacau/MC-DesignSystem/blob/main/CONTRIBUTING.md#snapshots-no-pr).
- Estado sem visual ainda fica registrado como pendência.
- Meta-testes garantem a cobertura (story para cada componente, ids válidos).
