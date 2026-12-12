# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 234 files · ~72,570 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3532 nodes · 7672 edges · 189 communities (100 shown, 89 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 636 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9d5d88ff`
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
- DSIconLabel
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- dialogs/types.py
- with_alpha
- DSTable
- TestSelectInputSearch
- .from_pixmap
- TestCheckbox
- components/__init__.py
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- TestSelectInputOptions
- make_notice
- DSDialogAction
- DSTableBadge
- TestMaskHandler
- DSSelectable
- bump
- SignalRecorderMock
- components/charts/bar_chart.py
- tables/types.py
- DSButton
- DSAreaInput
- make
- DSAvatar
- DSBadge
- make
- accept
- DSCircle
- DSInputGroup
- DSScrollArea
- DSNotice
- test_blink_animation.py
- test_bar_chart.py
- test_input_group.py
- DSLabel
- test_image.py
- snapshot_report.py
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- make
- DSEmptyState
- DSHoverable
- _fonts.py
- DSDialogModel
- DSButtonWidth
- make_profile
- make
- TestIdentifiable
- snapshot
- make
- DSDateInput
- DSSidebar
- ButtonBaseHostMock
- test_selectable.py
- _DSTableModel
- DSSectionHeader
- _DSSegmentButton
- DSStatusType
- mocks/__init__.py
- TestHoverable
- DSInputType
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- _DSSearchDelegate
- _DSSegmentLayout
- DSBadgeSize
- components/inputs/select_input.py
- DSBarChart
- snapshot.py
- DSOption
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
- components/tables/table.py
- test_tabs.py
- DSMaskable
- TestInputValidator
- TestTableIdentifier
- SnapshotHost
- DSNavItem
- TestInputGroupSubmit
- _DSCombo
- DSInputMask
- TestSidebarHeader
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- dialogs/test_types.py
- TestSidebarSelection
- TestPaletteable
- on_modal
- TestComponentsRender
- DSButtonBase
- qss_color
- ._refresh_content_widths
- DSDigitSpec
- test_icon_size.py
- make_rows
- DSImageLabel
- DSInputValidator
- .dark_brand
- test_palette_role.py
- .__init__
- TestSidebarItems
- .from_icon
- make_avatar
- ._enter_search
- .from_accent
- helpers/__init__.py
- _palette.py
- is_running
- HoverableHostSpy
- _DSBarChartCanvas
- .test_paste
- TestSegmentedIndicator
- test_style_role.py
- DSShadowConfig
- DSImage
- test_cell_kind.py
- charts/types.py
- _DSDateEdit
- .test_qss_color
- DSBarChartItem
- states.py
- DSPalette
- masks/types.py
- .__init__
- TestTableColumns
- test_maskable.py
- TestImageCache
- TestTableDecoration
- test_size_mode.py
- TestTextStyle

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 162 edges
2. `DSImage` - 68 edges
3. `qss_color()` - 62 edges
4. `DSSelectInput` - 61 edges
5. `DSButton` - 56 edges
6. `DSTable` - 54 edges
7. `DSDialog` - 51 edges
8. `DSSegmented` - 50 edges
9. `DSIdentifiable` - 50 edges
10. `DSPaletteable` - 48 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSAvatarProfile`  [INFERRED]
  tests/components/avatars/test_avatar_profile.py → src/mc_designsystem/components/avatars/avatar_profile.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py

## Import Cycles
- None detected.

## Communities (189 total, 89 thin omitted)

### Community 1 - "TestSnapshotCoverage"
Cohesion: 0.13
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
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.14
Nodes (7): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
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
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.15
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.05
Nodes (4): DSLayoutTokens, DSShadows, TestTablePalette, ink_bounds()

### Community 19 - "DSContainer"
Cohesion: 0.05
Nodes (7): DSStatCard, DSContainer, TestStatCard, TestStatCardIdentifier, TestContainer, TestContainerIdentifier, _container()

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 22 - "DSLoadingHandler"
Cohesion: 0.06
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 23 - "DSCheckbox"
Cohesion: 0.13
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.11
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "with_alpha"
Cohesion: 0.11
Nodes (4): with_alpha(), _token(), TestWithAlpha, TestPaletteDerived

### Community 27 - "DSTable"
Cohesion: 0.11
Nodes (7): DSTable, DSTableColumn, big_table(), _column_highlight(), _columns(), _row_highlight(), _table()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - ".from_pixmap"
Cohesion: 0.05
Nodes (7): _DSIconSpec, load(), _DSImageConfig, TestImageBlank, TestImagePadded, TestImageSized, TestImageSources

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "components/__init__.py"
Cohesion: 0.08
Nodes (12): _story(), _build(), _stories_of(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus() (+4 more)

### Community 33 - "make"
Cohesion: 0.09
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

### Community 39 - "DSDialogAction"
Cohesion: 0.17
Nodes (6): DSDialogAction, make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "DSTableBadge"
Cohesion: 0.12
Nodes (9): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableContent, TestTableHeight (+1 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.22
Nodes (5): cursor(), key(), make(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "SignalRecorderMock"
Cohesion: 0.18
Nodes (9): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_() (+1 more)

### Community 45 - "components/charts/bar_chart.py"
Cohesion: 0.07
Nodes (6): _check_mode(), _check_mode(), ds_scrollbar_setup(), _check_mode(), DSSizeMode, TestScrollBarSetup

### Community 46 - "tables/types.py"
Cohesion: 0.13
Nodes (4): DSCellKind, DSTableCell, DSTableRow, TestTableHighlight

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (5): DSButton, DSButtonVisualState, build(), TestButtonIdentifier, build()

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (11): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, TestAreaInputIdentifier (+3 more)

### Community 50 - "DSAvatar"
Cohesion: 0.06
Nodes (4): DSAvatar, DSAvatarProfile, TestAvatarProfileIdentifier, TestAvatarIdentifier

### Community 51 - "DSBadge"
Cohesion: 0.10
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

### Community 57 - "DSNotice"
Cohesion: 0.13
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 58 - "test_blink_animation.py"
Cohesion: 0.23
Nodes (4): CallbackRecorderMock, alphas(), blink(), target()

### Community 59 - "test_bar_chart.py"
Cohesion: 0.19
Nodes (4): TestDSBarChartIdentifier, background(), close(), colored_run()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.11
Nodes (3): DSLabel, DSLabelStyle, TestLabelIdentifier

### Community 62 - "test_image.py"
Cohesion: 0.21
Nodes (5): png_path(), search(), source(), TestImageTinted, ink()

### Community 63 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.09
Nodes (3): DSStatusBar, TestStatusBarIdentifier, _bar()

### Community 70 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 71 - "DSEmptyState"
Cohesion: 0.12
Nodes (5): DSEmptyState, _style_for(), build(), TestEmptyStateIdentifier, _empty_state()

### Community 72 - "DSHoverable"
Cohesion: 0.05
Nodes (6): _DSCheckboxItem, DSScrollBar, DSHoverable, send_enter(), send_leave(), TestScrollBarHover

### Community 73 - "_fonts.py"
Cohesion: 0.06
Nodes (11): read_asset(), DSFontFamily, DSFontFamilyToken, load_fonts(), DSTypographyToken, DSTypographyTokens, _fonts(), ReadAssetSpy (+3 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.12
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 75 - "DSButtonWidth"
Cohesion: 0.11
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 77 - "make"
Cohesion: 0.23
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 80 - "make"
Cohesion: 0.19
Nodes (5): make(), TestDSBarChart, TestDSBarChartPainting, track_bounds(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "ButtonBaseHostMock"
Cohesion: 0.12
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 84 - "test_selectable.py"
Cohesion: 0.22
Nodes (4): host(), loaded(), TestSelectableOnWidgets, widget()

### Community 86 - "DSSectionHeader"
Cohesion: 0.13
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 95 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 100 - "components/inputs/select_input.py"
Cohesion: 0.08
Nodes (8): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), _calendar_qss(), paint_drop_icon(), DSIcon

### Community 102 - "snapshot.py"
Cohesion: 0.17
Nodes (6): pytest_collection_modifyitems(), TestSnapshots, baseline_path(), font_report(), main(), missing_ids()

### Community 103 - "DSOption"
Cohesion: 0.14
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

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
Cohesion: 0.13
Nodes (7): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard, TestSegmentedLayout, reference_option_rects()

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "components/tables/table.py"
Cohesion: 0.06
Nodes (16): _band_style(), _cell_text(), _DSBand, _DSHeader, _DSRowDelegate, _DSTableView, _header_font(), _header_height() (+8 more)

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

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

### Community 135 - "qss_color"
Cohesion: 0.07
Nodes (9): DSContainerStyle, _make_divider(), _style_divider(), DSPaletteable, _DSSlot, ds_set_style_role(), ds_style_selector(), DSStyleRole (+1 more)

### Community 140 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 148 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 152 - "helpers/__init__.py"
Cohesion: 0.08
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 153 - "_palette.py"
Cohesion: 0.14
Nodes (3): DSColorTokens, _DSPalette, DSIconStyle

### Community 161 - "DSImage"
Cohesion: 0.08
Nodes (3): DSImage, DSImageable, DSIconSize

### Community 167 - "DSBarChartItem"
Cohesion: 0.17
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 171 - "DSPalette"
Cohesion: 0.10
Nodes (7): ds_scrollbar_style(), _orientation_style(), _view_qss(), DSPalette, TestScrollBarInComponents, TestScrollBarStyle, TestPaletteDefaults

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1151 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **89 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `TestPaletteable`, `qss_color`, `DSDialog`, `Hashable`, `.dark_brand`, `test_palette_role.py`, `.__init__`, `tokens/__init__.py`, `DSContainer`, `make_avatar`, `DSCheckbox`, `helpers/__init__.py`, `dialogs/types.py`, `_palette.py`, `with_alpha`, `.from_accent`, `TestCheckbox`, `DSImage`, `_DSNavItemButton`, `DSSegmented`, `make`, `make_notice`, `DSDialogAction`, `components/charts/bar_chart.py`, `.__init__`, `make`, `DSAvatar`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSLabel`, `DSStatusBar`, `make`, `DSEmptyState`, `DSHoverable`, `_fonts.py`, `DSButtonWidth`, `make`, `make`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `DSSectionHeader`, `_DSSegmentButton`, `DSStatusType`, `DSInputType`, `_DSSearchDelegate`, `components/badges/badge.py`, `DSBadgeSize`, `components/inputs/select_input.py`, `TestStatusType`, `_DSInputFrame`, `components/tables/table.py`, `test_tabs.py`, `SnapshotHost`?**
  _High betweenness centrality (0.093) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 56 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TestSnapshotCoverage` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `components/inputs/select_input.py`, `TestSelectInputOptions`, `.set_options`, `qss_color`, `Hashable`, `DSOption`, `SignalRecorderMock`, `components/charts/bar_chart.py`, `.option_rect`, `.empty_message`, `._enter_search`, `helpers/__init__.py`, `.close_popup`, `.set_empty_message`, `_DSCombo`, `components/__init__.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._