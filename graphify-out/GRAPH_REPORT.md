# Graph Report - ds  (2026-12-12)

## Corpus Check
- 35 files · ~1,804 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 4, .typed 1)

## Summary
- 205 nodes · 284 edges · 16 communities (11 shown, 5 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 11 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `33e8db04`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pyqt6_qtwidgets
- DSChart
- release-type
- components/__init__.py
- pre-merge.yml
- DSLoadingHandler
- ci.yml
- publish
- DSButton
- policies
- workflow-audit.yml
- pull_request_template.md
- test_import.py
- MC-DesignSystem
- mc-designsystem

## God Nodes (most connected - your core abstractions)
1. `DSChart` - 17 edges
2. `DSButton` - 11 edges
3. `DSLoadingHandler` - 10 edges
4. `DSDialog` - 9 edges
5. `test_simple_components()` - 9 edges
6. `DSChartType` - 8 edges
7. `publish` - 7 edges
8. `DSButtonState` - 7 edges
9. `DSTextView` - 7 edges
10. `DSComboBox` - 6 edges

## Surprising Connections (you probably didn't know these)
- `test_chart()` --calls--> `DSChart`  [INFERRED]
  tests/test_components.py → src/mc_designsystem/components/chart/chart_widget.py
- `test_simple_components()` --calls--> `DSDialog`  [INFERRED]
  tests/test_components.py → src/mc_designsystem/components/alerts/dialog.py
- `test_simple_components()` --calls--> `DSButton`  [INFERRED]
  tests/test_components.py → src/mc_designsystem/components/buttons/button.py
- `test_simple_components()` --calls--> `DSLabel`  [INFERRED]
  tests/test_components.py → src/mc_designsystem/components/label/label.py
- `test_simple_components()` --calls--> `DSComboBox`  [INFERRED]
  tests/test_components.py → src/mc_designsystem/components/combo_box/combo_box.py

## Import Cycles
- None detected.

## Communities (16 total, 5 thin omitted)

### Community 0 - "pyqt6_qtwidgets"
Cohesion: 0.09
Nodes (7): DSComboBox, DSGroupBox, DSDateInput, DSTextInput, DSTextView, test_chart(), test_simple_components()

### Community 1 - "DSChart"
Cohesion: 0.15
Nodes (3): DSChartType, DSChart, _short_label()

### Community 2 - "release-type"
Cohesion: 0.10
Nodes (20): release-type, jobs, release, name, on, push, workflow_dispatch, permissions (+12 more)

### Community 3 - "components/__init__.py"
Cohesion: 0.19
Nodes (4): DSDialog, DSDialogIcon, DSDialogModel, asset()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "publish"
Cohesion: 0.15
Nodes (13): publish, id-token, environment, if, needs, permissions, runs-on, steps (+5 more)

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 91 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSChart` connect `DSChart` to `pyqt6_qtwidgets`, `components/__init__.py`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `DSChart` (e.g. with `DSChartType` and `test_chart()`) actually correct?**
  _`DSChart` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `pyqt6_qtwidgets` be split into smaller, more focused modules?**
  _Cohesion score 0.09247311827956989 - nodes in this community are weakly interconnected._
- **Why does `DSButton` connect `DSButton` to `pyqt6_qtwidgets`, `components/__init__.py`, `DSLoadingHandler`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `DSButton` (e.g. with `DSButtonState` and `test_simple_components()`) actually correct?**
  _`DSButton` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `release-type` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._