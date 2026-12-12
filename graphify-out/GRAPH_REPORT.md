# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 203 files · ~50,741 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 2542 nodes · 5650 edges · 124 communities (75 shown, 49 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 441 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4103adfa`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSDateInput
- test_snapshot_coverage.py
- publish
- pytest
- pre-merge.yml
- test_dialog.py
- ci.yml
- make
- DSDialog
- policies
- workflow-audit.yml
- pull_request_template.md
- DSStatusBar
- MC-DesignSystem
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- DSStatCard
- _DSCheckboxItem
- DSPaletteable
- DSStatusType
- DSTextInput
- DSSelectInput
- stories/inputs/text_input.py
- DSPalette
- DSTable
- TestSelectInputSearch
- DSImage
- TestCheckbox
- components/__init__.py
- TestSelectable
- TestButton
- _DSNavItemButton
- DSScrollBar
- DSTabs
- DSOption
- _DSBand
- DSDialogAction
- test_table.py
- DSInputBase
- DSSelectable
- bump
- test_select_input.py
- pyqt6_qtcore
- tables/types.py
- DSButton
- DSAreaInput
- DSNotice
- test_tabs.py
- DSBadge
- make
- accept
- DSCircle
- DSInputGroup
- DSLoadingHandler
- DSContainer
- test_blink_animation.py
- .from_pixmap
- test_input_group.py
- DSLabel
- test_image.py
- make
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSAvatar
- DSEmptyState
- snapshot.py
- mocks/__init__.py
- DSDialogModel
- DSButtonWidth
- make_profile
- make
- SnapshotHost
- snapshot
- TestTabsInteraction
- on_modal
- DSSidebar
- story.py
- helpers/__init__.py
- DSTableColumn
- DSSectionHeader
- .from_icon
- DSImageLabel
- TestInputGroupAlignment
- _DSAreaEdit
- make_avatar
- select_story_ids
- TestBlinkAnimation
- test_palette_role.py
- _DSSearchDelegate
- SignalRecorderMock
- highlight_diff
- .__init__
- _DSPalette
- TestStatusType
- make_empty
- test_paletteable.py
- with_alpha
- TestIcon
- DSLabelStyle
- .dark_brand
- _DSSlot
- is_running
- test_input_validator.py
- DSStory
- stories/avatars/avatar.py
- TestInputGroupSubmit
- _DSCombo
- TestSidebarHeader
- TestLabelStyle
- TestTypographyToken
- _DSTableView
- test_text_style.py
- components/tables/table.py
- .initials
- test_icon_size.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 147 edges
2. `qss_color()` - 65 edges
3. `DSImage` - 59 edges
4. `DSSelectInput` - 47 edges
5. `DSSelectorBase` - 46 edges
6. `DSButton` - 44 edges
7. `DSPaletteable` - 44 edges
8. `DSDialog` - 42 edges
9. `DSTable` - 42 edges
10. `make()` - 42 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSAvatarProfile`  [INFERRED]
  tests/components/avatars/test_avatar_profile.py → src/mc_designsystem/components/avatars/avatar_profile.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py
- `build()` --calls--> `DSAvatar`  [EXTRACTED]
  tests/components/avatars/test_avatar.py → src/mc_designsystem/components/avatars/avatar.py

## Import Cycles
- None detected.

## Communities (124 total, 49 thin omitted)

### Community 0 - "DSDateInput"
Cohesion: 0.10
Nodes (9): _DSDateEdit, DSDateInput, _to_qdate(), make(), build(), TestDateInput, _date_input(), _disabled() (+1 more)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.12
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "pytest"
Cohesion: 0.09
Nodes (3): TestDSDialogActionRole, TestCellKind, TestMaskable

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.11
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.05
Nodes (13): DSSegmented, click(), focus(), keys(), make(), build(), TestSegmentedIndicator, TestSegmentedKeyboard (+5 more)

### Community 8 - "DSDialog"
Cohesion: 0.10
Nodes (5): DSDialog, build(), _form(), _form_error(), _submit()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 12 - "DSStatusBar"
Cohesion: 0.06
Nodes (8): DSStatusBar, make(), build(), TestStatusBar, _bar(), TestComponentsRender, TestPackageImports, TestPublicApi

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.13
Nodes (8): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), warm_up_icon_font(), _rewarm_icon_font()

### Community 16 - "DSMaskHandler"
Cohesion: 0.07
Nodes (10): DSMaskHandler, DSMaskable, DSComposedSpec, DSCurrencySpec, DSDigitSpec, DSInputMask, _format_currency(), _format_pattern() (+2 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.08
Nodes (8): DSColorTokens, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSShadowConfig, DSTypographyToken, DSTypographyTokens

### Community 21 - "DSPaletteable"
Cohesion: 0.27
Nodes (3): DSImageable, DSPaletteable, DSIconSize

### Community 22 - "DSStatusType"
Cohesion: 0.09
Nodes (9): _status_icon(), DSDialogActionRole, DSIconLabel, glyph(), icon_font(), paint_icon(), DSIcon, DSStatusType (+1 more)

### Community 23 - "DSTextInput"
Cohesion: 0.06
Nodes (15): DSTextInput, DSInputType, DSInputValidator, cursor(), key(), make(), build(), paste() (+7 more)

### Community 24 - "DSSelectInput"
Cohesion: 0.09
Nodes (4): DSSelectInput, _disabled(), _error(), _select()

### Community 25 - "stories/inputs/text_input.py"
Cohesion: 0.15
Nodes (6): _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover()

### Community 26 - "DSPalette"
Cohesion: 0.07
Nodes (12): _calendar_qss(), _view_qss(), ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), qss_color(), DSPalette, TestScrollBarInComponents (+4 more)

### Community 27 - "DSTable"
Cohesion: 0.09
Nodes (8): _as_badge(), _band_style(), _cell_text(), DSTable, _column_highlight(), _columns(), _row_highlight(), _table()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.10
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "components/__init__.py"
Cohesion: 0.12
Nodes (3): TestSizeMode, _story(), DSStoryState

### Community 35 - "DSScrollBar"
Cohesion: 0.18
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 37 - "DSOption"
Cohesion: 0.08
Nodes (4): DSOption, TestSelectInputOptions, TestOption, TestSelectableOnWidgets

### Community 38 - "_DSBand"
Cohesion: 0.10
Nodes (5): _DSBand, _pad_left(), _text_color(), DSPaletteRole, DSTextStyle

### Community 39 - "DSDialogAction"
Cohesion: 0.17
Nodes (6): DSDialogAction, make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "test_table.py"
Cohesion: 0.09
Nodes (11): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableColumns, TestTableContent (+3 more)

### Community 42 - "DSSelectable"
Cohesion: 0.09
Nodes (5): DSCheckbox, DSSelectable, _checkbox(), _disabled(), _horizontal()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "test_select_input.py"
Cohesion: 0.16
Nodes (10): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+2 more)

### Community 46 - "tables/types.py"
Cohesion: 0.13
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 47 - "DSButton"
Cohesion: 0.12
Nodes (5): _blank_icon(), DSButton, _with_trailing_space(), DSButtonState, build()

### Community 48 - "DSAreaInput"
Cohesion: 0.14
Nodes (7): _check_mode(), DSAreaInput, DSSizeMode, build(), _area(), _disabled(), _error()

### Community 49 - "DSNotice"
Cohesion: 0.05
Nodes (8): DSNotice, make(), TestBadge, make_notice(), build(), TestNotice, _notice(), TestPaletteFromAccent

### Community 50 - "test_tabs.py"
Cohesion: 0.15
Nodes (8): emitted(), focusable(), make(), build(), opts(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 52 - "make"
Cohesion: 0.17
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.12
Nodes (4): DSCircle, TestDSCircle, _dot(), _with_content()

### Community 56 - "DSLoadingHandler"
Cohesion: 0.11
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 58 - "test_blink_animation.py"
Cohesion: 0.23
Nodes (4): CallbackRecorderMock, alphas(), blink(), target()

### Community 59 - ".from_pixmap"
Cohesion: 0.15
Nodes (3): load(), TestImageSized, TestImageSources

### Community 60 - "test_input_group.py"
Cohesion: 0.15
Nodes (7): group(), make_group(), build(), parts(), submit_group(), TestInputGroupButtonWidth, TestInputGroupLayout

### Community 62 - "test_image.py"
Cohesion: 0.15
Nodes (6): png_path(), search(), source(), TestImageCache, TestImageTinted, ink()

### Community 63 - "make"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 64 - "make"
Cohesion: 0.19
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.16
Nodes (4): DSEmptyState, _style_for(), build(), _empty_state()

### Community 72 - "snapshot.py"
Cohesion: 0.14
Nodes (6): repo(), report(), baseline_path(), font_report(), main(), missing_ids()

### Community 73 - "mocks/__init__.py"
Cohesion: 0.09
Nodes (8): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, FontDatabaseMock, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.14
Nodes (6): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice()

### Community 76 - "make_profile"
Cohesion: 0.19
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 77 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 79 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 80 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 82 - "DSSidebar"
Cohesion: 0.06
Nodes (12): DSSidebar, DSNavGroup, DSNavItem, items(), sidebar(), TestSidebarGroups, TestSidebarItems, TestSidebarSelection (+4 more)

### Community 84 - "helpers/__init__.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "DSTableColumn"
Cohesion: 0.13
Nodes (4): _DSRowDelegate, _DSTableModel, DSTableColumn, big_table()

### Community 86 - "DSSectionHeader"
Cohesion: 0.17
Nodes (3): DSSectionHeader, TestSectionHeader, _header()

### Community 87 - ".from_icon"
Cohesion: 0.23
Nodes (3): TestImageBuild, TestImageResolved, build()

### Community 89 - "TestInputGroupAlignment"
Cohesion: 0.39
Nodes (3): field_box_top(), TestInputGroupAlignment, top_of()

### Community 91 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 93 - "select_story_ids"
Cohesion: 0.23
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 97 - "SignalRecorderMock"
Cohesion: 0.19
Nodes (6): boxes(), emitted(), group(), selected(), TestSidebarPalette, SignalRecorderMock

### Community 106 - "test_paletteable.py"
Cohesion: 0.11
Nodes (6): image_widget(), TestImageable, palette_case(), make(), TestPaletteable, MethodSpy

### Community 109 - "with_alpha"
Cohesion: 0.12
Nodes (7): _make_divider(), _style_divider(), with_alpha(), _token(), TestColorSources, TestQssColor, TestWithAlpha

### Community 111 - "DSLabelStyle"
Cohesion: 0.20
Nodes (3): DSContainerStyle, DSShadows, DSLabelStyle

### Community 118 - "DSStory"
Cohesion: 0.36
Nodes (3): _build(), _stories_of(), DSStory

### Community 135 - "components/tables/table.py"
Cohesion: 0.18
Nodes (8): _check_mode(), _DSHeader, _header_font(), _header_height(), _line_height(), _row_height(), _text_width(), _wrapped_height()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 710 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSDateInput`, `make`, `DSDialog`, `components/tables/table.py`, `DSStatusBar`, `tokens/__init__.py`, `DSStatCard`, `_DSCheckboxItem`, `DSPaletteable`, `DSStatusType`, `DSTextInput`, `DSSelectInput`, `TestCheckbox`, `TestButton`, `_DSNavItemButton`, `DSTabs`, `_DSBand`, `DSDialogAction`, `test_table.py`, `DSInputBase`, `DSSelectable`, `pyqt6_qtcore`, `DSAreaInput`, `DSNotice`, `test_tabs.py`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSContainer`, `DSLabel`, `DSAvatar`, `DSEmptyState`, `DSButtonWidth`, `make`, `SnapshotHost`, `DSSidebar`, `DSTableColumn`, `DSSectionHeader`, `make_avatar`, `test_palette_role.py`, `_DSSearchDelegate`, `.__init__`, `TestStatusType`, `test_paletteable.py`, `with_alpha`, `DSLabelStyle`, `.dark_brand`?**
  _High betweenness centrality (0.107) - this node is a cross-community bridge._
- **Are the 49 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 49 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSDateInput` be split into smaller, more focused modules?**
  _Cohesion score 0.10037878787878787 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSDateInput`, `_DSNavItemButton`, `DSAvatar`, `DSEmptyState`, `DSDialog`, `DSButtonWidth`, `pyqt6_qtcore`, `DSButton`, `DSNotice`, `tokens/__init__.py`, `DSSidebar`, `stories/avatars/avatar.py`, `DSPaletteable`, `DSStatusType`, `.from_icon`, `DSImageLabel`, `.from_pixmap`, `components/__init__.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `qss_color()` (e.g. with `.test_background_uses_tint()` and `.test_dot_and_text_use_on_tint()`) actually correct?**
  _`qss_color()` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_snapshot_coverage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11695906432748537 - nodes in this community are weakly interconnected._