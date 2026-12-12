# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 195 files · ~46,718 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 2388 nodes · 5221 edges · 140 communities (75 shown, 65 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 386 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d69f4b0e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSDateInput
- test_snapshot_coverage.py
- publish
- components/__init__.py
- pre-merge.yml
- DSLoadingHandler
- ci.yml
- make
- buttons/__init__.py
- policies
- workflow-audit.yml
- pull_request_template.md
- test_package.py
- MC-DesignSystem
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- DSContainer
- DSCheckbox
- pyqt6_qtcore
- components/inputs/date_input.py
- TestMaskHandler
- DSSelectInput
- stories/tables/table.py
- DSPalette
- DSTable
- TestSelectInputSearch
- DSImage
- TestCheckbox
- story.py
- TestSelectable
- TestButton
- _DSNavItemButton
- ds_scrollbar_setup
- DSTabs
- DSOption
- _DSBand
- DSTextInput
- DSTableBadge
- DSInputBase
- DSSelectable
- bump
- SignalRecorderMock
- pyqt6_qtgui
- components/tables/table.py
- DSButton
- DSAreaInput
- make
- test_tabs.py
- DSBadge
- make
- accept
- DSNotice
- DSInputGroup
- LoadingHandlerSpy
- make_notice
- mocks/__init__.py
- .from_pixmap
- DSDot
- DSLabel
- test_image.py
- make
- make
- TestInputMask
- TestSnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSAvatar
- DSAvatarProfile
- DSEmptyState
- snapshot_report.py
- read_asset
- helpers/__init__.py
- DSButtonWidth
- make_profile
- make
- baseline_path
- snapshot
- TestTabsInteraction
- DSStatusType
- DSSidebar
- DSStatusBar
- test_selectable.py
- _DSTableModel
- DSSectionHeader
- .from_icon
- DSImageLabel
- ds_scrollbar_style
- .from_accent
- make_avatar
- make
- select_story_ids
- TestBlinkAnimation
- snapshot.py
- _DSSearchDelegate
- DSNavGroup
- SnapshotReport
- .__init__
- .__init__
- DSTableColumn
- ._refresh_content_widths
- TestStatusType
- make_empty
- MethodSpy
- TestSidebarSelection
- TestPaletteable
- test_colors.py
- TestIcon
- components/cards/stat_card.py
- .dark_brand
- _DSSlot
- TestSidebarItems
- is_running
- TestInputValidator
- DSStory
- stories/avatars/avatar.py
- load_fonts
- TestInputGroupSubmit
- stories/inputs/text_input.py
- _DSCombo
- TestSidebarHeader
- TestTableHighlight
- TestLabelStyle
- TestTypographyToken
- _DSTableView
- test_cell_kind.py
- TestTableColumns
- TestSelectableOnWidgets
- test_text_style.py
- _DSHeader
- initials_from_name
- TestTableDecoration
- test_size_mode.py
- test_icon_size.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 138 edges
2. `qss_color()` - 60 edges
3. `DSImage` - 57 edges
4. `DSSelectInput` - 47 edges
5. `DSSelectorBase` - 46 edges
6. `DSTable` - 42 edges
7. `make()` - 42 edges
8. `DSButton` - 41 edges
9. `DSPaletteable` - 40 edges
10. `DSOption` - 39 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSButton`  [INFERRED]
  tests/components/buttons/test_button.py → src/mc_designsystem/components/buttons/button.py
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSNotice`  [INFERRED]
  tests/components/feedback/test_notice.py → src/mc_designsystem/components/feedback/notice.py
- `build()` --calls--> `DSAreaInput`  [INFERRED]
  tests/components/inputs/test_area_input.py → src/mc_designsystem/components/inputs/area_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py

## Import Cycles
- None detected.

## Communities (140 total, 65 thin omitted)

### Community 0 - "DSDateInput"
Cohesion: 0.05
Nodes (19): _DSDateEdit, DSDateInput, _to_qdate(), make(), build(), TestDateInput, field_box_top(), group() (+11 more)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.13
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "components/__init__.py"
Cohesion: 0.04
Nodes (3): image_widget(), TestSidebarPalette, TestMaskable

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.05
Nodes (13): DSSegmented, click(), focus(), keys(), make(), build(), TestSegmentedIndicator, TestSegmentedKeyboard (+5 more)

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 12 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.15
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 16 - "DSMaskHandler"
Cohesion: 0.07
Nodes (10): DSMaskHandler, DSMaskable, DSComposedSpec, DSCurrencySpec, DSDigitSpec, DSInputMask, _format_currency(), _format_pattern() (+2 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.08
Nodes (12): DSColorTokens, _DSPalette, with_alpha(), DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, _token() (+4 more)

### Community 19 - "DSContainer"
Cohesion: 0.07
Nodes (5): DSStatCard, DSContainer, TestStatCard, TestContainer, _container()

### Community 20 - "DSCheckbox"
Cohesion: 0.08
Nodes (5): DSCheckbox, _DSCheckboxItem, _checkbox(), _disabled(), _horizontal()

### Community 21 - "pyqt6_qtcore"
Cohesion: 0.18
Nodes (5): DSImageable, _calendar_qss(), DSPaletteable, _orientation_style(), qss_color()

### Community 22 - "components/inputs/date_input.py"
Cohesion: 0.12
Nodes (8): DSIconLabel, glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon, DSIconSize, TestIconLabel

### Community 23 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 24 - "DSSelectInput"
Cohesion: 0.10
Nodes (4): DSSelectInput, _disabled(), _error(), _select()

### Community 25 - "stories/tables/table.py"
Cohesion: 0.11
Nodes (7): _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover(), DSPendingStory

### Community 26 - "DSPalette"
Cohesion: 0.09
Nodes (5): DSPalette, TestTablePalette, TestPaletteRole, TestPaletteDefaults, TestPaletteDerived

### Community 27 - "DSTable"
Cohesion: 0.12
Nodes (7): DSTable, _row_height(), _view_qss(), _column_highlight(), _columns(), _row_highlight(), _table()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.10
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (6): box_point(), boxes(), emitted(), group(), label_point(), TestCheckbox

### Community 33 - "TestButton"
Cohesion: 0.14
Nodes (3): make(), build(), TestButton

### Community 35 - "ds_scrollbar_setup"
Cohesion: 0.09
Nodes (7): _DSAreaEdit, ds_scrollbar_setup(), DSScrollBar, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 37 - "DSOption"
Cohesion: 0.10
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 38 - "_DSBand"
Cohesion: 0.11
Nodes (5): _DSBand, _pad_left(), _text_color(), DSPaletteRole, DSTextStyle

### Community 40 - "DSTableBadge"
Cohesion: 0.12
Nodes (9): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableContent, TestTableHeight (+1 more)

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "SignalRecorderMock"
Cohesion: 0.14
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 46 - "components/tables/table.py"
Cohesion: 0.18
Nodes (10): _band_style(), _check_mode(), _header_font(), _header_height(), _line_height(), _text_width(), _wrapped_height(), DSCellKind (+2 more)

### Community 47 - "DSButton"
Cohesion: 0.13
Nodes (4): _blank_icon(), DSButton, _with_trailing_space(), build()

### Community 48 - "DSAreaInput"
Cohesion: 0.16
Nodes (6): _check_mode(), DSAreaInput, DSSizeMode, _area(), _disabled(), _error()

### Community 50 - "test_tabs.py"
Cohesion: 0.15
Nodes (8): emitted(), focusable(), make(), build(), opts(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 56 - "LoadingHandlerSpy"
Cohesion: 0.16
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 57 - "make_notice"
Cohesion: 0.19
Nodes (3): make_notice(), build(), TestNotice

### Community 58 - "mocks/__init__.py"
Cohesion: 0.18
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 59 - ".from_pixmap"
Cohesion: 0.15
Nodes (3): load(), TestImageSized, TestImageSources

### Community 60 - "DSDot"
Cohesion: 0.14
Nodes (3): DSDot, TestDot, _dot()

### Community 61 - "DSLabel"
Cohesion: 0.18
Nodes (3): DSLabel, DSLabelStyle, _label()

### Community 62 - "test_image.py"
Cohesion: 0.15
Nodes (6): png_path(), search(), source(), TestImageCache, TestImageTinted, ink()

### Community 63 - "make"
Cohesion: 0.23
Nodes (5): field_height(), host(), make(), build(), TestAreaInput

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "TestSnapshotReport"
Cohesion: 0.24
Nodes (3): _png(), TestSnapshotReport, _relative()

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.17
Nodes (3): DSEmptyState, _style_for(), _empty_state()

### Community 72 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 73 - "read_asset"
Cohesion: 0.15
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 77 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 78 - "baseline_path"
Cohesion: 0.16
Nodes (3): TestSnapshots, baseline_path(), SnapshotHost

### Community 79 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 80 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 82 - "DSSidebar"
Cohesion: 0.24
Nodes (5): DSSidebar, DSNavItem, _groups(), _selected(), _sidebar()

### Community 84 - "test_selectable.py"
Cohesion: 0.19
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 86 - "DSSectionHeader"
Cohesion: 0.23
Nodes (3): DSSectionHeader, TestSectionHeader, _header()

### Community 87 - ".from_icon"
Cohesion: 0.23
Nodes (3): TestImageBuild, TestImageResolved, _notice()

### Community 89 - "ds_scrollbar_style"
Cohesion: 0.23
Nodes (3): ds_scrollbar_style(), TestScrollBarInComponents, TestScrollBarStyle

### Community 91 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 92 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 93 - "select_story_ids"
Cohesion: 0.23
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 95 - "snapshot.py"
Cohesion: 0.24
Nodes (3): font_report(), main(), missing_ids()

### Community 97 - "DSNavGroup"
Cohesion: 0.25
Nodes (6): DSNavGroup, items(), selected(), sidebar(), TestSidebarGroups, with_header()

### Community 102 - "DSTableColumn"
Cohesion: 0.22
Nodes (3): _DSRowDelegate, DSTableColumn, big_table()

### Community 105 - "make_empty"
Cohesion: 0.33
Nodes (3): make_empty(), build(), TestEmptyState

### Community 108 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 109 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 118 - "DSStory"
Cohesion: 0.36
Nodes (3): _build(), _stories_of(), DSStory

### Community 120 - "load_fonts"
Cohesion: 0.48
Nodes (3): load_fonts(), _fonts(), TestLoadFonts

### Community 122 - "stories/inputs/text_input.py"
Cohesion: 0.48
Nodes (5): _disabled(), _error(), _filled(), _input(), _mono_number()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 682 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **65 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSDateInput`, `.paintEvent`, `make`, `_DSHeader`, `tokens/__init__.py`, `DSContainer`, `DSCheckbox`, `pyqt6_qtcore`, `components/inputs/date_input.py`, `DSSelectInput`, `DSTable`, `TestCheckbox`, `TestButton`, `_DSNavItemButton`, `DSTabs`, `_DSBand`, `DSTextInput`, `DSInputBase`, `pyqt6_qtgui`, `components/tables/table.py`, `DSAreaInput`, `make`, `test_tabs.py`, `DSBadge`, `make`, `DSNotice`, `DSInputGroup`, `make_notice`, `DSLabel`, `DSAvatar`, `DSAvatarProfile`, `DSEmptyState`, `helpers/__init__.py`, `DSButtonWidth`, `make`, `baseline_path`, `DSStatusType`, `DSStatusBar`, `_DSTableModel`, `DSSectionHeader`, `ds_scrollbar_style`, `.from_accent`, `make_avatar`, `_DSSearchDelegate`, `.__init__`, `.__init__`, `.__init__`, `DSTableColumn`, `TestStatusType`, `TestPaletteable`, `components/cards/stat_card.py`, `.dark_brand`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._
- **Are the 46 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 46 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSDateInput` be split into smaller, more focused modules?**
  _Cohesion score 0.053939714436805924 - nodes in this community are weakly interconnected._
- **Why does `DSTable` connect `DSTable` to `components/__init__.py`, `DSTableColumn`, `._refresh_content_widths`, `DSTableBadge`, `components/tables/table.py`, `DSAreaInput`, `DSStatusType`, `_DSSlot`, `DSContainer`, `stories/tables/table.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 18 inferred relationships involving `qss_color()` (e.g. with `.test_background_uses_tint()` and `.test_dot_and_text_use_on_tint()`) actually correct?**
  _`qss_color()` has 18 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_snapshot_coverage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1323529411764706 - nodes in this community are weakly interconnected._