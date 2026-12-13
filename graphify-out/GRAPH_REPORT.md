# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 242 files · ~80,065 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3775 nodes · 8337 edges · 198 communities (102 shown, 96 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 700 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `68b847d8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- DSStory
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
- tokens/__init__.py
- DSContainer
- wiki-sync
- make
- DSLoadingHandler
- DSOption
- DSSelectInput
- dialogs/__init__.py
- DSPalette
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
- DSStatusType
- DSDialogAction
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- stories/buttons/button.py
- DSSectionHeader
- components/containers/container.py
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
- make
- make
- TestInputMask
- TestSnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- load_fonts
- DSDialogModel
- DSButtonType
- make_profile
- make
- TestIdentifiable
- test_base.py
- make
- DSDateInput
- DSSidebar
- ButtonBaseHostMock
- test_selectable.py
- _DSTableModel
- DSBarChart
- DSTable
- _DSSegmentButton
- .__init__
- TestHoverable
- DSInputType
- DSScrollBar
- _DSTableView
- TestSidebarHeader
- _DSSearchDelegate
- DSBarChartItem
- _DSSegmentLayout
- DSBadge
- ink_bounds
- _DSBarChartCanvas
- TestStatusType
- make_empty
- MethodSpy
- test_style_role.py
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
- mocks/__init__.py
- DSButtonBase
- helpers/__init__.py
- stories/feedback/notice.py
- DSDigitSpec
- DSBarChartStyle
- stories/avatars/avatar.py
- DSImageLabel
- DSInputValidator
- test_palette_role.py
- stories/inputs/text_input.py
- .__init__
- TestSidebarItems
- _DSDateEdit
- make_avatar
- pyqt6_qtcore
- ._refresh_content_widths
- .__init__
- .test_buttons_match_reference_option_rects_at_every_width
- .test_typing_past_maximum_is_locked
- TestSegmentedIndicator
- snapshot_report.py
- make
- TestBlinkAnimation
- snapshot.py
- .dark_brand
- .initials
- _DSPalette
- test_image.py
- _DSBand
- TestPaletteable
- test_input_mask.py
- select_story_ids
- .test_qss_color
- dialogs/test_types.py
- test_cell_kind.py
- TestStatusBarIdentifier
- test_maskable.py
- .from_icon
- test_size_mode.py
- HoverableHostSpy
- test_sidebar.py
- stories/tables/table.py
- test_icon_size.py
- TestSegmentedRequiredSelection
- TestTextStyle
- TestDSDetailListIdentifier
- TestTableHighlight
- TestTableDecoration

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 165 edges
2. `DSButton` - 73 edges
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
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/helpers/masks/test_mask_handler.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py

## Import Cycles
- None detected.

## Communities (198 total, 96 thin omitted)

### Community 1 - "DSStory"
Cohesion: 0.14
Nodes (4): _public_widgets(), TestSnapshotCoverage, component_slug(), DSStory

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.09
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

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

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "LoadingHandlerSpy"
Cohesion: 0.12
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.11
Nodes (10): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_configure(), pytest_runtest_makereport(), snapshot_host(), SnapshotReport (+2 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (16): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSFontFamily, DSFontFamilyToken (+8 more)

### Community 19 - "DSContainer"
Cohesion: 0.05
Nodes (7): DSStatCard, DSContainer, TestStatCard, TestStatCardIdentifier, TestContainer, TestContainerIdentifier, _container()

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.15
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 23 - "DSOption"
Cohesion: 0.08
Nodes (7): DSCheckbox, DSOption, TestCheckboxIdentifier, TestOption, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "DSPalette"
Cohesion: 0.05
Nodes (16): _calendar_qss(), _make_divider(), _style_divider(), ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), _DSHeader, _view_qss() (+8 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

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
Cohesion: 0.10
Nodes (3): make(), build(), TestSelectInputOptions

### Community 38 - "DSStatusType"
Cohesion: 0.07
Nodes (7): _status_icon(), DSColorTokens, with_alpha(), _token(), DSStatusType, TestWithAlpha, TestPaletteDerived

### Community 39 - "DSDialogAction"
Cohesion: 0.17
Nodes (4): DSDialogAction, build(), make_dialog(), TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.09
Nodes (8): columns(), build(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTablePalette

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "stories/buttons/button.py"
Cohesion: 0.43
Nodes (5): _build(), build(), _build_constrained(), build(), _stories_of()

### Community 45 - "DSSectionHeader"
Cohesion: 0.12
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (13): _check_mode(), _DSAreaEdit, DSAreaInput, DSSizeMode, field_height(), host(), make(), build() (+5 more)

### Community 49 - "make"
Cohesion: 0.06
Nodes (7): make(), TestBadge, TestBadgeBorder, make_notice(), TestNotice, TestNoticeTrailing, TestPaletteFromAccent

### Community 50 - "DSAvatarProfile"
Cohesion: 0.13
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "make"
Cohesion: 0.17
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
Cohesion: 0.21
Nodes (3): DSScrollArea, TestScrollAreaBuild, _scroll_area()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 62 - ".from_pixmap"
Cohesion: 0.11
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 63 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "TestSnapshotReport"
Cohesion: 0.16
Nodes (3): _png(), TestSnapshotReport, _relative()

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 70 - "DSDetailList"
Cohesion: 0.11
Nodes (3): DSDetailList, DSDetailRow, TestDSDetailRow

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (6): DSEmptyState, _style_for(), build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "load_fonts"
Cohesion: 0.11
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, identified_dialog()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "make"
Cohesion: 0.26
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (9): ds_key_segment(), build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment (+1 more)

### Community 79 - "test_base.py"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 80 - "make"
Cohesion: 0.08
Nodes (15): make(), build(), make_rows(), build(), numbered_items(), TestDSBarChart, TestDSBarChartHeight, TestDSBarChartIdentifier (+7 more)

### Community 81 - "DSDateInput"
Cohesion: 0.15
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "ButtonBaseHostMock"
Cohesion: 0.12
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 87 - "DSTable"
Cohesion: 0.07
Nodes (7): _check_mode(), DSTable, _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 93 - "DSScrollBar"
Cohesion: 0.20
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 97 - "DSBarChartItem"
Cohesion: 0.15
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "ink_bounds"
Cohesion: 0.33
Nodes (3): _is_light(), TestButtonTextElision, ink_bounds()

### Community 105 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "test_style_role.py"
Cohesion: 0.15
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
Cohesion: 0.08
Nodes (12): _DSBarChartGeometry, _header_font(), _header_height(), _line_height(), _row_height(), _text_color(), _text_width(), _wrapped_height() (+4 more)

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 120 - "DSNavItem"
Cohesion: 0.23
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

### Community 129 - "SignalRecorderMock"
Cohesion: 0.20
Nodes (9): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_() (+1 more)

### Community 131 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 132 - "on_modal"
Cohesion: 0.19
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "mocks/__init__.py"
Cohesion: 0.16
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "helpers/__init__.py"
Cohesion: 0.06
Nodes (10): DSImageable, DSPaletteable, ds_apply_part_name(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart, ds_set_style_role() (+2 more)

### Community 144 - "stories/inputs/text_input.py"
Cohesion: 0.13
Nodes (6): _focus_editor(), _hover_month(), _hover_last(), focus(), hover(), DSPendingStory

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 153 - "._refresh_content_widths"
Cohesion: 0.15
Nodes (6): _as_badge(), _band_style(), _cell_text(), _column_style(), _pad_left(), DSTableBadge

### Community 159 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 161 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 164 - "snapshot.py"
Cohesion: 0.11
Nodes (6): TestSnapshots, baseline_path(), font_report(), main(), missing_ids(), SnapshotHost

### Community 168 - "test_image.py"
Cohesion: 0.09
Nodes (9): load(), png_path(), search(), source(), TestImageBlank, TestImageBuild, TestImageCache, TestImageTinted (+1 more)

### Community 170 - "_DSBand"
Cohesion: 0.09
Nodes (3): _DSBand, _DSRowDelegate, _DSSlot

### Community 171 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 178 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 182 - ".from_icon"
Cohesion: 0.16
Nodes (4): TestNoticeBackground, TestNoticeIdentifier, TestImageResolved, _notice()

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 186 - "stories/tables/table.py"
Cohesion: 0.40
Nodes (3): _actions_cell(), _hover_second_row(), _widget_cells()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1199 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **96 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `helpers/__init__.py`, `DSDialog`, `Hashable`, `test_palette_role.py`, `.__init__`, `tokens/__init__.py`, `DSContainer`, `make_avatar`, `DSOption`, `pyqt6_qtcore`, `.__init__`, `.palette`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `snapshot.py`, `.dark_brand`, `DSStatusType`, `DSDialogAction`, `test_table.py`, `_DSBand`, `TestPaletteable`, `DSSectionHeader`, `components/containers/container.py`, `DSAreaInput`, `make`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `_DSCheckboxItem`, `DSLabel`, `make`, `DSDetailList`, `DSEmptyState`, `DSButtonType`, `make`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `_DSSegmentButton`, `.__init__`, `DSInputType`, `_DSSearchDelegate`, `DSBadge`, `TestStatusType`, `_DSInputFrame`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.089) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 57 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSStory` be split into smaller, more focused modules?**
  _Cohesion score 0.14035087719298245 - nodes in this community are weakly interconnected._
- **Why does `DSBarChart` connect `DSBarChart` to `DSBarChartItem`, `_DSBarChartCanvas`, `helpers/__init__.py`, `.row_rect`, `DSBarChartStyle`, `DSAreaInput`, `make`, `.__init__`, `components/__init__.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 29 inferred relationships involving `DSButton` (e.g. with `DSButtonState` and `DSButtonVisualState`) actually correct?**
  _`DSButton` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._