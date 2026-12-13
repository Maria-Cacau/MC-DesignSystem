# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 256 files · ~86,583 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 4014 nodes · 8805 edges · 225 communities (111 shown, 114 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 736 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9360fde4`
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
- pull_request_template.md
- DSTextInput
- Components available
- snapshot.py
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
- dialogs/types.py
- TestPaletteDefaults
- pyqt6_qtgui
- TestSelectInputSearch
- DSImage
- TestCheckbox
- story.py
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- TestSelectInputOptions
- test_progress_bar.py
- DSDialogAction
- test_table.py
- make
- DSSelectable
- bump
- DSStatusType
- components/__init__.py
- DSPalette
- DSButton
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- make
- accept
- DSCircle
- DSInputGroup
- qss_color
- DSNotice
- _DSCheckboxItem
- test_detail_list.py
- test_input_group.py
- DSLabel
- .from_pixmap
- .from_icon
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- read_asset
- DSDialogModel
- ._apply_width
- make_profile
- .dark_brand
- parametrize
- make
- render
- DSDateInput
- DSSidebar
- test_base.py
- test_selectable.py
- _DSTableModel
- DSContainer
- DSTable
- _DSSegmentButton
- components/buttons/button.py
- TestHoverable
- make
- test_area_input.py
- conftest.py
- TestSidebarHeader
- DSBarChart
- _DSSegmentLayout
- DSBadge
- test_button.py
- test_bar_chart.py
- snapshot_report.py
- TestStatusType
- make_empty
- MethodSpy
- test_style_role.py
- make
- DSCurrencySpec
- TestIcon
- test_package.py
- test_segmented.py
- TestTabsNative
- components/tables/table.py
- test_tabs.py
- DSMaskable
- test_input_validator.py
- TestTableIdentifier
- DSAvatar
- DSNavItem
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- TestDSBarChartItem
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- SignalRecorderMock
- TestSidebarSelection
- .blank
- on_modal
- mocks/__init__.py
- DSButtonBase
- ds_apply_part_name
- DSImageLabel
- DSDigitSpec
- render
- snapshot
- _DSLoopAnimation
- DSInputValidator
- painted_columns
- stories/inputs/text_input.py
- .__init__
- TestSidebarItems
- DSBarChartItem
- make_avatar
- TestSlideAnimation
- pyqt6_qtcore
- DSIconLabel
- _DSWidgetSlot
- make
- TestIdentifiable
- TestSegmentedIndicator
- DSBarChartStyle
- re
- TestBlinkAnimation
- baseline_path
- DSDetailRow
- DSInputType
- .initials
- _DSPalette
- test_image.py
- ._refresh_content_widths
- _DSRowDelegate
- TestPaletteable
- masks/types.py
- content_bounds
- TestShimmerAnimation
- TestInputGroupLayout
- test_identifiable.py
- TestDSDialogActionRole
- TestCellKind
- make
- test_maskable.py
- _DSAreaEdit
- DSSlideAnimation
- HoverableHostSpy
- test_sidebar.py
- ds_paint_bar
- .__init__
- test_icon_size.py
- _DSBand
- .test_buttons_match_reference_option_rects_at_every_width
- stories/avatars/avatar.py
- TestTextStyle
- _DSDateEdit
- TestDSDetailListIdentifier
- TestMaskHandler
- stories/indicators/progress_bar.py
- charts.py
- tables/__init__.py
- _DSInputFrame
- load_fonts
- IdentifiableHostMock
- TestIdentifierKeySegment
- test_palette_role.py
- test_blink_animation.py
- stories/tables/table.py
- _DSTableView
- stories/feedback/notice.py
- TestTableDecoration
- test_stat_card.py
- TestSegmentedRequiredSelection

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 172 edges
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

## Communities (225 total, 114 thin omitted)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.15
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.08
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (18): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+10 more)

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

### Community 13 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 14 - "snapshot.py"
Cohesion: 0.13
Nodes (5): TestSelectStoryIds, font_report(), main(), missing_ids(), select_story_ids()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (15): DSColorTokens, with_alpha(), DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, _token(), DSShadowConfig (+7 more)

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
Nodes (8): DSCheckbox, DSOption, TestCheckboxIdentifier, TestOption, TestSelectableOnWidgets, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 27 - "pyqt6_qtgui"
Cohesion: 0.05
Nodes (9): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSIcon (+1 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.08
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "story.py"
Cohesion: 0.11
Nodes (3): _story(), DSStory, DSStoryState

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.10
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "TestSelectInputOptions"
Cohesion: 0.10
Nodes (3): make(), build(), TestSelectInputOptions

### Community 38 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarIdentifier, TestDSProgressBarRepaint

### Community 39 - "DSDialogAction"
Cohesion: 0.10
Nodes (9): DSDialogAction, make_dialog(), build(), TestDialogIdentifier, TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogWidth (+1 more)

### Community 40 - "test_table.py"
Cohesion: 0.10
Nodes (8): columns(), build(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTablePalette

### Community 41 - "make"
Cohesion: 0.18
Nodes (5): cursor(), key(), make(), build(), type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "DSStatusType"
Cohesion: 0.12
Nodes (3): _status_icon(), DSStatusType, _bar()

### Community 45 - "components/__init__.py"
Cohesion: 0.09
Nodes (5): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, TestSizeMode, _header()

### Community 46 - "DSPalette"
Cohesion: 0.06
Nodes (9): _make_divider(), _style_divider(), DSPaletteable, DSIdentifiable, ds_set_style_role(), ds_style_selector(), DSStyleRole, DSPalette (+1 more)

### Community 47 - "DSButton"
Cohesion: 0.08
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 48 - "DSAreaInput"
Cohesion: 0.08
Nodes (9): _check_mode(), DSAreaInput, _check_mode(), DSSizeMode, build(), TestAreaInputIdentifier, _area(), _disabled() (+1 more)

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
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "qss_color"
Cohesion: 0.04
Nodes (18): _calendar_qss(), _DSCompleter, _DSSearchDelegate, DSScrollArea, ds_scrollbar_setup(), ds_scrollbar_style(), DSScrollBar, _orientation_style() (+10 more)

### Community 57 - "DSNotice"
Cohesion: 0.10
Nodes (3): DSNotice, build(), _notice()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.15
Nodes (9): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+1 more)

### Community 61 - "DSLabel"
Cohesion: 0.13
Nodes (3): DSLabel, TestLabelIdentifier, _label()

### Community 62 - ".from_pixmap"
Cohesion: 0.13
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 63 - ".from_icon"
Cohesion: 0.16
Nodes (3): TestNoticeBackground, TestNoticeIdentifier, TestImageResolved

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "read_asset"
Cohesion: 0.14
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 74 - "DSDialogModel"
Cohesion: 0.12
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 79 - "make"
Cohesion: 0.21
Nodes (3): enter(), make(), TestDSButtonBaseVisualState

### Community 80 - "render"
Cohesion: 0.22
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.15
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "test_base.py"
Cohesion: 0.14
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 84 - "test_selectable.py"
Cohesion: 0.24
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 86 - "DSContainer"
Cohesion: 0.11
Nodes (4): DSContainer, TestContainer, TestContainerIdentifier, _container()

### Community 87 - "DSTable"
Cohesion: 0.10
Nodes (7): DSTable, _pad_left(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 89 - "components/buttons/button.py"
Cohesion: 0.18
Nodes (4): DSButtonState, DSButtonVisualState, DSButtonType, DSButtonWidth

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 94 - "conftest.py"
Cohesion: 0.15
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 99 - "DSBadge"
Cohesion: 0.10
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "test_button.py"
Cohesion: 0.15
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 103 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 105 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "test_style_role.py"
Cohesion: 0.18
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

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
Cohesion: 0.11
Nodes (13): _DSBarChartGeometry, _DSHeader, _header_font(), _header_height(), _line_height(), _row_height(), _text_color(), _text_width() (+5 more)

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.14
Nodes (7): DSTableColumn, big_table(), make(), table(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "SignalRecorderMock"
Cohesion: 0.18
Nodes (9): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_() (+1 more)

### Community 133 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (8): CallbackRecorderMock, FontDatabaseMock, positions(), shimmer(), target(), positions(), slide(), target()

### Community 135 - "ds_apply_part_name"
Cohesion: 0.09
Nodes (7): DSContainerStyle, _style_for(), ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifierPart

### Community 139 - "render"
Cohesion: 0.21
Nodes (4): TestDSProgressBarPainting, TestDSProgressBarShimmer, close(), render()

### Community 140 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 143 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 144 - "stories/inputs/text_input.py"
Cohesion: 0.10
Nodes (11): _build(), build(), _build_constrained(), build(), _stories_of(), _focus_editor(), _hover_month(), _hover_last() (+3 more)

### Community 147 - "DSBarChartItem"
Cohesion: 0.18
Nodes (3): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 153 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 156 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 163 - "baseline_path"
Cohesion: 0.22
Nodes (3): pytest_collection_modifyitems(), TestSnapshots, baseline_path()

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 169 - "._refresh_content_widths"
Cohesion: 0.21
Nodes (5): _as_badge(), _band_style(), _cell_text(), _column_style(), DSTableBadge

### Community 171 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 173 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 180 - "make"
Cohesion: 0.17
Nodes (5): make(), build(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 202 - "tables/__init__.py"
Cohesion: 0.13
Nodes (3): DSCellKind, DSTableRow, TestTableHighlight

### Community 204 - "load_fonts"
Cohesion: 0.48
Nodes (3): load_fonts(), _fonts(), TestLoadFonts

### Community 212 - "test_blink_animation.py"
Cohesion: 0.47
Nodes (3): alphas(), blink(), target()

### Community 213 - "stories/tables/table.py"
Cohesion: 0.40
Nodes (3): _actions_cell(), _hover_second_row(), _widget_cells()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1304 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **114 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSButtonBase`, `ds_apply_part_name`, `DSDialog`, `Hashable`, `render`, `Components available`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `DSOption`, `pyqt6_qtcore`, `dialogs/types.py`, `TestPaletteDefaults`, `.__init__`, `pyqt6_qtgui`, `make`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSDetailRow`, `DSInputType`, `DSDialogAction`, `test_table.py`, `_DSRowDelegate`, `TestPaletteable`, `DSStatusType`, `DSAreaInput`, `make`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `qss_color`, `DSNotice`, `_DSCheckboxItem`, `.__init__`, `DSLabel`, `_DSBand`, `DSStatusBar`, `DSEmptyState`, `._apply_width`, `_DSInputFrame`, `.dark_brand`, `DSDateInput`, `DSSidebar`, `test_palette_role.py`, `_DSTableModel`, `DSContainer`, `_DSSegmentButton`, `components/buttons/button.py`, `make`, `DSBarChart`, `DSBadge`, `test_button.py`, `TestStatusType`, `make`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 62 inferred relationships involving `DSPalette` (e.g. with `Colors` and `DSStatusType`) actually correct?**
  _`DSPalette` has 62 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `SignalRecorderMock`, `TestSelectInputOptions`, `Hashable`, `components/__init__.py`, `Components available`, `DSPalette`, `DSDateInput`, `DSOption`, `qss_color`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSProgressBar` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._