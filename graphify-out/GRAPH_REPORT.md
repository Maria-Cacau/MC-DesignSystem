# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 242 files · ~79,907 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3772 nodes · 8327 edges · 215 communities (109 shown, 106 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 699 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3b469b1a`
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
- LoadingHandlerSpy
- MC-DesignSystem
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- components/__init__.py
- DSContainer
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- dialogs/types.py
- DSPalette
- TestSelectInputSearch
- DSImage
- TestCheckbox
- story.py
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- DSOption
- with_alpha
- DSDialogAction
- DSTableBadge
- TestMaskHandler
- DSSelectable
- bump
- DSStoryState
- DSSectionHeader
- components/feedback/empty_state.py
- DSButton
- DSAreaInput
- qss_color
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
- DSButtonType
- make_profile
- make
- TestIdentifiable
- make
- make
- DSDateInput
- DSSidebar
- ButtonBaseHostMock
- test_selectable.py
- _DSTableModel
- DSBarChart
- DSTable
- _DSSegmentButton
- DSSizeMode
- TestHoverable
- DSInputType
- ds_scrollbar_setup
- .__init__
- TestSidebarHeader
- _DSSearchDelegate
- DSBarChartItem
- _DSSegmentLayout
- DSBadge
- buttons/base.py
- _DSBarChartCanvas
- test_area_input.py
- TestStatusType
- make_empty
- mocks/__init__.py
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
- SignalRecorderMock
- TestSidebarSelection
- DSIconLabel
- on_modal
- CallbackRecorderMock
- DSButtonBase
- ds_apply_part_name
- make_notice
- DSDigitSpec
- charts/types.py
- .blank
- DSImageLabel
- DSInputValidator
- _DSBand
- interactions.py
- .__init__
- TestSidebarItems
- _DSDateEdit
- make_avatar
- .from_accent
- pyqt6_qtcore
- ._refresh_content_widths
- .__init__
- registry.py
- .test_buttons_match_reference_option_rects_at_every_width
- .test_paste
- TestSegmentedIndicator
- snapshot_report.py
- make
- TestBlinkAnimation
- snapshot.py
- .dark_brand
- .initials
- helpers/__init__.py
- test_image.py
- DSButtonVisualState
- .set_rows
- TestPaletteable
- test_input_mask.py
- stories/inputs/date_input.py
- select_story_ids
- .test_qss_color
- TestDSDialogActionRole
- TestCellKind
- TestMaskable
- .from_icon
- test_size_mode.py
- HoverableHostSpy
- test_sidebar.py
- stories/tables/table.py
- _DSAreaEdit
- test_icon_size.py
- TestTabsCurrent
- TestSegmentedRequiredSelection
- TestTextStyle
- stories/inputs/text_input.py
- TestDSDetailListIdentifier
- test_status_bar.py
- TestTableColumns
- TestTableHighlight
- stories/inputs/area_input.py
- stories/inputs/select_input.py
- stories/navigation/sidebar.py
- TestDSBarChartStyle
- TestTableDecoration

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 165 edges
2. `DSButton` - 74 edges
3. `DSImage` - 68 edges
4. `qss_color()` - 66 edges
5. `DSSelectInput` - 61 edges
6. `DSTable` - 59 edges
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
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py
- `build()` --calls--> `DSStatusBar`  [INFERRED]
  tests/components/status_bar/test_status_bar.py → src/mc_designsystem/components/status_bar/status_bar.py

## Import Cycles
- None detected.

## Communities (215 total, 106 thin omitted)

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
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (6): DSDialog, _confirm(), _form(), _form_error(), _notice(), _submit()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "LoadingHandlerSpy"
Cohesion: 0.11
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.16
Nodes (6): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font()

### Community 18 - "components/__init__.py"
Cohesion: 0.04
Nodes (5): DSLayoutTokens, DSShadowConfig, DSShadows, DSTypographyTokens, ink_bounds()

### Community 19 - "DSContainer"
Cohesion: 0.05
Nodes (6): DSStatCard, DSContainer, TestStatCard, TestStatCardIdentifier, TestContainer, TestContainerIdentifier

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.15
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 23 - "DSCheckbox"
Cohesion: 0.11
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 26 - "DSPalette"
Cohesion: 0.07
Nodes (10): ds_scrollbar_style(), _orientation_style(), _view_qss(), DSPalette, TestScrollBarInComponents, TestScrollBarStyle, TestTablePalette, TestPaletteRole (+2 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "story.py"
Cohesion: 0.10
Nodes (7): _story(), _button(), _empty_state(), _header(), _group(), component_slug(), DSStory

### Community 33 - "make"
Cohesion: 0.07
Nodes (6): _is_light(), make(), render(), TestButton, TestButtonPainting, TestButtonTextElision

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (3): DSSegmented, names(), TestSegmentedIdentifier

### Community 36 - "DSTabs"
Cohesion: 0.12
Nodes (3): DSTabs, tab_names(), TestTabsIdentifier

### Community 37 - "DSOption"
Cohesion: 0.09
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 38 - "with_alpha"
Cohesion: 0.12
Nodes (6): DSColorTokens, _DSPalette, with_alpha(), DSIconStyle, _token(), TestWithAlpha

### Community 39 - "DSDialogAction"
Cohesion: 0.12
Nodes (8): DSDialogAction, make_dialog(), build(), TestDialogIdentifier, TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "DSTableBadge"
Cohesion: 0.13
Nodes (5): DSTableBadge, rows(), TestTableContent, TestTableHeight, TestTableHover

### Community 41 - "TestMaskHandler"
Cohesion: 0.22
Nodes (5): cursor(), key(), make(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "DSStoryState"
Cohesion: 0.29
Nodes (6): _build(), build(), _build_constrained(), build(), _stories_of(), DSStoryState

### Community 45 - "DSSectionHeader"
Cohesion: 0.13
Nodes (3): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (3): DSButton, build(), TestButtonIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.10
Nodes (4): _check_mode(), DSAreaInput, build(), TestAreaInputIdentifier

### Community 49 - "qss_color"
Cohesion: 0.11
Nodes (5): _calendar_qss(), qss_color(), make(), TestBadge, TestBadgeBorder

### Community 50 - "DSAvatarProfile"
Cohesion: 0.12
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "make"
Cohesion: 0.17
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.10
Nodes (3): DSCircle, TestCircleIdentifier, TestDSCircle

### Community 56 - "DSScrollArea"
Cohesion: 0.18
Nodes (3): DSScrollArea, TestScrollAreaBuild, TestScrollAreaPalette

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (3): DSNotice, build(), TestNoticeIdentifier

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 63 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 64 - "make"
Cohesion: 0.19
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 70 - "DSDetailList"
Cohesion: 0.11
Nodes (3): DSDetailList, DSDetailRow, TestDSDetailRow

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (4): DSEmptyState, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier

### Community 73 - "test_fonts.py"
Cohesion: 0.08
Nodes (9): read_asset(), DSFontFamilyToken, load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, _rewarm_icon_font(), TestFontFamily (+1 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.13
Nodes (5): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, identified_dialog()

### Community 75 - "DSButtonType"
Cohesion: 0.11
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "make"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 80 - "make"
Cohesion: 0.08
Nodes (15): make(), build(), make_rows(), build(), numbered_items(), TestDSBarChart, TestDSBarChartHeight, TestDSBarChartIdentifier (+7 more)

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _make_divider(), _style_divider()

### Community 83 - "ButtonBaseHostMock"
Cohesion: 0.12
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 87 - "DSTable"
Cohesion: 0.10
Nodes (3): _check_mode(), DSTable, big_table()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 93 - "ds_scrollbar_setup"
Cohesion: 0.12
Nodes (6): ds_scrollbar_setup(), DSScrollBar, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 94 - ".__init__"
Cohesion: 0.13
Nodes (3): _DSRowDelegate, _DSTableView, _row_height()

### Community 97 - "DSBarChartItem"
Cohesion: 0.16
Nodes (3): _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem

### Community 99 - "DSBadge"
Cohesion: 0.11
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "buttons/base.py"
Cohesion: 0.06
Nodes (11): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSFontFamily (+3 more)

### Community 103 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 105 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 106 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (4): image_widget(), TestImageable, FontDatabaseMock, MethodSpy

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
Cohesion: 0.21
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.22
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "components/tables/table.py"
Cohesion: 0.08
Nodes (9): _status_icon(), _text_width(), DSCellKind, DSTableCell, DSTableRow, DSPaletteRole, DSStatusType, DSLabelStyle (+1 more)

### Community 115 - "test_tabs.py"
Cohesion: 0.16
Nodes (7): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, is_running()

### Community 119 - "DSAvatar"
Cohesion: 0.13
Nodes (3): DSAvatar, build(), TestAvatarIdentifier

### Community 120 - "DSNavItem"
Cohesion: 0.22
Nodes (3): DSNavGroup, DSNavItem, TestSidebarIdentifier

### Community 122 - "DSTableColumn"
Cohesion: 0.16
Nodes (7): DSTableColumn, columns(), make(), build(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 125 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 126 - "TestTabsInteraction"
Cohesion: 0.20
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "SignalRecorderMock"
Cohesion: 0.14
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 131 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.23
Nodes (4): CallbackRecorderMock, alphas(), blink(), target()

### Community 135 - "ds_apply_part_name"
Cohesion: 0.13
Nodes (5): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifierPart

### Community 137 - "make_notice"
Cohesion: 0.15
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 140 - ".blank"
Cohesion: 0.12
Nodes (4): load(), TestImageBlank, TestImageSources, logo_image()

### Community 143 - "_DSBand"
Cohesion: 0.12
Nodes (7): _DSBand, _DSHeader, _header_font(), _header_height(), _line_height(), _text_color(), _wrapped_height()

### Community 144 - "interactions.py"
Cohesion: 0.15
Nodes (8): _focus_editor(), _four_options(), _hover_month(), _segmented(), _hover_last(), _tabs(), focus(), hover()

### Community 153 - "._refresh_content_widths"
Cohesion: 0.14
Nodes (3): _band_style(), _cell_text(), _column_style()

### Community 155 - "registry.py"
Cohesion: 0.12
Nodes (5): table(), _container(), _dot(), _with_content(), _scroll_area()

### Community 159 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 161 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 164 - "snapshot.py"
Cohesion: 0.13
Nodes (6): TestSnapshots, baseline_path(), font_report(), main(), missing_ids(), SnapshotHost

### Community 167 - "helpers/__init__.py"
Cohesion: 0.11
Nodes (4): _DSCompleter, ds_set_style_role(), ds_style_selector(), DSStyleRole

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 170 - ".set_rows"
Cohesion: 0.15
Nodes (3): _as_badge(), _DSSlot, _pad_left()

### Community 171 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 173 - "stories/inputs/date_input.py"
Cohesion: 0.16
Nodes (6): _date_input(), _disabled(), _error(), _label(), _bar(), DSPendingStory

### Community 175 - "select_story_ids"
Cohesion: 0.23
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 182 - ".from_icon"
Cohesion: 0.16
Nodes (5): TestNoticeBackground, TestImageResolved, _button_row(), _notice(), _warning()

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 186 - "stories/tables/table.py"
Cohesion: 0.27
Nodes (8): _actions_cell(), _column_highlight(), _column_style(), _columns(), _hover_second_row(), _row_highlight(), _table(), _widget_cells()

### Community 195 - "stories/inputs/text_input.py"
Cohesion: 0.48
Nodes (5): _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 203 - "stories/inputs/area_input.py"
Cohesion: 0.60
Nodes (3): _area(), _disabled(), _error()

### Community 204 - "stories/inputs/select_input.py"
Cohesion: 0.60
Nodes (3): _disabled(), _error(), _select()

### Community 205 - "stories/navigation/sidebar.py"
Cohesion: 0.60
Nodes (3): _groups(), _selected(), _sidebar()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1202 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **106 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSButtonBase`, `DSDialog`, `Hashable`, `make_notice`, `_DSBand`, `.__init__`, `components/__init__.py`, `DSContainer`, `make_avatar`, `.from_accent`, `DSCheckbox`, `pyqt6_qtcore`, `dialogs/types.py`, `.__init__`, `.palette`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `snapshot.py`, `.dark_brand`, `with_alpha`, `helpers/__init__.py`, `DSDialogAction`, `TestPaletteable`, `DSSectionHeader`, `components/feedback/empty_state.py`, `DSAreaInput`, `qss_color`, `DSAvatarProfile`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `_DSCheckboxItem`, `DSLabel`, `make`, `DSStatusBar`, `DSDetailList`, `DSEmptyState`, `DSButtonType`, `make`, `make`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `_DSSegmentButton`, `DSSizeMode`, `DSInputType`, `.__init__`, `_DSSearchDelegate`, `DSBadge`, `buttons/base.py`, `TestStatusType`, `_DSInputFrame`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 57 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `SignalRecorderMock`, `ds_apply_part_name`, `Hashable`, `components/__init__.py`, `DSOption`, `helpers/__init__.py`, `._enter_search`, `qss_color`, `.option_rect`, `stories/inputs/select_input.py`, `.browse_max_items`, `.close_popup`, `.open_popup`, `.search_max_items`, `.set_browse_max_items`, `.set_empty_message`, `.set_search_max_items`, `ds_scrollbar_setup`, `_DSCombo`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `DSButton` (e.g. with `DSButtonState` and `DSButtonVisualState`) actually correct?**
  _`DSButton` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSTextInput` be split into smaller, more focused modules?**
  _Cohesion score 0.07936507936507936 - nodes in this community are weakly interconnected._