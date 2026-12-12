# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 241 files · ~76,188 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3663 nodes · 8037 edges · 183 communities (100 shown, 83 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 661 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `16ddb5e8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- test_snapshot_coverage.py
- publish
- DSTextInput
- pre-merge.yml
- test_dialog.py
- ci.yml
- make
- DSDialog
- policies
- workflow-audit.yml
- pull_request_template.md
- ds_scrollbar_setup
- MC-DesignSystem
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- DSStatCard
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- dialogs/types.py
- DSPalette
- DSStatusType
- TestSelectInputSearch
- DSImage
- TestCheckbox
- components/__init__.py
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- DSOption
- dataclasses
- DSDialogAction
- test_table.py
- make
- DSSelectable
- bump
- SignalRecorderMock
- pyqt6_qtwidgets
- DSContainer
- DSButton
- DSAreaInput
- make
- DSAvatarProfile
- make
- accept
- DSCircle
- DSInputGroup
- DSScrollArea
- DSNotice
- mocks/__init__.py
- test_detail_list.py
- test_input_group.py
- components/dialogs/dialog.py
- .from_pixmap
- make
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- test_fonts.py
- DSDialogModel
- DSButtonWidth
- make_profile
- make
- TestIdentifiable
- test_area_input.py
- test_bar_chart.py
- DSDateInput
- DSSidebar
- test_base.py
- test_selectable.py
- _DSTableModel
- DSSectionHeader
- _DSSegmentButton
- snapshot_report.py
- TestHoverable
- DSInputType
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- ._build_view
- _DSSegmentLayout
- DSBadge
- pyqt6_qtgui
- DSBarChart
- _DSCheckboxItem
- TestStatusType
- test_empty_state.py
- test_paletteable.py
- TestStyleRole
- _DSInputFrame
- masks/types.py
- TestIcon
- make
- test_segmented.py
- TestTabsNative
- tables/types.py
- test_tabs.py
- DSMaskable
- TestInputValidator
- TestTableIdentifier
- DSAvatar
- DSNavItem
- TestInputGroupSubmit
- DSBarChartItem
- _DSCombo
- DSInputMask
- snapshot
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- _DSBand
- TestSidebarSelection
- DSIconLabel
- on_modal
- test_package.py
- DSButtonBase
- DSIdentifiable
- DSTable
- DSDigitSpec
- charts/types.py
- .blank
- DSImageLabel
- DSInputValidator
- components/tables/table.py
- test_palette_role.py
- .__init__
- TestSidebarItems
- _DSDateEdit
- make_avatar
- DSDetailRow
- helpers/__init__.py
- load_fonts
- .__init__
- HoverableHostSpy
- make
- TestMaskHandler
- TestSegmentedIndicator
- make_rows
- _shadows.py
- _DSBarChartCanvas
- TestDSBarChartItem
- SnapshotHost
- .dark_brand
- TestInputGroupLayout
- test_colors.py
- .from_icon
- states.py
- DSTableColumn
- test_stat_card.py
- test_input_mask.py
- test_checkbox.py
- stories/inputs/area_input.py
- _rewarm_icon_font
- test_size_mode.py
- TestDSDetailListIdentifier

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 165 edges
2. `DSImage` - 68 edges
3. `qss_color()` - 66 edges
4. `DSSelectInput` - 61 edges
5. `DSButton` - 56 edges
6. `DSTable` - 54 edges
7. `DSIdentifiable` - 52 edges
8. `DSDialog` - 51 edges
9. `DSPaletteable` - 50 edges
10. `DSSegmented` - 50 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSAvatarProfile`  [INFERRED]
  tests/components/avatars/test_avatar_profile.py → src/mc_designsystem/components/avatars/avatar_profile.py
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSNotice`  [INFERRED]
  tests/components/feedback/test_notice.py → src/mc_designsystem/components/feedback/notice.py
- `build()` --calls--> `DSAreaInput`  [INFERRED]
  tests/components/inputs/test_area_input.py → src/mc_designsystem/components/inputs/area_input.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py

## Import Cycles
- None detected.

## Communities (183 total, 83 thin omitted)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.08
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.09
Nodes (8): DSTextInput, build(), TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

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
Cohesion: 0.14
Nodes (7): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (5): DSDialog, TestDialogIdentifier, _form(), _form_error(), _submit()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "ds_scrollbar_setup"
Cohesion: 0.10
Nodes (7): _DSAreaEdit, ds_scrollbar_setup(), DSScrollBar, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.12
Nodes (9): _icon_font_warmed(), pytest_collection_modifyitems(), pytest_runtest_makereport(), TestSnapshots, baseline_path(), font_report(), main(), missing_ids() (+1 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (6): DSLayoutTokens, TestDSDialogActionRole, TestCellKind, TestMaskable, TestIconSize, TestTextStyle

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.15
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 22 - "DSLoadingHandler"
Cohesion: 0.06
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 23 - "DSCheckbox"
Cohesion: 0.12
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "DSPalette"
Cohesion: 0.05
Nodes (12): _calendar_qss(), paint_drop_icon(), _DSCompleter, _DSSearchDelegate, ds_scrollbar_style(), _orientation_style(), qss_color(), with_alpha() (+4 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "components/__init__.py"
Cohesion: 0.08
Nodes (12): _story(), _build(), _stories_of(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus() (+4 more)

### Community 33 - "make"
Cohesion: 0.08
Nodes (4): make(), render(), TestButton, TestButtonPainting

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.10
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "DSOption"
Cohesion: 0.09
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 38 - "dataclasses"
Cohesion: 0.06
Nodes (10): DSColorTokens, _DSPalette, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSPaletteRole, _token(), DSTextStyle (+2 more)

### Community 39 - "DSDialogAction"
Cohesion: 0.15
Nodes (7): DSDialogAction, make_dialog(), build(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "test_table.py"
Cohesion: 0.09
Nodes (11): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableColumns, TestTableContent (+3 more)

### Community 41 - "make"
Cohesion: 0.18
Nodes (5): cursor(), key(), make(), build(), type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "SignalRecorderMock"
Cohesion: 0.14
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 46 - "DSContainer"
Cohesion: 0.07
Nodes (6): DSContainer, DSContainerStyle, _view_qss(), TestContainer, TestContainerIdentifier, _container()

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, DSButtonVisualState, build(), TestButtonIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.09
Nodes (5): _check_mode(), _check_mode(), DSAreaInput, DSSizeMode, TestAreaInputIdentifier

### Community 49 - "make"
Cohesion: 0.05
Nodes (8): make(), TestBadge, TestBadgeBorder, make_notice(), build(), TestNotice, TestPaletteDefaults, TestPaletteFromAccent

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (5): DSCircle, TestCircleIdentifier, TestDSCircle, _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.09
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSScrollArea"
Cohesion: 0.17
Nodes (4): DSScrollArea, TestScrollAreaBuild, TestScrollAreaPalette, _scroll_area()

### Community 57 - "DSNotice"
Cohesion: 0.11
Nodes (3): DSNotice, TestNoticeIdentifier, _notice()

### Community 58 - "mocks/__init__.py"
Cohesion: 0.16
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.15
Nodes (9): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+1 more)

### Community 61 - "components/dialogs/dialog.py"
Cohesion: 0.09
Nodes (5): _status_icon(), DSLabel, DSLabelStyle, TestLabelIdentifier, _label()

### Community 63 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 64 - "make"
Cohesion: 0.20
Nodes (3): make(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.13
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.15
Nodes (4): DSEmptyState, _style_for(), TestEmptyStateIdentifier, _empty_state()

### Community 73 - "test_fonts.py"
Cohesion: 0.12
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 74 - "DSDialogModel"
Cohesion: 0.11
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 75 - "DSButtonWidth"
Cohesion: 0.11
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 77 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "test_area_input.py"
Cohesion: 0.21
Nodes (5): field_height(), host(), make(), build(), TestAreaInput

### Community 80 - "test_bar_chart.py"
Cohesion: 0.16
Nodes (7): TestDSBarChartIdentifier, TestDSBarChartPainting, track_bounds(), background(), close(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.17
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "test_base.py"
Cohesion: 0.07
Nodes (10): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState, ButtonBaseAbstractHost, ButtonBaseCheckedSpy (+2 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 86 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 89 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 95 - "test_sidebar.py"
Cohesion: 0.13
Nodes (8): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarHeader, TestSidebarPalette, with_header()

### Community 99 - "DSBadge"
Cohesion: 0.07
Nodes (5): DSBadge, _DSCapCenteredLabel, DSBadgeSize, build(), TestBadgeIdentifier

### Community 100 - "pyqt6_qtgui"
Cohesion: 0.08
Nodes (8): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, DSIcon, DSIconSize

### Community 105 - "test_empty_state.py"
Cohesion: 0.27
Nodes (3): make_empty(), build(), TestEmptyState

### Community 106 - "test_paletteable.py"
Cohesion: 0.11
Nodes (6): image_widget(), TestImageable, palette_case(), make(), TestPaletteable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 112 - "test_segmented.py"
Cohesion: 0.13
Nodes (7): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard, TestSegmentedLayout, reference_option_rects()

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "tables/types.py"
Cohesion: 0.11
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 125 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "_DSBand"
Cohesion: 0.20
Nodes (4): _band_style(), _DSBand, _pad_left(), _text_color()

### Community 131 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 133 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 135 - "DSIdentifiable"
Cohesion: 0.10
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 137 - "DSTable"
Cohesion: 0.09
Nodes (6): _as_badge(), _cell_text(), DSTable, _column_highlight(), _row_highlight(), _table()

### Community 140 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 143 - "components/tables/table.py"
Cohesion: 0.21
Nodes (7): _check_mode(), _DSHeader, _header_font(), _header_height(), _line_height(), _text_width(), _wrapped_height()

### Community 148 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 152 - "helpers/__init__.py"
Cohesion: 0.11
Nodes (5): _make_divider(), _style_divider(), ds_set_style_role(), ds_style_selector(), DSStyleRole

### Community 153 - "load_fonts"
Cohesion: 0.23
Nodes (6): load_fonts(), add(), _fonts(), image(), snapshot_host(), TestLoadFonts

### Community 159 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 167 - "test_colors.py"
Cohesion: 0.15
Nodes (4): logo_image(), TestColorSources, TestQssColor, TestWithAlpha

### Community 168 - ".from_icon"
Cohesion: 0.09
Nodes (10): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, build() (+2 more)

### Community 170 - "DSTableColumn"
Cohesion: 0.10
Nodes (5): _DSRowDelegate, _DSSlot, DSTableColumn, big_table(), _columns()

### Community 173 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 175 - "stories/inputs/area_input.py"
Cohesion: 0.60
Nodes (3): _area(), _disabled(), _error()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1183 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **83 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `_DSBand`, `DSDialog`, `Hashable`, `components/tables/table.py`, `test_palette_role.py`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `helpers/__init__.py`, `dialogs/types.py`, `.__init__`, `DSStatusType`, `make`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `SnapshotHost`, `DSOption`, `dataclasses`, `.dark_brand`, `.from_icon`, `DSDialogAction`, `DSTableColumn`, `test_table.py`, `pyqt6_qtwidgets`, `DSContainer`, `DSAreaInput`, `make`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `components/dialogs/dialog.py`, `make`, `DSStatusBar`, `DSDetailList`, `DSEmptyState`, `DSButtonWidth`, `make`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `DSSectionHeader`, `_DSSegmentButton`, `DSInputType`, `DSBadge`, `pyqt6_qtgui`, `_DSCheckboxItem`, `TestStatusType`, `test_paletteable.py`, `_DSInputFrame`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 57 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_snapshot_coverage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.082010582010582 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSButtonBase`, `DSDialog`, `.blank`, `DSImageLabel`, `DSPalette`, `components/__init__.py`, `_DSNavItemButton`, `test_colors.py`, `.from_icon`, `pyqt6_qtwidgets`, `DSButton`, `DSAvatarProfile`, `DSNotice`, `components/dialogs/dialog.py`, `.from_pixmap`, `DSEmptyState`, `DSButtonWidth`, `DSDateInput`, `test_base.py`, `pyqt6_qtgui`, `DSAvatar`, `DSNavItem`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._