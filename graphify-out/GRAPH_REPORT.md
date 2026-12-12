# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 208 files · ~57,609 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 2930 nodes · 6148 edges · 171 communities (80 shown, 91 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 455 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `288f618a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- TestSnapshotCoverage
- publish
- DSTextInput
- pre-merge.yml
- form
- ci.yml
- make
- DSDialog
- policies
- workflow-audit.yml
- pull_request_template.md
- TestComponentsRender
- MC-DesignSystem
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- DSContainer
- _DSCheckboxItem
- DSIconLabel
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- pyqt6_qtwidgets
- DSPalette
- DSTable
- TestSelectInputSearch
- DSImage
- TestCheckbox
- components/__init__.py
- TestSelectable
- TestButton
- _DSNavItemButton
- _DSAreaEdit
- DSTabs
- DSOption
- _DSTableView
- DSDialogAction
- DSTableBadge
- TestMaskHandler
- DSSelectable
- bump
- SignalRecorderMock
- pyqt6_qtgui
- tables/types.py
- DSButton
- DSAreaInput
- make
- DSAvatarProfile
- DSBadge
- make
- accept
- DSCircle
- DSInputGroup
- DSScrollArea
- DSNotice
- mocks/__init__.py
- .from_file
- test_input_group.py
- DSLabel
- test_image.py
- snapshot_report.py
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- make_notice
- DSEmptyState
- DSCurrencySpec
- read_asset
- DSDialogModel
- DSButtonWidth
- make_profile
- qss_color
- snapshot.py
- snapshot
- make
- DSDateInput
- DSSidebar
- DSMaskable
- test_selectable.py
- _DSTableModel
- DSSectionHeader
- .from_icon
- DSImageLabel
- make
- DSInputMask
- make_avatar
- inputs/__init__.py
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- _DSSearchDelegate
- DSAvatar
- .from_pixmap
- DSBadgeSize
- DSStatusType
- helpers/__init__.py
- SnapshotHost
- TestTabsCurrent
- TestStatusType
- make_empty
- MethodSpy
- DSStatCard
- _DSInputFrame
- _DSDateEdit
- TestIcon
- make
- components/dialogs/dialog.py
- .dark_brand
- test_tabs.py
- is_running
- TestInputValidator
- DSScrollBar
- test_size_mode.py
- DSNavItem
- TestInputGroupSubmit
- _DSCombo
- TestPaletteDefaults
- TestSidebarHeader
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- TestDSDialogActionRole
- TestSidebarSelection
- TestPaletteable
- on_modal
- TestMaskable
- components/tables/table.py
- DSTableColumn
- DSDigitSpec
- test_icon_size.py
- DSButtonState
- _DSBand
- masks/types.py
- test_dialog.py
- .blank
- TestSidebarItems
- components/cards/stat_card.py
- with_alpha
- TestTextStyle
- TestInputGroupLayout
- test_mask_handler.py
- .initials
- test_cell_kind.py
- _DSSlot
- TestTableColumns
- .test_qss_color
- baseline_path

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 151 edges
2. `qss_color()` - 70 edges
3. `DSImage` - 64 edges
4. `DSSelectInput` - 48 edges
5. `DSButton` - 47 edges
6. `DSSelectorBase` - 47 edges
7. `DSPaletteable` - 46 edges
8. `DSDialog` - 42 edges
9. `DSTable` - 42 edges
10. `make()` - 42 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSBadge`  [INFERRED]
  tests/components/badges/test_badge.py → src/mc_designsystem/components/badges/badge.py
- `build()` --calls--> `DSButton`  [INFERRED]
  tests/components/buttons/test_button.py → src/mc_designsystem/components/buttons/button.py
- `build()` --calls--> `DSNotice`  [INFERRED]
  tests/components/feedback/test_notice.py → src/mc_designsystem/components/feedback/notice.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py

## Import Cycles
- None detected.

## Communities (171 total, 91 thin omitted)

### Community 1 - "TestSnapshotCoverage"
Cohesion: 0.13
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.10
Nodes (6): DSTextInput, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "form"
Cohesion: 0.20
Nodes (6): click(), form(), TestDSDialogGrowingContent, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.05
Nodes (13): DSSegmented, click(), focus(), keys(), make(), build(), TestSegmentedIndicator, TestSegmentedKeyboard (+5 more)

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (7): DSDialog, build(), _confirm(), _form(), _form_error(), _notice(), _submit()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "TestComponentsRender"
Cohesion: 0.22
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.13
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (8): DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSShadowConfig, DSTextStyle, DSTypographyToken, DSTypographyTokens

### Community 22 - "DSLoadingHandler"
Cohesion: 0.06
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 23 - "DSCheckbox"
Cohesion: 0.13
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.08
Nodes (4): DSSelectInput, _disabled(), _error(), _select()

### Community 25 - "pyqt6_qtwidgets"
Cohesion: 0.09
Nodes (3): paint_drop_icon(), ds_scrollbar_setup(), TestScrollBarSetup

### Community 26 - "DSPalette"
Cohesion: 0.09
Nodes (9): ds_scrollbar_style(), _orientation_style(), _view_qss(), DSPalette, TestScrollBarInComponents, TestScrollBarStyle, TestTablePalette, TestPaletteRole (+1 more)

### Community 27 - "DSTable"
Cohesion: 0.09
Nodes (7): _cell_text(), _check_mode(), DSTable, _wrapped_height(), _column_highlight(), _row_highlight(), _table()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.10
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (6): box_point(), boxes(), emitted(), group(), label_point(), TestCheckbox

### Community 31 - "components/__init__.py"
Cohesion: 0.08
Nodes (13): _story(), _build(), _stories_of(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), logo_image() (+5 more)

### Community 33 - "TestButton"
Cohesion: 0.11
Nodes (3): make(), build(), TestButton

### Community 37 - "DSOption"
Cohesion: 0.11
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 39 - "DSDialogAction"
Cohesion: 0.17
Nodes (5): DSDialogAction, make_dialog(), TestDSDialogActionPalette, TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "DSTableBadge"
Cohesion: 0.12
Nodes (9): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableContent, TestTableHeight (+1 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "SignalRecorderMock"
Cohesion: 0.14
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 45 - "pyqt6_qtgui"
Cohesion: 0.05
Nodes (7): glyph(), icon_font(), paint_icon(), DSImageable, DSPaletteable, DSIcon, DSIconSize

### Community 46 - "tables/types.py"
Cohesion: 0.11
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 48 - "DSAreaInput"
Cohesion: 0.10
Nodes (7): _check_mode(), DSAreaInput, DSSizeMode, build(), _area(), _disabled(), _error()

### Community 49 - "make"
Cohesion: 0.11
Nodes (4): make(), build(), TestBadge, TestPaletteFromAccent

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.10
Nodes (4): DSCircle, TestDSCircle, _dot(), _with_content()

### Community 56 - "DSScrollArea"
Cohesion: 0.17
Nodes (4): DSScrollArea, TestScrollAreaBuild, TestScrollAreaPalette, _scroll_area()

### Community 58 - "mocks/__init__.py"
Cohesion: 0.16
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 60 - "test_input_group.py"
Cohesion: 0.16
Nodes (9): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+1 more)

### Community 61 - "DSLabel"
Cohesion: 0.15
Nodes (3): DSLabel, build(), _container()

### Community 62 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 63 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 70 - "make_notice"
Cohesion: 0.22
Nodes (3): make_notice(), build(), TestNotice

### Community 71 - "DSEmptyState"
Cohesion: 0.16
Nodes (4): DSEmptyState, _style_for(), build(), _empty_state()

### Community 72 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 73 - "read_asset"
Cohesion: 0.14
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel

### Community 77 - "qss_color"
Cohesion: 0.18
Nodes (3): qss_color(), make(), TestLabel

### Community 78 - "snapshot.py"
Cohesion: 0.11
Nodes (6): load_fonts(), _fonts(), font_report(), main(), missing_ids(), TestLoadFonts

### Community 79 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 81 - "DSDateInput"
Cohesion: 0.18
Nodes (7): _calendar_qss(), DSDateInput, _to_qdate(), build(), _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.17
Nodes (3): DSSidebar, _make_divider(), _style_divider()

### Community 84 - "test_selectable.py"
Cohesion: 0.13
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 86 - "DSSectionHeader"
Cohesion: 0.23
Nodes (3): DSSectionHeader, TestSectionHeader, _header()

### Community 87 - ".from_icon"
Cohesion: 0.18
Nodes (3): TestImageResolved, build(), _notice()

### Community 89 - "make"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 91 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 95 - "test_sidebar.py"
Cohesion: 0.23
Nodes (7): DSNavGroup, items(), selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 103 - "TestTabsCurrent"
Cohesion: 0.17
Nodes (3): build(), opts(), TestTabsCurrent

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 111 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 112 - "components/dialogs/dialog.py"
Cohesion: 0.11
Nodes (4): _status_icon(), DSDialogActionRole, DSLabelStyle, _label()

### Community 115 - "test_tabs.py"
Cohesion: 0.29
Nodes (5): emitted(), focusable(), make(), tabs(), TestTabsAppearance

### Community 118 - "DSScrollBar"
Cohesion: 0.18
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 120 - "DSNavItem"
Cohesion: 0.25
Nodes (4): DSNavItem, _groups(), _selected(), _sidebar()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.22
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 132 - "on_modal"
Cohesion: 0.18
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 135 - "components/tables/table.py"
Cohesion: 0.18
Nodes (7): _as_badge(), _band_style(), _DSHeader, _header_font(), _header_height(), _line_height(), _text_width()

### Community 137 - "DSTableColumn"
Cohesion: 0.18
Nodes (5): _DSRowDelegate, _row_height(), DSTableColumn, big_table(), _columns()

### Community 141 - "_DSBand"
Cohesion: 0.13
Nodes (4): _DSBand, _pad_left(), _text_color(), DSPaletteRole

### Community 142 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 143 - "test_dialog.py"
Cohesion: 0.15
Nodes (4): build(), form_with(), TestDSDialogTestSupport, TestDSDialogWidth

### Community 153 - "with_alpha"
Cohesion: 0.10
Nodes (5): DSColorTokens, _DSPalette, with_alpha(), _token(), TestWithAlpha

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 998 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **91 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `TestPaletteable`, `.palette`, `make`, `DSDialog`, `.__init__`, `components/tables/table.py`, `DSTableColumn`, `_DSBand`, `components/status_bar/status_bar.py`, `tokens/__init__.py`, `DSContainer`, `_DSCheckboxItem`, `DSCheckbox`, `components/cards/stat_card.py`, `pyqt6_qtwidgets`, `with_alpha`, `TestCheckbox`, `TestButton`, `_DSNavItemButton`, `_DSSlot`, `DSTabs`, `DSDialogAction`, `pyqt6_qtgui`, `DSAreaInput`, `make`, `DSAvatarProfile`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `DSLabel`, `DSStatusBar`, `make_notice`, `DSEmptyState`, `DSButtonWidth`, `qss_color`, `make`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `DSSectionHeader`, `make_avatar`, `inputs/__init__.py`, `_DSSearchDelegate`, `DSAvatar`, `DSBadgeSize`, `DSStatusType`, `SnapshotHost`, `TestStatusType`, `DSStatCard`, `_DSInputFrame`, `components/dialogs/dialog.py`, `.dark_brand`, `test_tabs.py`, `TestPaletteDefaults`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 51 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestSnapshotCoverage` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `DSSidebar` connect `DSSidebar` to `TestPaletteable`, `pyqt6_qtgui`, `.dark_brand`, `TestSidebarItems`, `DSNavItem`, `.set_item_tag`, `TestSidebarHeader`, `test_sidebar.py`, `components/__init__.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `qss_color()` (e.g. with `.test_background_uses_tint()` and `.test_dot_and_text_use_on_tint()`) actually correct?**
  _`qss_color()` has 23 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._