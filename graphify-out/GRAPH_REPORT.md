# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 270 files · ~91,415 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .css 1, .ttf 1)

## Summary
- 4184 nodes · 9183 edges · 214 communities (112 shown, 102 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 751 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `dc615697`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- DSOption
- publish
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- __main__.py
- make
- DSDialog
- policies
- pipeline
- Como contribuir
- DSTextInput
- Components available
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
- dialogs/__init__.py
- ComponentPages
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
- test_select_input.py
- TestDSProgressBar
- make_dialog
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- DSStatusType
- DSSectionHeader
- DSPalette
- snapshot_report.py
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- DSScrollArea
- accept
- DSCircle
- DSInputGroup
- DSScrollBar
- DSNotice
- _DSCheckboxItem
- test_detail_list.py
- test_input_group.py
- DSLabel
- test_image.py
- select_story_ids
- SignalRecorderMock
- TestInputMask
- TestSnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- read_asset
- DSDialogModel
- DSButtonType
- make_profile
- DSContainer
- TestIdentifiable
- mocks/__init__.py
- render
- DSDateInput
- DSSidebar
- with_alpha
- test_selectable.py
- api.py
- DSTable
- _DSSegmentButton
- components/containers/container.py
- TestHoverable
- make
- make_empty
- SnapshotReport
- TestSidebarHeader
- _DSSearchDelegate
- _DSSegmentLayout
- DSBadge
- test_progress_bar.py
- test_bar_chart.py
- re
- component_pages.py
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- _DSRowDelegate
- DSCurrencySpec
- TestIcon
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
- helpers/__init__.py
- DSImageLabel
- DSDigitSpec
- DSBarChart
- TestPaletteable
- components/indicators/progress_bar.py
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- load_fonts
- .__init__
- _DSBarChartCanvas
- make_avatar
- TestSlideAnimation
- pyqt6_qtcore
- DSIconLabel
- _DSWidgetSlot
- make
- test_slide_animation.py
- TestSegmentedIndicator
- charts/types.py
- TestBlinkAnimation
- snapshot.py
- DSDetailRow
- DSInputType
- make
- content_bounds
- .from_icon
- MC Design System
- test_button.py
- masks/types.py
- TestShimmerAnimation
- .test_qss_color
- _DSTableModel
- dialogs/test_types.py
- TestCellKind
- make
- test_maskable.py
- SnapshotHost
- HoverableHostSpy
- test_sidebar.py
- _DSPalette
- TestDSProgressBarIdentifier
- .__init__
- test_icon_size.py
- stories/tables/table.py
- _DSBand
- TestSegmentedRequiredSelection
- foundation_pages.py
- TestTextStyle
- _DSDateEdit
- TestDSDetailListIdentifier
- .test_paste
- _paint
- tables/types.py
- _DSInputFrame
- TestSidebarItems
- .initials
- TestTableDecoration
- test_size_mode.py
- _DSTableView

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 174 edges
2. `DSButton` - 74 edges
3. `DSImage` - 69 edges
4. `qss_color()` - 69 edges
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

## Communities (214 total, 102 thin omitted)

### Community 1 - "DSOption"
Cohesion: 0.14
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.05
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.10
Nodes (11): click(), form(), build(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog() (+3 more)

### Community 6 - "__main__.py"
Cohesion: 0.06
Nodes (18): without_images(), write_components(), write_foundations(), _config(), _home(), main(), _wiki(), clone() (+10 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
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

### Community 14 - "conftest.py"
Cohesion: 0.14
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (10): DSColorTokens, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSShadowConfig, DSShadows, DSLabelStyle (+2 more)

### Community 19 - "DSStatCard"
Cohesion: 0.12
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

### Community 27 - "DSPaletteable"
Cohesion: 0.06
Nodes (7): icon_font(), _make_divider(), _style_divider(), DSPaletteable, ds_set_style_role(), DSStyleRole, DSIconSize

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
Cohesion: 0.06
Nodes (17): _story(), _build(), build(), _build_constrained(), build(), _stories_of(), _freeze(), _freeze_shimmer() (+9 more)

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.10
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.09
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.18
Nodes (3): make_dialog(), TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.09
Nodes (9): columns(), build(), rows(), table(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover (+1 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.22
Nodes (5): cursor(), key(), make(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 44 - "DSStatusType"
Cohesion: 0.11
Nodes (3): _status_icon(), DSStatusType, _bar()

### Community 45 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSPalette"
Cohesion: 0.05
Nodes (21): _calendar_qss(), ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), _DSHeader, _header_height(), _line_height(), _row_height() (+13 more)

### Community 47 - "snapshot_report.py"
Cohesion: 0.19
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (13): _check_mode(), _DSAreaEdit, DSAreaInput, DSSizeMode, field_height(), host(), make(), build() (+5 more)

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
Nodes (5): DSCircle, TestCircleIdentifier, TestDSCircle, _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.09
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSScrollBar"
Cohesion: 0.20
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 57 - "DSNotice"
Cohesion: 0.10
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.10
Nodes (4): DSLabel, build(), TestLabelIdentifier, _container()

### Community 62 - "test_image.py"
Cohesion: 0.06
Nodes (10): load(), png_path(), search(), source(), TestImageBlank, TestImageCache, TestImagePadded, TestImageSized (+2 more)

### Community 63 - "select_story_ids"
Cohesion: 0.21
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 64 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "TestSnapshotReport"
Cohesion: 0.25
Nodes (3): _png(), TestSnapshotReport, _relative()

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.08
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "read_asset"
Cohesion: 0.14
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 74 - "DSDialogModel"
Cohesion: 0.16
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, _confirm()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "DSContainer"
Cohesion: 0.09
Nodes (3): DSContainer, TestContainer, TestContainerIdentifier

### Community 78 - "TestIdentifiable"
Cohesion: 0.05
Nodes (12): ds_key_segment(), build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment (+4 more)

### Community 79 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 80 - "render"
Cohesion: 0.20
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "with_alpha"
Cohesion: 0.12
Nodes (4): with_alpha(), _token(), TestWithAlpha, TestPaletteDerived

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 87 - "DSTable"
Cohesion: 0.08
Nodes (9): _as_badge(), _band_style(), _check_mode(), _column_style(), DSTable, _header_font(), _pad_left(), _text_width() (+1 more)

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 99 - "DSBadge"
Cohesion: 0.10
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "test_progress_bar.py"
Cohesion: 0.10
Nodes (7): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarShimmer, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 103 - "component_pages.py"
Cohesion: 0.11
Nodes (5): ComponentDoc, parse(), with_imports(), TestParse, TestWithImports

### Community 105 - "DSButton"
Cohesion: 0.10
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 112 - "test_segmented.py"
Cohesion: 0.23
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "make"
Cohesion: 0.21
Nodes (3): enter(), make(), TestDSButtonBaseVisualState

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.15
Nodes (6): DSTableColumn, big_table(), make(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 125 - "DSBarChartItem"
Cohesion: 0.17
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "recheck.yml"
Cohesion: 0.14
Nodes (13): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+5 more)

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.16
Nodes (7): CallbackRecorderMock, alphas(), blink(), target(), positions(), shimmer(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "helpers/__init__.py"
Cohesion: 0.07
Nodes (5): ds_apply_part_name(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 140 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 141 - "components/indicators/progress_bar.py"
Cohesion: 0.07
Nodes (4): ds_paint_bar(), _DSLoopAnimation, DSShimmerAnimation, DSSlideAnimation

### Community 144 - "load_fonts"
Cohesion: 0.48
Nodes (3): load_fonts(), _fonts(), TestLoadFonts

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "pyqt6_qtcore"
Cohesion: 0.04
Nodes (8): _ink_center(), _measure_ink_center(), glyph(), paint_icon(), DSImageable, paint_drop_icon(), _DSCompleter, DSIcon

### Community 153 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 156 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 157 - "test_slide_animation.py"
Cohesion: 0.47
Nodes (3): positions(), slide(), target()

### Community 163 - "snapshot.py"
Cohesion: 0.05
Nodes (13): slug(), TestBuild, TestCatalog, TestComponentPages, TestFoundationPages, _public_widgets(), TestSnapshotCoverage, TestSnapshots (+5 more)

### Community 167 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 168 - ".from_icon"
Cohesion: 0.13
Nodes (5): TestNoticeBackground, TestImageBuild, TestImageResolved, _button_row(), _warning()

### Community 171 - "test_button.py"
Cohesion: 0.13
Nodes (6): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink(), ink_bounds()

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 178 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 180 - "make"
Cohesion: 0.17
Nodes (5): make(), build(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 190 - "stories/tables/table.py"
Cohesion: 0.31
Nodes (7): _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table(), _widget_cells()

### Community 193 - "foundation_pages.py"
Cohesion: 0.16
Nodes (5): _colors(), _swatches(), _type_sample(), _typography(), logo_image()

### Community 202 - "tables/types.py"
Cohesion: 0.12
Nodes (6): _cell_text(), DSCellKind, DSTableBadge, DSTableCell, DSTableRow, TestTableHighlight

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1362 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **102 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `.dark_brand`, `test_dialog.py`, `helpers/__init__.py`, `DSDialog`, `Hashable`, `DSBarChart`, `TestPaletteable`, `Components available`, `components/indicators/progress_bar.py`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `DSCheckbox`, `pyqt6_qtcore`, `DSPaletteable`, `make`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSDetailRow`, `DSInputType`, `make`, `make_dialog`, `test_table.py`, `test_button.py`, `DSStatusType`, `DSSectionHeader`, `DSAreaInput`, `_DSTableModel`, `make`, `DSBadgeSize`, `DSScrollArea`, `DSCircle`, `DSInputGroup`, `SnapshotHost`, `DSNotice`, `_DSCheckboxItem`, `.__init__`, `DSLabel`, `_DSBand`, `foundation_pages.py`, `DSStatusBar`, `DSEmptyState`, `DSButtonType`, `_DSInputFrame`, `DSContainer`, `DSDateInput`, `DSSidebar`, `with_alpha`, `_DSSegmentButton`, `components/containers/container.py`, `make`, `_DSSearchDelegate`, `DSBadge`, `test_progress_bar.py`, `TestStatusType`, `_DSRowDelegate`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 64 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 64 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSOption` be split into smaller, more focused modules?**
  _Cohesion score 0.14035087719298245 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSButtonBase`, `DSDialog`, `DSImageLabel`, `Components available`, `tokens/__init__.py`, `pyqt6_qtcore`, `DSPaletteable`, `components/__init__.py`, `_DSNavItemButton`, `.from_icon`, `DSAvatarProfile`, `DSNotice`, `test_image.py`, `foundation_pages.py`, `DSEmptyState`, `DSButtonType`, `mocks/__init__.py`, `DSDateInput`, `DSButton`, `DSAvatar`, `DSNavItem`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._