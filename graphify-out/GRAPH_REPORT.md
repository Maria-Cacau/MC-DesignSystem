# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 253 files · ~83,763 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3960 nodes · 8677 edges · 216 communities (111 shown, 105 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 706 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `064f2bea`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- TestSnapshotCoverage
- publish
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- ci.yml
- make
- DSDialog
- policies
- workflow-audit.yml
- pull_request_template.md
- make_notice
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
- DSOption
- DSSelectInput
- dialogs/__init__.py
- DSPalette
- components/dialogs/dialog.py
- TestSelectInputSearch
- DSImage
- TestCheckbox
- components/__init__.py
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- TestSelectInputOptions
- test_progress_bar.py
- DSDialogAction
- test_table.py
- DSTextInput
- DSSelectable
- bump
- stories/buttons/button.py
- DSSectionHeader
- qss_color
- DSButton
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- make
- accept
- DSCircle
- DSInputGroup
- DSScrollArea
- DSNotice
- _DSCheckboxItem
- render
- test_input_group.py
- DSLabel
- .from_pixmap
- test_date_input.py
- SignalRecorderMock
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSImageLabel
- DSHoverable
- _fonts.py
- DSDialogModel
- DSButtonType
- make_profile
- make
- TestIdentifiable
- make
- render
- DSDateInput
- DSSidebar
- mocks/__init__.py
- test_selectable.py
- _DSTableModel
- DSContainer
- DSTable
- _DSSegmentButton
- story.py
- TestHoverable
- make
- DSScrollBar
- _DSTableView
- TestSidebarHeader
- _DSSearchDelegate
- DSBarChart
- _DSSegmentLayout
- DSBadge
- test_button.py
- test_bar_chart.py
- TestStatusType
- make_empty
- MethodSpy
- TestStyleRole
- _DSInputFrame
- masks/types.py
- TestIcon
- test_package.py
- test_segmented.py
- TestTabsNative
- components/tables/table.py
- test_tabs.py
- DSMaskable
- TestInputValidator
- TestTableIdentifier
- DSAvatar
- DSNavItem
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- snapshot
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_select_input.py
- TestSidebarSelection
- .blank
- on_modal
- CallbackRecorderMock
- DSButtonBase
- DSIdentifiable
- stories/feedback/notice.py
- DSDigitSpec
- render
- stories/avatars/avatar.py
- _DSLoopAnimation
- painted_columns
- stories/tables/table.py
- .__init__
- TestSidebarItems
- _DSDateEdit
- make_avatar
- TestSlideAnimation
- pyqt6_qtcore
- components/badges/badge.py
- .__init__
- .test_buttons_match_reference_option_rects_at_every_width
- TestSegmentedIndicator
- snapshot_report.py
- make
- TestBlinkAnimation
- snapshot.py
- .dark_brand
- .initials
- _DSPalette
- .from_icon
- .from_accent
- _DSBand
- TestPaletteable
- test_input_mask.py
- content_bounds
- TestShimmerAnimation
- select_story_ids
- test_colors.py
- dialogs/test_types.py
- test_cell_kind.py
- test_status_bar.py
- test_maskable.py
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- test_size_mode.py
- HoverableHostSpy
- test_sidebar.py
- ds_paint_bar
- DSPaletteable
- test_icon_size.py
- _DSSlot
- TestSegmentedRequiredSelection
- TestTextStyle
- SnapshotHost
- TestDSDetailListIdentifier
- DSSlideAnimation
- _paint
- test_checkbox.py
- tables/types.py
- TestTableDecoration
- test_blink_animation.py
- TestSelectableOnWidgets

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 171 edges
2. `DSButton` - 73 edges
3. `DSImage` - 68 edges
4. `qss_color()` - 66 edges
5. `DSSelectInput` - 61 edges
6. `DSTable` - 59 edges
7. `DSIdentifiable` - 54 edges
8. `DSPaletteable` - 52 edges
9. `DSDialog` - 51 edges
10. `DSSegmented` - 50 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py
- `build()` --calls--> `DSStatusBar`  [INFERRED]
  tests/components/status_bar/test_status_bar.py → src/mc_designsystem/components/status_bar/status_bar.py

## Import Cycles
- None detected.

## Communities (216 total, 105 thin omitted)

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.11
Nodes (10): click(), form(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (8): DSDialog, build(), TestDialogIdentifier, _confirm(), _form(), _form_error(), _notice(), _submit()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "make_notice"
Cohesion: 0.15
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.14
Nodes (8): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), warm_up_icon_font(), _rewarm_icon_font()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (8): _DSBarChartGeometry, DSColorTokens, DSIconStyle, DSLayoutTokens, DSShadowConfig, DSShadows, DSLabelStyle, DSTypographyTokens

### Community 19 - "DSStatCard"
Cohesion: 0.09
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.15
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 22 - "DSLoadingHandler"
Cohesion: 0.06
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 23 - "DSOption"
Cohesion: 0.07
Nodes (7): DSCheckbox, DSOption, TestCheckboxIdentifier, TestOption, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.08
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "DSPalette"
Cohesion: 0.07
Nodes (10): ds_scrollbar_style(), _orientation_style(), with_alpha(), DSPalette, _token(), TestScrollBarInComponents, TestScrollBarStyle, TestPaletteRole (+2 more)

### Community 27 - "components/dialogs/dialog.py"
Cohesion: 0.05
Nodes (13): _ink_center(), _measure_ink_center(), _status_icon(), glyph(), icon_font(), paint_icon(), DSImageable, _calendar_qss() (+5 more)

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
Cohesion: 0.10
Nodes (5): _story(), _freeze(), _freeze_shimmer(), DSStory, DSStoryState

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.10
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "TestSelectInputOptions"
Cohesion: 0.12
Nodes (3): make(), build(), TestSelectInputOptions

### Community 38 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarIdentifier, TestDSProgressBarRepaint

### Community 39 - "DSDialogAction"
Cohesion: 0.17
Nodes (4): DSDialogAction, build(), make_dialog(), TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.10
Nodes (8): columns(), build(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTablePalette

### Community 41 - "DSTextInput"
Cohesion: 0.06
Nodes (15): DSTextInput, DSInputType, TestTextInputIdentifier, cursor(), key(), make(), build(), paste() (+7 more)

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "stories/buttons/button.py"
Cohesion: 0.43
Nodes (5): _build(), build(), _build_constrained(), build(), _stories_of()

### Community 45 - "DSSectionHeader"
Cohesion: 0.12
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "qss_color"
Cohesion: 0.07
Nodes (9): DSContainerStyle, _style_for(), _make_divider(), _style_divider(), _view_qss(), ds_set_style_role(), ds_style_selector(), DSStyleRole (+1 more)

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (11): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, TestAreaInputIdentifier (+3 more)

### Community 49 - "make"
Cohesion: 0.13
Nodes (3): make(), TestBadge, TestBadgeBorder

### Community 50 - "DSAvatarProfile"
Cohesion: 0.13
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.11
Nodes (5): DSCircle, TestCircleIdentifier, TestDSCircle, _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.09
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSScrollArea"
Cohesion: 0.11
Nodes (6): DSScrollArea, ds_scrollbar_setup(), TestScrollAreaBuild, TestScrollAreaPalette, TestScrollBarSetup, _scroll_area()

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 63 - "test_date_input.py"
Cohesion: 0.21
Nodes (3): make(), build(), TestDateInput

### Community 64 - "SignalRecorderMock"
Cohesion: 0.16
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 70 - "DSDetailList"
Cohesion: 0.11
Nodes (3): DSDetailList, DSDetailRow, TestDSDetailRow

### Community 71 - "DSImageLabel"
Cohesion: 0.05
Nodes (10): DSEmptyState, DSIconLabel, DSImageLabel, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, TestIconLabel, TestIconLabelIdentifier (+2 more)

### Community 73 - "_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), DSFontFamilyToken, load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, identified_dialog()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "make"
Cohesion: 0.20
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "make"
Cohesion: 0.21
Nodes (3): enter(), make(), TestDSButtonBaseVisualState

### Community 80 - "render"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "mocks/__init__.py"
Cohesion: 0.12
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 86 - "DSContainer"
Cohesion: 0.11
Nodes (4): DSContainer, TestContainer, TestContainerIdentifier, _container()

### Community 87 - "DSTable"
Cohesion: 0.07
Nodes (10): _as_badge(), _band_style(), _column_style(), DSTable, _pad_left(), _column_highlight(), _column_style(), _columns() (+2 more)

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "DSScrollBar"
Cohesion: 0.20
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 97 - "DSBarChart"
Cohesion: 0.05
Nodes (7): DSBarChart, _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, DSBarChartStyle, TestDSBarChartItem, TestDSBarChartStyle

### Community 99 - "DSBadge"
Cohesion: 0.10
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "test_button.py"
Cohesion: 0.14
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 105 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 112 - "test_segmented.py"
Cohesion: 0.23
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "components/tables/table.py"
Cohesion: 0.13
Nodes (11): _check_mode(), _DSHeader, _header_font(), _header_height(), _line_height(), _row_height(), _text_color(), _text_width() (+3 more)

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.14
Nodes (7): DSTableColumn, big_table(), make(), table(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 125 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_select_input.py"
Cohesion: 0.24
Nodes (8): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_()

### Community 131 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 132 - "on_modal"
Cohesion: 0.19
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.16
Nodes (7): CallbackRecorderMock, positions(), shimmer(), target(), positions(), slide(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "DSIdentifiable"
Cohesion: 0.11
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 139 - "render"
Cohesion: 0.21
Nodes (4): TestDSProgressBarPainting, TestDSProgressBarShimmer, close(), render()

### Community 143 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 144 - "stories/tables/table.py"
Cohesion: 0.11
Nodes (8): _focus_editor(), _hover_month(), _hover_last(), _actions_cell(), _hover_second_row(), _widget_cells(), focus(), hover()

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "pyqt6_qtcore"
Cohesion: 0.05
Nodes (6): _check_mode(), _check_mode(), _DSCompleter, DSSizeMode, DSInputValidator, DSShimmerAnimation

### Community 159 - "snapshot_report.py"
Cohesion: 0.19
Nodes (3): repo(), report(), highlight_diff()

### Community 161 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 164 - "snapshot.py"
Cohesion: 0.20
Nodes (5): TestSnapshots, baseline_path(), font_report(), main(), missing_ids()

### Community 168 - ".from_icon"
Cohesion: 0.10
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, ink()

### Community 171 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 173 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 175 - "select_story_ids"
Cohesion: 0.23
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 176 - "test_colors.py"
Cohesion: 0.22
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 178 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 201 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 202 - "tables/types.py"
Cohesion: 0.12
Nodes (6): _cell_text(), DSCellKind, DSTableBadge, DSTableCell, DSTableRow, TestTableHighlight

### Community 209 - "test_blink_animation.py"
Cohesion: 0.47
Nodes (3): alphas(), blink(), target()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1287 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **105 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSDialog`, `Hashable`, `render`, `make_notice`, `.__init__`, `tokens/__init__.py`, `DSStatCard`, `make_avatar`, `DSOption`, `pyqt6_qtcore`, `components/badges/badge.py`, `.__init__`, `.__init__`, `components/dialogs/dialog.py`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `.dark_brand`, `DSDialogAction`, `test_table.py`, `DSTextInput`, `_DSBand`, `.from_accent`, `TestPaletteable`, `DSSectionHeader`, `qss_color`, `make`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `_DSCheckboxItem`, `DSPaletteable`, `DSLabel`, `test_date_input.py`, `SnapshotHost`, `DSDetailList`, `DSButtonType`, `make`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `DSContainer`, `_DSSegmentButton`, `make`, `_DSSearchDelegate`, `DSBarChart`, `DSBadge`, `TestStatusType`, `_DSInputFrame`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 61 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 61 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `DSTable` connect `DSTable` to `_DSSlot`, `.cell_index`, `test_table.py`, `tables/types.py`, `_DSBand`, `qss_color`, `stories/tables/table.py`, `components/tables/table.py`, `DSStatCard`, `DSContainer`, `TestTableIdentifier`, `pyqt6_qtcore`, `DSTableColumn`, `components/__init__.py`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 29 inferred relationships involving `DSButton` (e.g. with `DSButtonState` and `DSButtonVisualState`) actually correct?**
  _`DSButton` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSProgressBar` be split into smaller, more focused modules?**
  _Cohesion score 0.08 - nodes in this community are weakly interconnected._