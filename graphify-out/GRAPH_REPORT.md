# Graph Report - MC-DesignSystem  (2026-12-14)

## Corpus Check
- 277 files · ~94,819 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .css 1, .ttf 1)

## Summary
- 4322 nodes · 9545 edges · 244 communities (116 shown, 128 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 781 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `84991f1b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- pyqt6_qtcore
- publish
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- component_pages.py
- make
- DSDialog
- policies
- pipeline
- Como contribuir
- DSTextInput
- Components available
- ds_apply_part_name
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- dialogs/__init__.py
- ComponentPages
- write_wiki
- TestSelectInputSearch
- DSImage
- TestCheckbox
- story.py
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- test_select_input.py
- TestDSProgressBarShimmer
- make_dialog
- rows
- TestMaskHandler
- DSSelectable
- bump
- DSStatusType
- DSSectionHeader
- DSPalette
- DSStatCard
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- DSScrollArea
- accept
- DSCircle
- DSInputGroup
- stories/inputs/text_input.py
- DSNotice
- test_detail_list.py
- test_input_group.py
- DSLabel
- .blank
- DSImageLabel
- SignalRecorderMock
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- conftest.py
- DSDialogModel
- DSButtonType
- make_profile
- DSContainer
- TestIdentifiable
- mocks/__init__.py
- test_bar_chart.py
- DSDateInput
- DSSidebar
- frames
- test_selectable.py
- api.py
- DSOption
- DSTable
- _DSSegmentButton
- test_story_code.py
- TestHoverable
- make
- make_empty
- .from_pixmap
- _DSCheckboxItem
- _DSSearchDelegate
- DSBarChart
- _DSSegmentLayout
- DSBadge
- test_area_input.py
- make_rows
- test_snapshot_coverage.py
- inspect
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- _DSBand
- masks/types.py
- TestIcon
- tables/types.py
- test_segmented.py
- TestTabsNative
- make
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
- .dark_brand
- TestSidebarSelection
- recheck.yml
- on_modal
- CallbackRecorderMock
- DSButtonBase
- qss_color
- test_progress_bar.py
- with_imports
- DSDigitSpec
- DSSizeMode
- DSStory
- _DSLoopAnimation
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- parse
- .__init__
- _DSBarChartCanvas
- make_avatar
- TestSlideAnimation
- _Clock
- components/feedback/empty_state.py
- DSIconLabel
- test_widget_slot.py
- DSScrollBar
- make
- .initials
- TestSegmentedIndicator
- DSBarChartStyle
- DSButtonVisualState
- TestBlinkAnimation
- snapshot.py
- DSDetailRow
- DSInputType
- make
- test_package.py
- .from_icon
- stories/tables/table.py
- MC Design System
- select_story_ids
- test_input_mask.py
- TestShimmerAnimation
- .test_qss_color
- _DSTableModel
- dialogs/test_types.py
- TestCellKind
- make
- components/__init__.py
- test_sidebar.py
- _DSPalette
- .__init__
- test_icon_size.py
- _DSTableView
- _DSSlot
- TestSegmentedRequiredSelection
- TestTextStyle
- _DSDateEdit
- TestDSDetailListIdentifier
- .test_paste
- _paint
- components/tables/table.py
- _DSInputFrame
- TestSelectableOnWidgets
- TestSidebarItems
- TestDSBarChartIdentifier
- _DSWidgetSlot
- test_checkbox.py
- TestTableDecoration
- TestDSProgressBarIdentifier
- test_size_mode.py
- is_running
- stories/avatars/avatar.py
- stories/buttons/button.py
- ds_paint_bar
- HoverableHostSpy
- test_blink_animation.py
- test_slide_animation.py
- _DSAreaEdit
- TestTableColumns
- stories/feedback/notice.py
- stories/indicators/progress_bar.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 175 edges
2. `DSButton` - 74 edges
3. `DSImage` - 70 edges
4. `qss_color()` - 69 edges
5. `DSSelectInput` - 62 edges
6. `DSTable` - 60 edges
7. `DSIdentifiable` - 54 edges
8. `DSDialog` - 52 edges
9. `DSPaletteable` - 52 edges
10. `DSSegmented` - 52 edges

## Surprising Connections (you probably didn't know these)
- `Colors` --references--> `DSPalette`  [INFERRED]
  README.md → src/mc_designsystem/tokens/_palette.py
- `Site de documentação` --references--> `DSMotionStory`  [INFERRED]
  CONTRIBUTING.md → tests/support/story.py
- `Components available` --references--> `DSAvatar`  [INFERRED]
  README.md → src/mc_designsystem/components/avatars/avatar.py
- `Components available` --references--> `DSAvatarProfile`  [INFERRED]
  README.md → src/mc_designsystem/components/avatars/avatar_profile.py
- `Components available` --references--> `DSBadge`  [INFERRED]
  README.md → src/mc_designsystem/components/badges/badge.py

## Import Cycles
- None detected.

## Communities (244 total, 128 thin omitted)

### Community 1 - "pyqt6_qtcore"
Cohesion: 0.05
Nodes (3): _DSCompleter, ds_scrollbar_setup(), TestScrollBarSetup

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.17
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.10
Nodes (11): click(), form(), build(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog() (+3 more)

### Community 6 - "component_pages.py"
Cohesion: 0.06
Nodes (17): without_images(), write_components(), ComponentDoc, _colors(), _swatches(), _type_sample(), _typography(), write_foundations() (+9 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (9): DSDialog, DSDialogAction, build(), TestDialogIdentifier, _form(), _form_error(), _notice(), _submit() (+1 more)

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "pipeline"
Cohesion: 0.09
Nodes (22): jobs, pipeline, name, on, pull_request, permissions, actions, contents (+14 more)

### Community 11 - "Como contribuir"
Cohesion: 0.11
Nodes (17): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Site de documentação, Snapshots no PR, Testes locais (+9 more)

### Community 12 - "DSTextInput"
Cohesion: 0.07
Nodes (8): DSTextInput, TestTextInputIdentifier, build(), _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 14 - "ds_apply_part_name"
Cohesion: 0.08
Nodes (9): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifierPart, build(), Page, TestIdentifierKeySegment (+1 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (7): DSColorTokens, DSIconStyle, DSLayoutTokens, _token(), DSShadowConfig, DSShadows, TestWithAlpha

### Community 19 - "story_code.py"
Cohesion: 0.06
Nodes (21): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+13 more)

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
Cohesion: 0.11
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.08
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 27 - "write_wiki"
Cohesion: 0.10
Nodes (11): call(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki(), root() (+3 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "story.py"
Cohesion: 0.16
Nodes (3): _story(), DSPendingStory, DSStoryState

### Community 33 - "make"
Cohesion: 0.06
Nodes (7): _is_light(), make(), render(), TestButton, TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.16
Nodes (10): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+2 more)

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 40 - "rows"
Cohesion: 0.17
Nodes (4): rows(), TestTableContent, TestTableHeight, TestTableHover

### Community 41 - "TestMaskHandler"
Cohesion: 0.22
Nodes (5): cursor(), key(), make(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 44 - "DSStatusType"
Cohesion: 0.12
Nodes (3): _status_icon(), DSStatusType, _bar()

### Community 45 - "DSSectionHeader"
Cohesion: 0.12
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSPalette"
Cohesion: 0.06
Nodes (12): ds_scrollbar_style(), _orientation_style(), _view_qss(), DSPalette, TestScrollAreaPalette, TestScrollBarInComponents, TestScrollBarStyle, TestTablePalette (+4 more)

### Community 47 - "DSStatCard"
Cohesion: 0.11
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.12
Nodes (6): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 49 - "make"
Cohesion: 0.06
Nodes (7): make(), TestBadge, TestBadgeBorder, make_notice(), TestNotice, TestNoticeTrailing, TestPaletteFromAccent

### Community 50 - "DSAvatarProfile"
Cohesion: 0.13
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "DSScrollArea"
Cohesion: 0.10
Nodes (7): DSScrollArea, foreground(), make(), build(), TestInputBase, TestScrollAreaBuild, _scroll_area()

### Community 53 - "accept"
Cohesion: 0.12
Nodes (15): if, permissions, secrets, uses, types, jobs, accept, name (+7 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.09
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "stories/inputs/text_input.py"
Cohesion: 0.11
Nodes (9): _focus_editor(), _hover_month(), _hover_last(), focus(), hover(), _drag(), _point_at(), _press() (+1 more)

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 64 - "SignalRecorderMock"
Cohesion: 0.16
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.11
Nodes (7): pytest_collection_modifyitems(), pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (3): DSStatusBar, build(), TestStatusBarIdentifier

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "conftest.py"
Cohesion: 0.06
Nodes (16): read_asset(), load_fonts(), add(), _fonts(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host() (+8 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.16
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, _confirm()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "DSContainer"
Cohesion: 0.10
Nodes (4): DSContainer, TestContainer, TestContainerIdentifier, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.15
Nodes (4): build(), make(), named(), TestIdentifiable

### Community 79 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (5): image_widget(), ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "test_bar_chart.py"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.15
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.17
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "frames"
Cohesion: 0.12
Nodes (6): frames(), record(), _changed(), _story(), TestMotion, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "DSOption"
Cohesion: 0.09
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 87 - "DSTable"
Cohesion: 0.11
Nodes (3): _check_mode(), DSTable, _pad_left()

### Community 89 - "test_story_code.py"
Cohesion: 0.16
Nodes (8): story_code(), _draw(), _run(), _story(), TestStoryCode, _with_code(), build(), component_slug()

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_pixmap"
Cohesion: 0.11
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 105 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 106 - "MethodSpy"
Cohesion: 0.14
Nodes (5): TestImageable, palette_case(), make(), TestPaletteable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "tables/types.py"
Cohesion: 0.09
Nodes (9): _as_badge(), _band_style(), _cell_text(), _column_style(), DSCellKind, DSTableBadge, DSTableCell, DSTableRow (+1 more)

### Community 112 - "test_segmented.py"
Cohesion: 0.23
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "make"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.12
Nodes (9): DSTableColumn, big_table(), columns(), make(), build(), table(), TestTableColumnStyle, TestTableWidgetCells (+1 more)

### Community 125 - "DSBarChartItem"
Cohesion: 0.13
Nodes (4): _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "recheck.yml"
Cohesion: 0.14
Nodes (13): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+5 more)

### Community 132 - "on_modal"
Cohesion: 0.12
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.23
Nodes (4): CallbackRecorderMock, positions(), shimmer(), target()

### Community 135 - "qss_color"
Cohesion: 0.07
Nodes (10): _make_divider(), _style_divider(), DSPaletteable, DSIdentifiable, ds_set_style_role(), ds_style_selector(), DSStyleRole, qss_color() (+2 more)

### Community 136 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 139 - "DSSizeMode"
Cohesion: 0.14
Nodes (3): _check_mode(), _check_mode(), DSSizeMode

### Community 141 - "_DSLoopAnimation"
Cohesion: 0.11
Nodes (3): _DSLoopAnimation, DSShimmerAnimation, DSSlideAnimation

### Community 144 - "parse"
Cohesion: 0.15
Nodes (4): slug(), parse(), TestParse, TestComponentPages

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "components/feedback/empty_state.py"
Cohesion: 0.04
Nodes (14): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, _calendar_qss(), paint_drop_icon() (+6 more)

### Community 153 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "DSScrollBar"
Cohesion: 0.20
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 156 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 163 - "snapshot.py"
Cohesion: 0.11
Nodes (7): repo(), report(), TestSnapshots, baseline_path(), font_report(), main(), missing_ids()

### Community 166 - "make"
Cohesion: 0.23
Nodes (3): make(), build(), TestLabel

### Community 167 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 168 - ".from_icon"
Cohesion: 0.08
Nodes (9): TestNoticeBackground, png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted (+1 more)

### Community 169 - "stories/tables/table.py"
Cohesion: 0.27
Nodes (8): _actions_cell(), _column_highlight(), _column_style(), _columns(), _hover_second_row(), _row_highlight(), _table(), _widget_cells()

### Community 178 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "test_sidebar.py"
Cohesion: 0.13
Nodes (8): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarHeader, TestSidebarPalette, with_header()

### Community 202 - "components/tables/table.py"
Cohesion: 0.06
Nodes (13): _DSBarChartGeometry, DSContainerStyle, _style_for(), _DSHeader, _header_font(), _header_height(), _line_height(), _row_height() (+5 more)

### Community 211 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 218 - "stories/buttons/button.py"
Cohesion: 0.39
Nodes (6): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of()

### Community 225 - "test_blink_animation.py"
Cohesion: 0.47
Nodes (3): alphas(), blink(), target()

### Community 226 - "test_slide_animation.py"
Cohesion: 0.47
Nodes (3): positions(), slide(), target()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1405 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **128 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `pyqt6_qtcore`, `.dark_brand`, `on_modal`, `test_dialog.py`, `component_pages.py`, `qss_color`, `DSDialog`, `test_progress_bar.py`, `DSSizeMode`, `Components available`, `_DSLoopAnimation`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `components/feedback/empty_state.py`, `make`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSInputType`, `TestDSProgressBarShimmer`, `make`, `DSStatusType`, `DSSectionHeader`, `DSStatCard`, `_DSTableModel`, `make`, `DSBadgeSize`, `DSScrollArea`, `DSCircle`, `DSInputGroup`, `DSNotice`, `Hashable`, `.__init__`, `DSLabel`, `DSStatusBar`, `DSDetailList`, `DSEmptyState`, `components/tables/table.py`, `DSButtonType`, `_DSInputFrame`, `DSContainer`, `DSDateInput`, `DSSidebar`, `frames`, `DSOption`, `_DSSegmentButton`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `DSBadge`, `TestStatusType`, `MethodSpy`, `_DSBand`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 65 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 65 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `pyqt6_qtcore` be split into smaller, more focused modules?**
  _Cohesion score 0.05198537095088819 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSButtonBase`, `qss_color`, `DSDialog`, `Components available`, `story_code.py`, `components/feedback/empty_state.py`, `_DSNavItemButton`, `.from_icon`, `DSAvatarProfile`, `components/__init__.py`, `DSNotice`, `.blank`, `DSImageLabel`, `DSEmptyState`, `DSButtonType`, `DSDateInput`, `stories/avatars/avatar.py`, `.from_pixmap`, `DSButton`, `DSAvatar`, `DSNavItem`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._