# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 241 files · ~75,976 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3659 nodes · 8025 edges · 193 communities (101 shown, 92 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 661 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bfc9e31e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- story.py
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
- make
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
- dialogs/__init__.py
- with_alpha
- DSTable
- TestSelectInputSearch
- DSImage
- TestCheckbox
- pyqt6_qtcore
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- DSOption
- components/tables/table.py
- DSDialogAction
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- SignalRecorderMock
- pyqt6_qtwidgets
- DSContainer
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
- render
- test_input_group.py
- DSLabel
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
- _fonts.py
- DSDialogModel
- DSButtonWidth
- make_profile
- make
- TestIdentifiable
- test_bar_chart.py
- DSDateInput
- DSSidebar
- test_base.py
- test_selectable.py
- _DSTableModel
- DSSectionHeader
- _DSSegmentButton
- TestHoverable
- DSInputType
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- _DSSearchDelegate
- ._build_view
- _DSSegmentLayout
- DSBadgeSize
- components/dialogs/dialog.py
- DSBarChart
- _DSCheckboxItem
- TestStatusType
- .from_icon
- MethodSpy
- TestStyleRole
- _DSInputFrame
- masks/types.py
- TestIcon
- make
- test_segmented.py
- TestTabsNative
- tables/__init__.py
- test_tabs.py
- DSMaskable
- TestInputValidator
- TestTableIdentifier
- DSAvatar
- DSNavItem
- TestInputGroupSubmit
- _DSCombo
- DSInputMask
- TestSidebarHeader
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- TestDSDialogActionRole
- TestSidebarSelection
- TestPaletteable
- on_modal
- test_package.py
- DSButtonBase
- ds_apply_part_name
- ._refresh_content_widths
- DSDigitSpec
- test_icon_size.py
- .blank
- DSImageLabel
- DSInputValidator
- .__init__
- TestPaletteRole
- .__init__
- TestSidebarItems
- _DSDateEdit
- make_avatar
- DSPalette
- _DSPalette
- .__init__
- HoverableHostSpy
- .test_paste
- TestSegmentedIndicator
- TestCellKind
- content_bounds
- .test_qss_color
- test_image.py
- states.py
- _DSBand
- ds_scrollbar_style
- test_input_mask.py
- test_checkbox.py
- .test_buttons_match_reference_option_rects_at_every_width
- stories/inputs/text_input.py
- TestPaletteDefaults
- .initials
- test_maskable.py
- components/__init__.py
- TestTextStyle
- TestDSDetailListIdentifier
- TestSegmentedRequiredSelection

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
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSStatusBar`  [INFERRED]
  tests/components/status_bar/test_status_bar.py → src/mc_designsystem/components/status_bar/status_bar.py
- `build()` --calls--> `DSAvatar`  [EXTRACTED]
  tests/components/avatars/test_avatar.py → src/mc_designsystem/components/avatars/avatar.py

## Import Cycles
- None detected.

## Communities (193 total, 92 thin omitted)

### Community 1 - "story.py"
Cohesion: 0.12
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.07
Nodes (8): DSTextInput, TestTextInputIdentifier, build(), _disabled(), _error(), _filled(), _input(), _mono_number()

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
Cohesion: 0.08
Nodes (6): DSDialog, build(), TestDialogIdentifier, _form(), _form_error(), _submit()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "make"
Cohesion: 0.21
Nodes (3): enter(), make(), TestDSButtonBaseVisualState

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.11
Nodes (9): _icon_font_warmed(), pytest_collection_modifyitems(), pytest_runtest_makereport(), baseline_path(), font_report(), main(), missing_ids(), warm_up_icon_font() (+1 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (8): DSColorTokens, DSFontFamily, DSIconStyle, DSLayoutTokens, _token(), DSShadowConfig, DSShadows, DSTypographyTokens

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
Cohesion: 0.11
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.08
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "with_alpha"
Cohesion: 0.12
Nodes (3): with_alpha(), TestWithAlpha, TestPaletteDerived

### Community 27 - "DSTable"
Cohesion: 0.10
Nodes (8): _check_mode(), DSTable, DSTableColumn, big_table(), _column_highlight(), _columns(), _row_highlight(), _table()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "pyqt6_qtcore"
Cohesion: 0.10
Nodes (3): _story(), DSStory, DSStoryState

### Community 33 - "make"
Cohesion: 0.09
Nodes (4): make(), render(), TestButton, TestButtonPainting

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.10
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "DSOption"
Cohesion: 0.10
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 38 - "components/tables/table.py"
Cohesion: 0.11
Nodes (7): _DSBarChartGeometry, _text_color(), _view_qss(), DSPaletteRole, DSLabelStyle, DSTextStyle, DSTypographyToken

### Community 39 - "DSDialogAction"
Cohesion: 0.15
Nodes (5): DSDialogAction, build(), make_dialog(), TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "test_table.py"
Cohesion: 0.09
Nodes (11): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableColumns, TestTableContent (+3 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.22
Nodes (5): cursor(), key(), make(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "SignalRecorderMock"
Cohesion: 0.13
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 45 - "pyqt6_qtwidgets"
Cohesion: 0.08
Nodes (3): _DSCompleter, ds_scrollbar_setup(), TestScrollBarSetup

### Community 46 - "DSContainer"
Cohesion: 0.12
Nodes (3): DSContainer, TestContainer, TestContainerIdentifier

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (5): DSButton, DSButtonVisualState, build(), TestButtonIdentifier, build()

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (13): _check_mode(), _DSAreaEdit, DSAreaInput, DSSizeMode, field_height(), host(), make(), build() (+5 more)

### Community 49 - "make"
Cohesion: 0.07
Nodes (6): make(), TestBadge, TestBadgeBorder, make_notice(), TestNotice, TestPaletteFromAccent

### Community 50 - "DSAvatarProfile"
Cohesion: 0.15
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 51 - "DSBadge"
Cohesion: 0.11
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (5): DSCircle, TestCircleIdentifier, TestDSCircle, _dot(), _with_content()

### Community 56 - "DSScrollArea"
Cohesion: 0.10
Nodes (7): DSScrollArea, DSScrollBar, TestScrollAreaBuild, send_enter(), send_leave(), TestScrollBarHover, _scroll_area()

### Community 57 - "DSNotice"
Cohesion: 0.11
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 58 - "mocks/__init__.py"
Cohesion: 0.16
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (11): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+3 more)

### Community 61 - "DSLabel"
Cohesion: 0.13
Nodes (4): DSLabel, build(), TestLabelIdentifier, _container()

### Community 63 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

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
Cohesion: 0.11
Nodes (3): DSStatusBar, TestStatusBarIdentifier, _bar()

### Community 70 - "DSDetailList"
Cohesion: 0.11
Nodes (3): DSDetailList, DSDetailRow, TestDSDetailRow

### Community 71 - "DSEmptyState"
Cohesion: 0.12
Nodes (4): DSEmptyState, build(), TestEmptyStateIdentifier, _empty_state()

### Community 73 - "_fonts.py"
Cohesion: 0.08
Nodes (11): read_asset(), DSFontFamilyToken, load_fonts(), add(), _fonts(), image(), snapshot_host(), ReadAssetSpy (+3 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.11
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 75 - "DSButtonWidth"
Cohesion: 0.12
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "make"
Cohesion: 0.05
Nodes (19): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+11 more)

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (9): ds_key_segment(), build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment (+1 more)

### Community 80 - "test_bar_chart.py"
Cohesion: 0.09
Nodes (14): make(), build(), make_rows(), build(), numbered_items(), TestDSBarChart, TestDSBarChartHeight, TestDSBarChartIdentifier (+6 more)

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
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 86 - "DSSectionHeader"
Cohesion: 0.15
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 95 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 97 - "._build_view"
Cohesion: 0.10
Nodes (5): _DSHeader, _DSRowDelegate, _DSTableView, _pad_left(), _row_height()

### Community 100 - "components/dialogs/dialog.py"
Cohesion: 0.06
Nodes (13): _ink_center(), _measure_ink_center(), _status_icon(), DSIconLabel, glyph(), icon_font(), paint_icon(), paint_drop_icon() (+5 more)

### Community 101 - "DSBarChart"
Cohesion: 0.05
Nodes (8): _check_mode(), DSBarChart, _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, DSBarChartStyle, TestDSBarChartItem, TestDSBarChartStyle

### Community 105 - ".from_icon"
Cohesion: 0.21
Nodes (3): make_empty(), TestEmptyState, TestImageResolved

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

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
Cohesion: 0.23
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "tables/__init__.py"
Cohesion: 0.10
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 132 - "on_modal"
Cohesion: 0.20
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 135 - "ds_apply_part_name"
Cohesion: 0.09
Nodes (6): DSContainerStyle, _style_for(), ds_apply_part_name(), ds_part_name(), ds_unique_segments(), DSIdentifierPart

### Community 140 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 143 - ".__init__"
Cohesion: 0.29
Nodes (5): _header_font(), _header_height(), _line_height(), _text_width(), _wrapped_height()

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "DSPalette"
Cohesion: 0.05
Nodes (12): DSImageable, _calendar_qss(), _make_divider(), _style_divider(), DSPaletteable, DSIdentifiable, ds_set_style_role(), ds_style_selector() (+4 more)

### Community 164 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink(), ink_bounds()

### Community 170 - "_DSBand"
Cohesion: 0.12
Nodes (3): _band_style(), _DSBand, _DSSlot

### Community 171 - "ds_scrollbar_style"
Cohesion: 0.21
Nodes (4): ds_scrollbar_style(), _orientation_style(), TestScrollBarInComponents, TestScrollBarStyle

### Community 173 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 175 - "stories/inputs/text_input.py"
Cohesion: 0.11
Nodes (9): _build(), _stories_of(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover() (+1 more)

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1183 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **92 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `TestPaletteable`, `ds_apply_part_name`, `DSDialog`, `Hashable`, `.__init__`, `TestPaletteRole`, `.__init__`, `tokens/__init__.py`, `DSStatCard`, `make_avatar`, `DSCheckbox`, `.__init__`, `with_alpha`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `components/tables/table.py`, `DSDialogAction`, `test_table.py`, `_DSBand`, `ds_scrollbar_style`, `pyqt6_qtwidgets`, `DSContainer`, `DSAreaInput`, `make`, `TestPaletteDefaults`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSLabel`, `make`, `DSDetailList`, `DSEmptyState`, `DSButtonWidth`, `make`, `test_bar_chart.py`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `DSSectionHeader`, `_DSSegmentButton`, `DSInputType`, `_DSSearchDelegate`, `._build_view`, `DSBadgeSize`, `components/dialogs/dialog.py`, `DSBarChart`, `_DSCheckboxItem`, `TestStatusType`, `_DSInputFrame`, `test_tabs.py`, `DSAvatar`, `.__init__`?**
  _High betweenness centrality (0.097) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 57 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `story.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12105263157894737 - nodes in this community are weakly interconnected._
- **Why does `DSLoadingHandler` connect `DSLoadingHandler` to `make`, `pyqt6_qtwidgets`, `DSButton`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._