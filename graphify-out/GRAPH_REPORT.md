# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 241 files · ~75,587 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3646 nodes · 7995 edges · 199 communities (100 shown, 99 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 656 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `624dbc95`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- TestSnapshotCoverage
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
- DSContainer
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- dialogs/types.py
- with_alpha
- DSTable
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
- make_notice
- make_dialog
- DSTableBadge
- TestMaskHandler
- DSSelectable
- bump
- test_select_input.py
- pyqt6_qtwidgets
- TestTableHighlight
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
- test_blink_animation.py
- render
- test_input_group.py
- DSLabel
- test_image.py
- snapshot_report.py
- SignalRecorderMock
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- load_fonts
- DSDialogModel
- DSButtonWidth
- make_profile
- make
- TestIdentifiable
- snapshot
- test_bar_chart.py
- DSDateInput
- DSSidebar
- mocks/__init__.py
- test_selectable.py
- _DSTableModel
- DSSectionHeader
- _DSSegmentButton
- DSStatusType
- LoadingHandlerSpy
- TestHoverable
- DSInputType
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- _DSSearchDelegate
- ._build_view
- _DSSegmentLayout
- DSBadgeSize
- pyqt6_qtgui
- DSBarChart
- snapshot.py
- _DSCheckboxItem
- TestStatusType
- make_empty
- MethodSpy
- TestStyleRole
- _DSInputFrame
- masks/types.py
- TestIcon
- make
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
- DSDetailRow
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
- TestComponentsRender
- DSButtonBase
- components/cards/stat_card.py
- ._refresh_content_widths
- DSDigitSpec
- test_icon_size.py
- .blank
- DSImageLabel
- DSInputValidator
- .dark_brand
- TestPaletteRole
- .__init__
- TestSidebarItems
- .from_icon
- make_avatar
- .from_accent
- helpers/__init__.py
- _DSPalette
- is_running
- HoverableHostSpy
- .test_paste
- TestSegmentedIndicator
- test_identifiable.py
- test_area_input.py
- TestCellKind
- DSSizeMode
- content_bounds
- DSScrollBar
- .__init__
- DSBarChartItem
- details.py
- states.py
- _DSSlot
- DSPalette
- test_input_mask.py
- test_checkbox.py
- .test_buttons_match_reference_option_rects_at_every_width
- stories/inputs/text_input.py
- TestPaletteDefaults
- .initials
- TestMaskable
- TestTableDecoration
- test_size_mode.py
- TestTextStyle
- _DSAreaEdit
- _DSTableView
- TestSelectableOnWidgets
- TestDSBarChartStyle
- test_imageable.py
- TestDSDetailListIdentifier
- TestSegmentedRequiredSelection

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 164 edges
2. `DSImage` - 68 edges
3. `qss_color()` - 62 edges
4. `DSSelectInput` - 61 edges
5. `DSButton` - 56 edges
6. `DSTable` - 54 edges
7. `DSIdentifiable` - 52 edges
8. `DSDialog` - 51 edges
9. `DSPaletteable` - 50 edges
10. `DSSegmented` - 50 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSNotice`  [INFERRED]
  tests/components/feedback/test_notice.py → src/mc_designsystem/components/feedback/notice.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py

## Import Cycles
- None detected.

## Communities (199 total, 99 thin omitted)

### Community 1 - "TestSnapshotCoverage"
Cohesion: 0.13
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.08
Nodes (3): DSTextInput, TestTextInputIdentifier, build()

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

### Community 12 - "make"
Cohesion: 0.21
Nodes (3): enter(), make(), TestDSButtonBaseVisualState

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.13
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (10): DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSShadowConfig, DSShadows, DSLabelStyle, DSTypographyToken (+2 more)

### Community 19 - "DSContainer"
Cohesion: 0.06
Nodes (7): DSStatCard, DSContainer, TestStatCard, TestStatCardIdentifier, TestContainer, TestContainerIdentifier, _container()

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.15
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 23 - "DSCheckbox"
Cohesion: 0.12
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.07
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "with_alpha"
Cohesion: 0.11
Nodes (6): DSColorTokens, with_alpha(), _token(), TestColorSources, TestQssColor, TestWithAlpha

### Community 27 - "DSTable"
Cohesion: 0.09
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

### Community 31 - "components/__init__.py"
Cohesion: 0.07
Nodes (12): _story(), _build(), _stories_of(), _hover_month(), _hover_last(), _hover_second_row(), logo_image(), focus() (+4 more)

### Community 33 - "make"
Cohesion: 0.09
Nodes (4): make(), render(), TestButton, TestButtonPainting

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "DSOption"
Cohesion: 0.09
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 38 - "make_notice"
Cohesion: 0.21
Nodes (3): make_notice(), build(), TestNotice

### Community 39 - "make_dialog"
Cohesion: 0.14
Nodes (5): make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogWidth

### Community 40 - "DSTableBadge"
Cohesion: 0.10
Nodes (10): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableColumns, TestTableContent (+2 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.22
Nodes (5): cursor(), key(), make(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "test_select_input.py"
Cohesion: 0.16
Nodes (10): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+2 more)

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, build()

### Community 48 - "DSAreaInput"
Cohesion: 0.11
Nodes (6): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 50 - "DSAvatarProfile"
Cohesion: 0.12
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

### Community 55 - "DSInputGroup"
Cohesion: 0.09
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSScrollArea"
Cohesion: 0.17
Nodes (4): DSScrollArea, TestScrollAreaBuild, TestScrollAreaPalette, _scroll_area()

### Community 58 - "test_blink_animation.py"
Cohesion: 0.23
Nodes (4): CallbackRecorderMock, alphas(), blink(), target()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 62 - "test_image.py"
Cohesion: 0.13
Nodes (6): png_path(), search(), source(), TestImageCache, TestImagePadded, TestImageSized

### Community 63 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 64 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (3): DSStatusBar, TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.15
Nodes (4): DSEmptyState, _style_for(), TestEmptyStateIdentifier, _empty_state()

### Community 73 - "load_fonts"
Cohesion: 0.11
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.14
Nodes (5): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _notice()

### Community 75 - "DSButtonWidth"
Cohesion: 0.11
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.09
Nodes (7): build(), make(), build(), named(), TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 80 - "test_bar_chart.py"
Cohesion: 0.09
Nodes (14): make(), build(), make_rows(), build(), numbered_items(), TestDSBarChart, TestDSBarChartHeight, TestDSBarChartIdentifier (+6 more)

### Community 81 - "DSDateInput"
Cohesion: 0.06
Nodes (10): _DSDateEdit, DSDateInput, _to_qdate(), make(), build(), TestDateInput, TestDateInputIdentifier, _date_input() (+2 more)

### Community 82 - "DSSidebar"
Cohesion: 0.12
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 86 - "DSSectionHeader"
Cohesion: 0.13
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 90 - "LoadingHandlerSpy"
Cohesion: 0.12
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 93 - "select_story_ids"
Cohesion: 0.23
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 95 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 97 - "._build_view"
Cohesion: 0.11
Nodes (7): _DSHeader, _DSRowDelegate, _header_font(), _header_height(), _pad_left(), _row_height(), _view_qss()

### Community 100 - "pyqt6_qtgui"
Cohesion: 0.06
Nodes (12): _ink_center(), _measure_ink_center(), DSIconLabel, glyph(), icon_font(), paint_icon(), _calendar_qss(), paint_drop_icon() (+4 more)

### Community 101 - "DSBarChart"
Cohesion: 0.08
Nodes (3): DSBarChart, _DSBarChartGeometry, DSBarChartStyle

### Community 102 - "snapshot.py"
Cohesion: 0.13
Nodes (6): TestSnapshots, baseline_path(), font_report(), main(), missing_ids(), SnapshotHost

### Community 105 - "make_empty"
Cohesion: 0.33
Nodes (3): make_empty(), build(), TestEmptyState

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

### Community 114 - "components/tables/table.py"
Cohesion: 0.08
Nodes (11): _band_style(), _DSBand, _line_height(), _text_color(), _text_width(), _wrapped_height(), DSCellKind, DSTableCell (+3 more)

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 119 - "DSAvatar"
Cohesion: 0.13
Nodes (3): DSAvatar, build(), TestAvatarIdentifier

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 133 - "TestComponentsRender"
Cohesion: 0.22
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 140 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 147 - ".from_icon"
Cohesion: 0.14
Nodes (3): TestNoticeIdentifier, TestImageBuild, TestImageResolved

### Community 152 - "helpers/__init__.py"
Cohesion: 0.05
Nodes (13): DSImageable, DSPaletteable, _orientation_style(), ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable (+5 more)

### Community 161 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 163 - "DSSizeMode"
Cohesion: 0.21
Nodes (3): _check_mode(), _check_mode(), DSSizeMode

### Community 164 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 165 - "DSScrollBar"
Cohesion: 0.20
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 167 - "DSBarChartItem"
Cohesion: 0.15
Nodes (4): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem

### Community 168 - "details.py"
Cohesion: 0.28
Nodes (3): TestImageTinted, ink(), ink_bounds()

### Community 171 - "DSPalette"
Cohesion: 0.09
Nodes (6): ds_scrollbar_style(), DSPalette, TestScrollBarInComponents, TestScrollBarStyle, TestTablePalette, TestPaletteDerived

### Community 173 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 175 - "stories/inputs/text_input.py"
Cohesion: 0.39
Nodes (6): _disabled(), _error(), _filled(), _focus_editor(), _input(), _mono_number()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1181 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **99 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `TestPaletteable`, `DSButtonBase`, `components/cards/stat_card.py`, `DSDialog`, `Hashable`, `.dark_brand`, `TestPaletteRole`, `.__init__`, `tokens/__init__.py`, `DSContainer`, `make_avatar`, `.from_accent`, `helpers/__init__.py`, `dialogs/types.py`, `with_alpha`, `DSTable`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSizeMode`, `DSSegmented`, `DSOption`, `.__init__`, `make_dialog`, `make_notice`, `_DSSlot`, `pyqt6_qtwidgets`, `TestPaletteDefaults`, `make`, `DSAvatarProfile`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `DSLabel`, `DSDetailList`, `DSEmptyState`, `DSButtonWidth`, `make`, `test_bar_chart.py`, `DSDateInput`, `_DSTableModel`, `DSSectionHeader`, `_DSSegmentButton`, `DSStatusType`, `DSInputType`, `_DSSearchDelegate`, `._build_view`, `DSBadgeSize`, `pyqt6_qtgui`, `DSBarChart`, `snapshot.py`, `_DSCheckboxItem`, `TestStatusType`, `_DSInputFrame`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.112) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 56 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestSnapshotCoverage` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `._apply_identifier`, `DSOption`, `Hashable`, `test_select_input.py`, `pyqt6_qtwidgets`, `._enter_search`, `helpers/__init__.py`, `_DSCombo`, `components/__init__.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._