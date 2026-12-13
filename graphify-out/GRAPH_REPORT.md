# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 269 files · ~90,492 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .css 1, .ttf 1)

## Summary
- 4149 nodes · 9108 edges · 211 communities (110 shown, 101 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 748 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ed2792c1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- test_snapshot_coverage.py
- publish
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- ci.yml
- make
- DSDialog
- policies
- workflow-audit.yml
- Como contribuir
- DSTextInput
- Components available
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- pyqt6_qtgui
- DSStatCard
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- dialogs/__init__.py
- DSPalette
- tokens/__init__.py
- TestSelectInputSearch
- DSImage
- TestCheckbox
- DSStory
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- TestSelectInputOptions
- TestDSProgressBarShimmer
- DSDialogAction
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- components/dialogs/dialog.py
- DSSectionHeader
- qss_color
- DSButtonVisualState
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- make
- accept
- DSCircle
- DSInputGroup
- ds_scrollbar_style
- DSNotice
- _DSCheckboxItem
- render
- test_input_group.py
- DSLabel
- .from_pixmap
- .from_icon
- SignalRecorderMock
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
- buttons/__init__.py
- make_profile
- make
- TestIdentifiable
- make
- test_bar_chart.py
- DSDateInput
- test_base.py
- test_selectable.py
- api.py
- DSContainer
- DSTable
- _DSSegmentButton
- components/feedback/empty_state.py
- TestHoverable
- make
- DSOption
- with_imports
- TestSidebarHeader
- DSBarChart
- _DSSegmentLayout
- DSBadge
- ink_bounds
- make_rows
- motion/__init__.py
- component_pages.py
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- make
- DSCurrencySpec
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
- DSSidebar
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- DSBarChartItem
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_select_input.py
- TestSidebarSelection
- .blank
- on_modal
- mocks/__init__.py
- DSButtonBase
- DSIdentifiable
- DSImageLabel
- DSDigitSpec
- .__init__
- is_running
- _DSLoopAnimation
- DSInputValidator
- test_progress_bar.py
- stories/tables/table.py
- .__init__
- stories/buttons/button.py
- _DSBarChartCanvas
- make_avatar
- TestSlideAnimation
- DSIconLabel
- _DSWidgetSlot
- test_date_input.py
- TestSegmentedIndicator
- DSBarChartStyle
- test_component_docs.py
- TestBlinkAnimation
- baseline_path
- DSDetailRow
- DSInputType
- _DSPalette
- test_image.py
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- MC Design System
- TestPaletteable
- masks/types.py
- TestShimmerAnimation
- TestDSBarChartIdentifier
- dialogs/test_types.py
- TestCellKind
- test_status_bar.py
- test_maskable.py
- TestDSProgressBarIdentifier
- DSSlideAnimation
- HoverableHostSpy
- test_sidebar.py
- .__init__
- test_icon_size.py
- _DSBand
- .test_buttons_match_reference_option_rects_at_every_width
- components/__init__.py
- TestTextStyle
- _DSDateEdit
- TestDSDetailListIdentifier
- .test_typing_past_maximum_is_locked
- stories/indicators/progress_bar.py
- ds_paint_bar
- _DSTableModel
- _DSInputFrame
- _DSTableView
- TestTableDecoration
- TestSegmentedRequiredSelection

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 173 edges
2. `DSButton` - 74 edges
3. `DSImage` - 69 edges
4. `qss_color()` - 66 edges
5. `DSSelectInput` - 62 edges
6. `DSTable` - 60 edges
7. `DSIdentifiable` - 54 edges
8. `DSDialog` - 52 edges
9. `DSPaletteable` - 52 edges
10. `DSSegmented` - 51 edges

## Surprising Connections (you probably didn't know these)
- `Colors` --references--> `DSPalette`  [INFERRED]
  README.md → src/mc_designsystem/tokens/_palette.py
- `Components available` --references--> `DSAvatar`  [INFERRED]
  README.md → src/mc_designsystem/components/avatars/avatar.py
- `Components available` --references--> `DSAvatarProfile`  [INFERRED]
  README.md → src/mc_designsystem/components/avatars/avatar_profile.py
- `Components available` --references--> `DSBadge`  [INFERRED]
  README.md → src/mc_designsystem/components/badges/badge.py
- `Components available` --references--> `DSButton`  [INFERRED]
  README.md → src/mc_designsystem/components/buttons/button.py

## Import Cycles
- None detected.

## Communities (211 total, 101 thin omitted)

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.07
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (18): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+10 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.12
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

### Community 11 - "Como contribuir"
Cohesion: 0.11
Nodes (17): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Site de documentação, Snapshots no PR, Testes locais (+9 more)

### Community 12 - "DSTextInput"
Cohesion: 0.09
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 14 - "conftest.py"
Cohesion: 0.07
Nodes (14): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), TestSelectStoryIds, TestSnapshots (+6 more)

### Community 18 - "pyqt6_qtgui"
Cohesion: 0.05
Nodes (3): DSShadowConfig, TestColorSources, TestQssColor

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

### Community 23 - "DSCheckbox"
Cohesion: 0.13
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "DSPalette"
Cohesion: 0.06
Nodes (6): _DSSearchDelegate, DSPaletteable, DSPalette, TestPaletteRole, TestPaletteDefaults, TestPaletteDerived

### Community 27 - "tokens/__init__.py"
Cohesion: 0.05
Nodes (15): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSFontFamily (+7 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSStory"
Cohesion: 0.11
Nodes (3): _story(), DSStory, DSStoryState

### Community 33 - "make"
Cohesion: 0.07
Nodes (4): make(), render(), TestButton, TestButtonPainting

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "TestSelectInputOptions"
Cohesion: 0.12
Nodes (3): make(), build(), TestSelectInputOptions

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 39 - "DSDialogAction"
Cohesion: 0.17
Nodes (4): DSDialogAction, build(), make_dialog(), TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.10
Nodes (9): columns(), build(), rows(), table(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover (+1 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 45 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "qss_color"
Cohesion: 0.05
Nodes (15): _calendar_qss(), _make_divider(), _style_divider(), DSScrollArea, ds_set_style_role(), ds_style_selector(), DSStyleRole, DSColorTokens (+7 more)

### Community 48 - "DSAreaInput"
Cohesion: 0.05
Nodes (14): _check_mode(), _DSAreaEdit, DSAreaInput, _check_mode(), DSSizeMode, field_height(), host(), make() (+6 more)

### Community 49 - "make"
Cohesion: 0.06
Nodes (7): make(), TestBadge, TestBadgeBorder, make_notice(), TestNotice, TestNoticeTrailing, TestPaletteFromAccent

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
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "ds_scrollbar_style"
Cohesion: 0.07
Nodes (11): _DSCompleter, ds_scrollbar_setup(), ds_scrollbar_style(), DSScrollBar, _orientation_style(), send_enter(), send_leave(), TestScrollBarHover (+3 more)

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.13
Nodes (3): DSLabel, TestLabelIdentifier, _container()

### Community 62 - ".from_pixmap"
Cohesion: 0.13
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 63 - ".from_icon"
Cohesion: 0.17
Nodes (3): TestNoticeIdentifier, TestImageResolved, _notice()

### Community 64 - "SignalRecorderMock"
Cohesion: 0.16
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.09
Nodes (9): pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff(), _relative() (+1 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "test_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, _rewarm_icon_font(), TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, identified_dialog()

### Community 75 - "buttons/__init__.py"
Cohesion: 0.09
Nodes (5): DSButtonType, DSButtonWidth, load(), _button_row(), _warning()

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 77 - "make"
Cohesion: 0.05
Nodes (19): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+11 more)

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "make"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 80 - "test_bar_chart.py"
Cohesion: 0.19
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.15
Nodes (6): DSDateInput, build(), TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "test_base.py"
Cohesion: 0.14
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.07
Nodes (22): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+14 more)

### Community 86 - "DSContainer"
Cohesion: 0.12
Nodes (3): DSContainer, TestContainer, TestContainerIdentifier

### Community 87 - "DSTable"
Cohesion: 0.08
Nodes (8): _as_badge(), DSTable, _pad_left(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 89 - "components/feedback/empty_state.py"
Cohesion: 0.11
Nodes (3): DSContainerStyle, _style_for(), DSShadows

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "DSOption"
Cohesion: 0.13
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "ink_bounds"
Cohesion: 0.33
Nodes (3): _is_light(), TestButtonTextElision, ink_bounds()

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 103 - "component_pages.py"
Cohesion: 0.08
Nodes (14): without_images(), write_components(), _colors(), _swatches(), _type_sample(), _typography(), write_foundations(), _config() (+6 more)

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (7): DSButton, build(), TestButtonIdentifier, make_empty(), TestEmptyState, TestEmptyStateActions, _button()

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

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
Cohesion: 0.08
Nodes (17): _DSBarChartGeometry, _band_style(), _cell_text(), _column_style(), _DSHeader, _header_font(), _header_height(), _line_height() (+9 more)

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 120 - "DSSidebar"
Cohesion: 0.21
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "DSTableColumn"
Cohesion: 0.14
Nodes (6): DSTableColumn, big_table(), make(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 125 - "DSBarChartItem"
Cohesion: 0.15
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_select_input.py"
Cohesion: 0.22
Nodes (8): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_()

### Community 132 - "on_modal"
Cohesion: 0.19
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "mocks/__init__.py"
Cohesion: 0.16
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 135 - "DSIdentifiable"
Cohesion: 0.09
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 143 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 144 - "stories/tables/table.py"
Cohesion: 0.11
Nodes (9): _focus_editor(), _hover_month(), _hover_last(), _actions_cell(), _hover_second_row(), _widget_cells(), focus(), hover() (+1 more)

### Community 146 - "stories/buttons/button.py"
Cohesion: 0.43
Nodes (5): _build(), build(), _build_constrained(), build(), _stories_of()

### Community 148 - "make_avatar"
Cohesion: 0.17
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

### Community 153 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 163 - "baseline_path"
Cohesion: 0.12
Nodes (4): ComponentPages, slug(), TestComponentPages, baseline_path()

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 171 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 178 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 185 - "test_sidebar.py"
Cohesion: 0.13
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarItems, TestSidebarPalette

### Community 191 - "_DSBand"
Cohesion: 0.08
Nodes (3): _DSBand, _DSRowDelegate, _DSSlot

### Community 200 - "ds_paint_bar"
Cohesion: 0.16
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 202 - "_DSTableModel"
Cohesion: 0.08
Nodes (5): _DSTableModel, DSCellKind, DSTableBadge, DSTableRow, TestTableHighlight

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1347 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **101 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSIdentifiable`, `DSDialog`, `Hashable`, `.__init__`, `Components available`, `test_progress_bar.py`, `.__init__`, `DSStatCard`, `make_avatar`, `DSCheckbox`, `pyqt6_qtcore`, `tokens/__init__.py`, `.__init__`, `test_date_input.py`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSInputType`, `TestDSProgressBarShimmer`, `DSDialogAction`, `test_table.py`, `TestPaletteable`, `components/dialogs/dialog.py`, `DSSectionHeader`, `qss_color`, `DSAreaInput`, `make`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `ds_scrollbar_style`, `DSNotice`, `_DSCheckboxItem`, `.__init__`, `DSLabel`, `_DSBand`, `DSDetailList`, `_DSTableModel`, `buttons/__init__.py`, `_DSInputFrame`, `make`, `DSDateInput`, `.add_group`, `DSContainer`, `_DSSegmentButton`, `components/feedback/empty_state.py`, `make`, `DSBadge`, `ink_bounds`, `component_pages.py`, `TestStatusType`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 63 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `components/__init__.py`, `test_select_input.py`, `TestSelectInputOptions`, `Hashable`, `Components available`, `qss_color`, `._apply_identifier`, `pyqt6_qtcore`, `ds_scrollbar_style`, `_DSCombo`, `DSOption`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSProgressBar` be split into smaller, more focused modules?**
  _Cohesion score 0.06554621848739496 - nodes in this community are weakly interconnected._