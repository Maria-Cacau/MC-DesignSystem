# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 255 files · ~84,546 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 4000 nodes · 8754 edges · 221 communities (107 shown, 114 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 706 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `10093fb7`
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
- DSTextInput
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
- DSPaletteable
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
- TestTableColumns
- TestMaskHandler
- DSSelectable
- bump
- components/status_bar/status_bar.py
- DSSectionHeader
- DSIdentifiable
- DSButton
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- make
- accept
- DSCircle
- DSInputGroup
- ds_set_style_role
- .from_icon
- _DSCheckboxItem
- test_detail_list.py
- test_input_group.py
- DSLabel
- .from_pixmap
- DSOption
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- _fonts.py
- DSDialogModel
- buttons/__init__.py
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
- DSButtonVisualState
- TestHoverable
- make
- test_area_input.py
- TestSidebarHeader
- _DSSearchDelegate
- DSBarChart
- _DSSegmentLayout
- DSBadge
- ink_bounds
- test_bar_chart.py
- TestStatusType
- make_empty
- MethodSpy
- TestStyleRole
- with_alpha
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
- DSBarChartItem
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- SignalRecorderMock
- TestSidebarSelection
- .blank
- on_modal
- CallbackRecorderMock
- DSButtonBase
- helpers/__init__.py
- DSImageLabel
- DSDigitSpec
- render
- DSSizeMode
- _DSLoopAnimation
- DSInputValidator
- painted_columns
- stories/tables/table.py
- .__init__
- TestSidebarItems
- _DSBarChartCanvas
- make_avatar
- TestSlideAnimation
- pyqt6_qtcore
- DSIconLabel
- test_widget_slot.py
- .test_buttons_match_reference_option_rects_at_every_width
- TestSegmentedIndicator
- charts/types.py
- DSShadowConfig
- make
- TestBlinkAnimation
- DSDetailRow
- DSInputType
- .initials
- _DSPalette
- test_image.py
- ._refresh_content_widths
- ._build_view
- TestPaletteable
- test_input_mask.py
- content_bounds
- TestShimmerAnimation
- TestInputGroupLayout
- test_style_role.py
- TestDSDialogActionRole
- TestCellKind
- test_status_bar.py
- test_maskable.py
- _DSAreaEdit
- test_size_mode.py
- HoverableHostSpy
- test_sidebar.py
- ds_paint_bar
- test_icon_size.py
- _DSBand
- TestSegmentedRequiredSelection
- TestTextStyle
- TestDSDetailListIdentifier
- .test_typing_past_maximum_is_locked
- stories/indicators/progress_bar.py
- _paint
- test_imageable.py
- tables/types.py
- TestPaletteRole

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
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/helpers/masks/test_mask_handler.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py
- `build()` --calls--> `DSAvatar`  [EXTRACTED]
  tests/components/avatars/test_avatar.py → src/mc_designsystem/components/avatars/avatar.py

## Import Cycles
- None detected.

## Communities (221 total, 114 thin omitted)

### Community 1 - "TestSnapshotCoverage"
Cohesion: 0.14
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.17
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.13
Nodes (9): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+1 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.10
Nodes (4): DSDialog, _form(), _form_error(), _submit()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "DSTextInput"
Cohesion: 0.09
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.07
Nodes (14): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), TestSelectStoryIds, baseline_path() (+6 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (5): DSColorTokens, DSIconStyle, DSLayoutTokens, _token(), DSShadows

### Community 19 - "DSStatCard"
Cohesion: 0.10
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

### Community 23 - "DSCheckbox"
Cohesion: 0.13
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.08
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "DSPalette"
Cohesion: 0.06
Nodes (12): _calendar_qss(), _DSCompleter, ds_scrollbar_style(), _orientation_style(), _view_qss(), ds_style_selector(), qss_color(), DSPalette (+4 more)

### Community 27 - "DSPaletteable"
Cohesion: 0.05
Nodes (13): _ink_center(), _measure_ink_center(), _status_icon(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon() (+5 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "components/__init__.py"
Cohesion: 0.08
Nodes (7): _story(), _focus_editor(), logo_image(), focus(), DSPendingStory, DSStory, DSStoryState

### Community 33 - "make"
Cohesion: 0.07
Nodes (4): make(), render(), TestButton, TestButtonPainting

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
Cohesion: 0.10
Nodes (9): DSDialogAction, make_dialog(), build(), TestDialogIdentifier, TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogWidth (+1 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 45 - "DSSectionHeader"
Cohesion: 0.12
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSIdentifiable"
Cohesion: 0.11
Nodes (4): _make_divider(), _style_divider(), DSIdentifiable, DSStyleRole

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 48 - "DSAreaInput"
Cohesion: 0.11
Nodes (6): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 49 - "make"
Cohesion: 0.06
Nodes (7): make(), TestBadge, TestBadgeBorder, make_notice(), TestNotice, TestNoticeTrailing, TestPaletteFromAccent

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
Cohesion: 0.09
Nodes (5): DSCircle, TestCircleIdentifier, TestDSCircle, _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.10
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "ds_set_style_role"
Cohesion: 0.07
Nodes (11): DSScrollArea, ds_scrollbar_setup(), DSScrollBar, ds_set_style_role(), TestScrollAreaBuild, big_table(), send_enter(), send_leave() (+3 more)

### Community 57 - ".from_icon"
Cohesion: 0.07
Nodes (8): DSNotice, build(), TestNoticeBackground, TestNoticeIdentifier, TestImageResolved, _button_row(), _notice(), _warning()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.15
Nodes (9): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+1 more)

### Community 63 - "DSOption"
Cohesion: 0.14
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.08
Nodes (9): pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff(), _relative() (+1 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (6): DSEmptyState, _style_for(), build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "_fonts.py"
Cohesion: 0.05
Nodes (13): read_asset(), DSFontFamily, DSFontFamilyToken, load_fonts(), DSPaletteRole, DSTextStyle, DSTypographyToken, DSTypographyTokens (+5 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.12
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 75 - "buttons/__init__.py"
Cohesion: 0.11
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "make"
Cohesion: 0.05
Nodes (20): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+12 more)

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
Cohesion: 0.06
Nodes (10): _DSDateEdit, DSDateInput, _to_qdate(), make(), build(), TestDateInput, TestDateInputIdentifier, _date_input() (+2 more)

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "mocks/__init__.py"
Cohesion: 0.12
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 86 - "DSContainer"
Cohesion: 0.11
Nodes (4): DSContainer, TestContainer, TestContainerIdentifier, _container()

### Community 87 - "DSTable"
Cohesion: 0.09
Nodes (6): DSTable, _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 99 - "DSBadge"
Cohesion: 0.12
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "ink_bounds"
Cohesion: 0.33
Nodes (3): _is_light(), TestButtonTextElision, ink_bounds()

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 105 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 112 - "test_segmented.py"
Cohesion: 0.23
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "components/tables/table.py"
Cohesion: 0.16
Nodes (7): _DSHeader, _header_font(), _header_height(), _line_height(), _text_color(), _text_width(), _wrapped_height()

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.08
Nodes (13): DSTableColumn, columns(), make(), build(), rows(), table(), TestTableColumnStyle, TestTableContent (+5 more)

### Community 125 - "DSBarChartItem"
Cohesion: 0.17
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "SignalRecorderMock"
Cohesion: 0.18
Nodes (9): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_() (+1 more)

### Community 131 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.16
Nodes (7): CallbackRecorderMock, alphas(), blink(), target(), positions(), shimmer(), target()

### Community 135 - "helpers/__init__.py"
Cohesion: 0.08
Nodes (6): DSContainerStyle, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifierPart

### Community 139 - "render"
Cohesion: 0.21
Nodes (4): TestDSProgressBarPainting, TestDSProgressBarShimmer, close(), render()

### Community 140 - "DSSizeMode"
Cohesion: 0.18
Nodes (3): _check_mode(), _check_mode(), DSSizeMode

### Community 143 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 144 - "stories/tables/table.py"
Cohesion: 0.14
Nodes (11): _build(), build(), _build_constrained(), build(), _stories_of(), _hover_month(), _hover_last(), _actions_cell() (+3 more)

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

### Community 153 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 169 - "._refresh_content_widths"
Cohesion: 0.38
Nodes (3): _as_badge(), _band_style(), _column_style()

### Community 170 - "._build_view"
Cohesion: 0.13
Nodes (3): _DSRowDelegate, _DSTableView, _row_height()

### Community 171 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 173 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 176 - "test_style_role.py"
Cohesion: 0.14
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 191 - "_DSBand"
Cohesion: 0.11
Nodes (3): _DSBand, _DSSlot, _pad_left()

### Community 202 - "tables/types.py"
Cohesion: 0.10
Nodes (7): _cell_text(), DSCellKind, DSTableBadge, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1297 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **114 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSButtonBase`, `helpers/__init__.py`, `DSDialog`, `Hashable`, `render`, `DSSizeMode`, `.__init__`, `tokens/__init__.py`, `DSStatCard`, `make_avatar`, `DSCheckbox`, `pyqt6_qtcore`, `dialogs/types.py`, `DSPaletteable`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSInputType`, `DSDialogAction`, `._build_view`, `TestPaletteable`, `components/status_bar/status_bar.py`, `DSSectionHeader`, `DSIdentifiable`, `DSButton`, `make`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `ds_set_style_role`, `_DSCheckboxItem`, `DSLabel`, `_DSBand`, `DSDetailList`, `DSEmptyState`, `._derived_palette`, `make`, `DSDateInput`, `DSSidebar`, `TestPaletteRole`, `_DSTableModel`, `DSContainer`, `_DSSegmentButton`, `make`, `_DSSearchDelegate`, `DSBarChart`, `ink_bounds`, `TestStatusType`, `with_alpha`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`, `DSTableColumn`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 61 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 61 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._
- **Why does `DSBarChart` connect `DSBarChart` to `DSSizeMode`, `components/__init__.py`, `DSIdentifiable`, `render`, `_DSBarChartCanvas`, `pyqt6_qtcore`, `DSPaletteable`, `.sizeHint`, `DSBarChartItem`, `.build`, `charts/types.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 29 inferred relationships involving `DSButton` (e.g. with `DSButtonState` and `DSButtonVisualState`) actually correct?**
  _`DSButton` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Should `TestSnapshotCoverage` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._