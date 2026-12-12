# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 241 files · ~76,760 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3682 nodes · 8079 edges · 199 communities (98 shown, 101 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 667 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `17c4bde1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- snapshot.py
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
- make_notice
- MC-DesignSystem
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- pyqt6_qtwidgets
- DSStatCard
- wiki-sync
- make
- DSLoadingHandler
- DSOption
- DSSelectInput
- dialogs/types.py
- with_alpha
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
- TestSelectInputOptions
- _DSPalette
- make_dialog
- DSTableBadge
- TestMaskHandler
- bump
- test_select_input.py
- DSContainer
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
- mocks/__init__.py
- test_detail_list.py
- test_input_group.py
- DSLabel
- .from_pixmap
- make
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
- DSButtonType
- make_profile
- make
- TestIdentifiable
- make
- test_bar_chart.py
- DSDateInput
- DSSidebar
- test_base.py
- test_selectable.py
- _DSTableModel
- ds_scrollbar_style
- _DSSegmentButton
- snapshot_report.py
- TestHoverable
- DSInputType
- select_story_ids
- TestBlinkAnimation
- TestSidebarHeader
- _DSSearchDelegate
- DSSelectable
- _DSSegmentLayout
- DSBadge
- tokens/__init__.py
- DSBarChartItem
- .from_accent
- TestStatusType
- make_empty
- MethodSpy
- TestStyleRole
- _DSInputFrame
- DSCurrencySpec
- TestIcon
- make
- test_segmented.py
- TestTabsNative
- tables/types.py
- test_tabs.py
- DSMaskable
- TestInputValidator
- DSTableColumn
- DSAvatar
- DSNavItem
- TestInputGroupSubmit
- content_bounds
- _DSCombo
- DSInputMask
- snapshot
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- ._enter_search
- TestSidebarSelection
- DSIconLabel
- on_modal
- test_package.py
- DSButtonBase
- helpers/__init__.py
- DSTable
- DSDigitSpec
- components/charts/bar_chart.py
- .blank
- DSImageLabel
- DSInputValidator
- components/tables/table.py
- TestPaletteRole
- .__init__
- TestSidebarItems
- _DSDateEdit
- make_avatar
- DSDetailRow
- DSPalette
- ._refresh_content_widths
- .__init__
- TestPaletteable
- .test_buttons_match_reference_option_rects_at_every_width
- .test_paste
- TestSegmentedIndicator
- is_running
- TestPaletteDefaults
- SnapshotHost
- .dark_brand
- .initials
- test_colors.py
- .from_icon
- DSButtonVisualState
- masks/types.py
- test_checkbox.py
- dialogs/test_types.py
- test_cell_kind.py
- TestTableColumns
- test_maskable.py
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- test_size_mode.py
- test_imageable.py
- items
- TestTableDecoration
- baseline_path
- test_icon_size.py
- TestSegmentedRequiredSelection
- TestTextStyle
- TestDSDetailListIdentifier

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 165 edges
2. `DSImage` - 68 edges
3. `qss_color()` - 66 edges
4. `DSSelectInput` - 61 edges
5. `DSButton` - 58 edges
6. `DSTable` - 54 edges
7. `DSIdentifiable` - 52 edges
8. `DSDialog` - 51 edges
9. `DSPaletteable` - 50 edges
10. `DSSegmented` - 50 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py
- `build()` --calls--> `DSStatusBar`  [INFERRED]
  tests/components/status_bar/test_status_bar.py → src/mc_designsystem/components/status_bar/status_bar.py
- `build()` --calls--> `DSAvatar`  [EXTRACTED]
  tests/components/avatars/test_avatar.py → src/mc_designsystem/components/avatars/avatar.py

## Import Cycles
- None detected.

## Communities (199 total, 101 thin omitted)

### Community 1 - "snapshot.py"
Cohesion: 0.09
Nodes (6): _public_widgets(), TestSnapshotCoverage, font_report(), main(), missing_ids(), component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.07
Nodes (9): DSTextInput, build(), TestTextInputIdentifier, build(), _disabled(), _error(), _filled(), _input() (+1 more)

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.12
Nodes (9): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+1 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (10): DSDialog, DSDialogAction, build(), TestDialogIdentifier, TestDSDialogAction, _confirm(), _form(), _form_error() (+2 more)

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
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.13
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 19 - "DSStatCard"
Cohesion: 0.05
Nodes (7): DSStatCard, DSSectionHeader, TestStatCard, TestStatCardIdentifier, TestSectionHeader, TestSectionHeaderIdentifier, _header()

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
Cohesion: 0.08
Nodes (7): DSCheckbox, DSOption, TestCheckboxIdentifier, TestOption, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.10
Nodes (6): DSSelectInput, build(), TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "with_alpha"
Cohesion: 0.11
Nodes (4): with_alpha(), _token(), TestWithAlpha, TestPaletteDerived

### Community 27 - "DSStatusType"
Cohesion: 0.12
Nodes (3): _status_icon(), DSStatusType, _bar()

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
Cohesion: 0.07
Nodes (13): _story(), _build(), _stories_of(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), logo_image() (+5 more)

### Community 33 - "make"
Cohesion: 0.08
Nodes (4): make(), render(), TestButton, TestButtonPainting

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 39 - "make_dialog"
Cohesion: 0.14
Nodes (5): make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogWidth

### Community 40 - "DSTableBadge"
Cohesion: 0.12
Nodes (9): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableContent, TestTableHeight (+1 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.20
Nodes (5): cursor(), key(), make(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "test_select_input.py"
Cohesion: 0.24
Nodes (8): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_()

### Community 46 - "DSContainer"
Cohesion: 0.06
Nodes (6): DSContainer, DSContainerStyle, _view_qss(), TestContainer, TestContainerIdentifier, _container()

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, build()

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (11): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, TestAreaInputIdentifier (+3 more)

### Community 49 - "make"
Cohesion: 0.13
Nodes (3): make(), TestBadge, TestBadgeBorder

### Community 50 - "DSAvatarProfile"
Cohesion: 0.15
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
Cohesion: 0.09
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSScrollArea"
Cohesion: 0.17
Nodes (4): DSScrollArea, TestScrollAreaBuild, TestScrollAreaPalette, _scroll_area()

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (3): DSNotice, build(), TestNoticeIdentifier

### Community 58 - "mocks/__init__.py"
Cohesion: 0.18
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.10
Nodes (4): DSLabel, DSLabelStyle, TestLabelIdentifier, _label()

### Community 62 - ".from_pixmap"
Cohesion: 0.11
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 63 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 64 - "SignalRecorderMock"
Cohesion: 0.16
Nodes (5): make(), TestTextInput, typed(), selected(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.15
Nodes (4): DSEmptyState, _style_for(), TestEmptyStateIdentifier, _empty_state()

### Community 72 - "DSHoverable"
Cohesion: 0.05
Nodes (6): _DSCheckboxItem, DSScrollBar, DSHoverable, send_enter(), send_leave(), TestScrollBarHover

### Community 73 - "test_fonts.py"
Cohesion: 0.10
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.14
Nodes (5): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _notice()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (5): DSButtonType, DSButtonWidth, load(), _button_row(), _warning()

### Community 77 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.10
Nodes (6): build(), make(), named(), Page, TestIdentifiable, TestIdentifierKeySegment

### Community 79 - "make"
Cohesion: 0.21
Nodes (3): enter(), make(), TestDSButtonBaseVisualState

### Community 80 - "test_bar_chart.py"
Cohesion: 0.09
Nodes (14): make(), build(), make_rows(), build(), numbered_items(), TestDSBarChart, TestDSBarChartHeight, TestDSBarChartIdentifier (+6 more)

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "test_base.py"
Cohesion: 0.16
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 86 - "ds_scrollbar_style"
Cohesion: 0.21
Nodes (3): ds_scrollbar_style(), TestScrollBarInComponents, TestScrollBarStyle

### Community 89 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 91 - "TestHoverable"
Cohesion: 0.11
Nodes (5): enter(), host(), leave(), TestHoverable, HoverableHostSpy

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (20): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSColorTokens (+12 more)

### Community 101 - "DSBarChartItem"
Cohesion: 0.07
Nodes (5): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 105 - "make_empty"
Cohesion: 0.33
Nodes (3): make_empty(), build(), TestEmptyState

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 112 - "test_segmented.py"
Cohesion: 0.23
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "tables/types.py"
Cohesion: 0.13
Nodes (4): DSCellKind, DSTableCell, DSTableRow, TestTableHighlight

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 118 - "DSTableColumn"
Cohesion: 0.15
Nodes (5): DSTableColumn, big_table(), TestTableIdentifier, _columns(), identified_table()

### Community 120 - "DSNavItem"
Cohesion: 0.18
Nodes (6): DSNavGroup, DSNavItem, sidebar(), TestSidebarIdentifier, with_header(), _groups()

### Community 122 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 125 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "DSIconLabel"
Cohesion: 0.13
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 133 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 135 - "helpers/__init__.py"
Cohesion: 0.08
Nodes (7): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifierPart, build(), IdentifiableHostMock

### Community 137 - "DSTable"
Cohesion: 0.13
Nodes (4): DSTable, _column_highlight(), _row_highlight(), _table()

### Community 139 - "components/charts/bar_chart.py"
Cohesion: 0.06
Nodes (8): _check_mode(), DSBarChart, _DSBarChartGeometry, DSBarChartStyle, _check_mode(), ds_scrollbar_setup(), DSSizeMode, TestScrollBarSetup

### Community 143 - "components/tables/table.py"
Cohesion: 0.07
Nodes (14): _band_style(), _check_mode(), _DSBand, _DSHeader, _DSRowDelegate, _DSTableView, _header_font(), _header_height() (+6 more)

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "DSPalette"
Cohesion: 0.06
Nodes (13): _calendar_qss(), _make_divider(), _style_divider(), DSPaletteable, _orientation_style(), _DSSlot, DSIdentifiable, ds_set_style_role() (+5 more)

### Community 155 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 168 - ".from_icon"
Cohesion: 0.09
Nodes (10): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, _notice() (+2 more)

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 173 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1186 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **101 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSButtonBase`, `helpers/__init__.py`, `DSDialog`, `Hashable`, `components/charts/bar_chart.py`, `make_notice`, `components/tables/table.py`, `TestPaletteRole`, `.__init__`, `make_avatar`, `DSOption`, `dialogs/types.py`, `.__init__`, `with_alpha`, `DSStatusType`, `TestPaletteable`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `SnapshotHost`, `.dark_brand`, `TestPaletteDefaults`, `make_dialog`, `.from_icon`, `DSContainer`, `make`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `DSLabel`, `make`, `DSStatusBar`, `DSDetailList`, `DSEmptyState`, `DSHoverable`, `DSButtonType`, `make`, `test_bar_chart.py`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `ds_scrollbar_style`, `_DSSegmentButton`, `DSInputType`, `_DSSearchDelegate`, `DSBadge`, `tokens/__init__.py`, `.from_accent`, `TestStatusType`, `_DSInputFrame`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 57 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `snapshot.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08866995073891626 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `._enter_search`, `.empty_message`, `.option_rect`, `.open_popup`, `TestSelectInputOptions`, `helpers/__init__.py`, `Hashable`, `components/charts/bar_chart.py`, `.browse_max_items`, `test_select_input.py`, `.set_options`, `ds_scrollbar_style`, `DSOption`, `DSPalette`, `_DSCombo`, `components/__init__.py`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._