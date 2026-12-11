# MC-DesignSystem

Design system of the Maria Cacau app: PyQt components published as the Python package
[`mc-designsystem`](https://pypi.org/project/mc-designsystem/).

> Being set up. The code moves here from `Maria-Cacau-App` (`maria_cacau/design_system`) in the
> first release, `1.0.0`.

## Install

```bash
pip install mc-designsystem==1.0.0
```

```python
from mc_designsystem.components import DSButton, DSLabel
```

The app pins the exact version and updates it by hand.

## Development

Trunk-based: short branches from `main`, squash merge with the PR title. The title carries the release
type and drives the version: `[KTK-1][MINOR] Feature - Design System: text`
(`MAJOR | MINOR | PATCH | NONE`, or the `no-version` label). Every PR links its evidence.
CI and release come from [Maria-Cacau-Actions](https://github.com/Maria-Cacau/Maria-Cacau-Actions)
(section "Módulos Python").
