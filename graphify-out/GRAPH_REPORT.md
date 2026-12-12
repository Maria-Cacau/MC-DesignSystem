# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 233 files · ~72,493 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3516 nodes · 7657 edges · 185 communities (96 shown, 89 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 636 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ebb6823b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- test_snapshot_coverage.py
- publish
- DSTextInput
- pre-merge.yml
- on_modal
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
- _DSCheckboxItem
- DSIconLabel
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- dialogs/types.py
- with_alpha
- DSTable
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
- _DSTableView
- make_dialog
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- SignalRecorderMock
- tables/types.py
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
- .blank
- test_input_group.py
- DSLabel
- test_image.py
- snapshot_report.py
- make
- TestInputMask
- TestSnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- stories/inputs/text_input.py
- DSEmptyState
- DSHoverable
- _fonts.py
- DSDialogModel
- DSButtonWidth
- make_profile
- make
- TestIdentifiable
- snapshot
- test_bar_chart.py
- DSDateInput
- DSSidebar
- test_base.py
- test_selectable.py
- DSTableColumn
- DSSectionHeader
- LoadingHandlerSpy
- _DSSegmentButton
- DSStatusType
- DSContainer
- TestHoverable
- DSInputType
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- _DSSearchDelegate
- .initials
- _DSSegmentLayout
- DSBadgeSize
- buttons/base.py
- DSBarChart
- snapshot.py
- DSOption
- TestStatusType
- test_empty_state.py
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
- .message
- components/__init__.py
- DSButtonBase
- DSPalette
- DSAvatar
- DSDigitSpec
- test_icon_size.py
- test_dialog.py
- .from_icon
- DSInputValidator
- .dark_brand
- TestPaletteRole
- .__init__
- TestSidebarItems
- .from_pixmap
- make_avatar
- test_checkbox.py
- .test_buttons_match_reference_option_rects_at_every_width
- DSIdentifiable
- _DSPalette
- DSBarChartItem
- HoverableHostSpy
- _DSBarChartCanvas
- .test_typing_past_maximum_is_locked
- TestSegmentedIndicator
- stories/avatars/avatar.py
- nav_item.py
- TestCellKind
- charts/types.py
- content_bounds
- .test_qss_color
- charts/test_types.py
- DSSizeMode
- _DSSlot
- TestPaletteDefaults
- test_input_mask.py
- DSContainerStyle
- TestSegmentedRequiredSelection
- TestInputGroupLayout
- test_stat_card.py
- test_maskable.py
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
- `build()` --calls--> `DSBadge`  [INFERRED]
  tests/components/badges/test_badge.py → src/mc_designsystem/components/badges/badge.py
- `build()` --calls--> `DSNotice`  [INFERRED]
  tests/components/feedback/test_notice.py → src/mc_designsystem/components/feedback/notice.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/helpers/masks/test_mask_handler.py → src/mc_designsystem/components/inputs/text_input.py

## Import Cycles
- None detected.

## Communities (185 total, 89 thin omitted)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.12
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.09
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "on_modal"
Cohesion: 0.13
Nodes (7): click(), form(), TestDSDialogGrowingContent, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock, on_modal()

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (9): DSDialog, DSDialogAction, build(), TestDialogIdentifier, _form(), _form_error(), _notice(), _submit() (+1 more)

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
Nodes (10): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_configure(), pytest_runtest_makereport(), snapshot_host(), SnapshotReport (+2 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (5): _DSCompleter, DSIconStyle, DSLayoutTokens, DSShadowConfig, DSShadows

### Community 21 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 23 - "DSCheckbox"
Cohesion: 0.13
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.07
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "with_alpha"
Cohesion: 0.09
Nodes (5): DSColorTokens, with_alpha(), _token(), TestWithAlpha, TestPaletteDerived

### Community 27 - "DSTable"
Cohesion: 0.08
Nodes (7): _as_badge(), _cell_text(), DSTable, _column_highlight(), _columns(), _row_highlight(), _table()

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
Cohesion: 0.11
Nodes (3): _story(), DSStory, DSStoryState

### Community 33 - "make"
Cohesion: 0.09
Nodes (4): make(), render(), TestButton, TestButtonPainting

### Community 35 - "DSSegmented"
Cohesion: 0.09
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.10
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "TestSelectInputOptions"
Cohesion: 0.12
Nodes (3): make(), build(), TestSelectInputOptions

### Community 39 - "make_dialog"
Cohesion: 0.18
Nodes (3): make_dialog(), TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.09
Nodes (11): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableColumns, TestTableContent (+3 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "SignalRecorderMock"
Cohesion: 0.18
Nodes (9): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_() (+1 more)

### Community 46 - "tables/types.py"
Cohesion: 0.11
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 47 - "DSButton"
Cohesion: 0.08
Nodes (5): DSButton, build(), TestButtonIdentifier, build(), _group()

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (11): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, TestAreaInputIdentifier (+3 more)

### Community 49 - "make"
Cohesion: 0.07
Nodes (7): make(), build(), TestBadge, make_notice(), build(), TestNotice, TestPaletteFromAccent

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

### Community 56 - "DSScrollArea"
Cohesion: 0.08
Nodes (10): DSScrollArea, ds_scrollbar_setup(), DSScrollBar, TestScrollAreaBuild, TestScrollAreaPalette, send_enter(), send_leave(), TestScrollBarHover (+2 more)

### Community 57 - "DSNotice"
Cohesion: 0.12
Nodes (3): DSNotice, TestNoticeIdentifier, _notice()

### Community 58 - "mocks/__init__.py"
Cohesion: 0.16
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 59 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 60 - "test_input_group.py"
Cohesion: 0.15
Nodes (9): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+1 more)

### Community 62 - "test_image.py"
Cohesion: 0.11
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink(), ink_bounds()

### Community 63 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "TestSnapshotReport"
Cohesion: 0.16
Nodes (3): _png(), TestSnapshotReport, _relative()

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 70 - "stories/inputs/text_input.py"
Cohesion: 0.11
Nodes (9): _build(), _stories_of(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover() (+1 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.12
Nodes (5): DSEmptyState, _style_for(), build(), TestEmptyStateIdentifier, _empty_state()

### Community 73 - "_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), DSFontFamilyToken, load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.16
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, _confirm()

### Community 75 - "DSButtonWidth"
Cohesion: 0.12
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "make"
Cohesion: 0.23
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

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
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "test_base.py"
Cohesion: 0.14
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "DSTableColumn"
Cohesion: 0.11
Nodes (4): _DSRowDelegate, _DSTableModel, DSTableColumn, big_table()

### Community 86 - "DSSectionHeader"
Cohesion: 0.12
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 87 - "LoadingHandlerSpy"
Cohesion: 0.12
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 89 - "DSStatusType"
Cohesion: 0.11
Nodes (3): _status_icon(), DSStatusType, _bar()

### Community 90 - "DSContainer"
Cohesion: 0.10
Nodes (4): DSContainer, TestContainer, TestContainerIdentifier, _container()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 95 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 100 - "buttons/base.py"
Cohesion: 0.09
Nodes (9): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), _calendar_qss(), paint_drop_icon(), DSIcon (+1 more)

### Community 102 - "snapshot.py"
Cohesion: 0.18
Nodes (5): TestSnapshots, baseline_path(), font_report(), main(), missing_ids()

### Community 103 - "DSOption"
Cohesion: 0.12
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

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
Cohesion: 0.21
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "components/tables/table.py"
Cohesion: 0.07
Nodes (13): _band_style(), _DSBand, _DSHeader, _header_font(), _header_height(), _line_height(), _pad_left(), _row_height() (+5 more)

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 131 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 133 - "components/__init__.py"
Cohesion: 0.12
Nodes (4): TestSizeMode, TestComponentsRender, TestPackageImports, TestPublicApi

### Community 135 - "DSPalette"
Cohesion: 0.07
Nodes (13): _make_divider(), _style_divider(), DSPaletteable, ds_scrollbar_style(), _orientation_style(), _view_qss(), ds_set_style_role(), ds_style_selector() (+5 more)

### Community 140 - "test_dialog.py"
Cohesion: 0.15
Nodes (5): build(), form_with(), TestDSDialogActionPalette, TestDSDialogTestSupport, TestDSDialogWidth

### Community 141 - ".from_icon"
Cohesion: 0.17
Nodes (3): DSImageLabel, TestImageLabel, TestImageResolved

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 149 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 152 - "DSIdentifiable"
Cohesion: 0.11
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 161 - "nav_item.py"
Cohesion: 0.06
Nodes (6): DSButtonState, DSImageable, DSFontFamily, DSLabelStyle, DSTypographyToken, DSTypographyTokens

### Community 164 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 169 - "DSSizeMode"
Cohesion: 0.27
Nodes (3): _check_mode(), _check_mode(), DSSizeMode

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1143 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **89 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `TestPaletteable`, `DSDialog`, `DSAvatar`, `Hashable`, `test_dialog.py`, `.dark_brand`, `TestPaletteRole`, `.__init__`, `tokens/__init__.py`, `DSStatCard`, `_DSCheckboxItem`, `make_avatar`, `DSCheckbox`, `dialogs/types.py`, `with_alpha`, `TestCheckbox`, `nav_item.py`, `_DSNavItemButton`, `DSSegmented`, `make`, `make_dialog`, `test_table.py`, `DSSizeMode`, `TestPaletteDefaults`, `pyqt6_qtcore`, `make`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `DSLabel`, `DSStatusBar`, `DSEmptyState`, `DSButtonWidth`, `make`, `test_bar_chart.py`, `DSDateInput`, `DSSidebar`, `DSTableColumn`, `DSSectionHeader`, `_DSSegmentButton`, `DSStatusType`, `DSContainer`, `DSInputType`, `_DSSearchDelegate`, `DSBadgeSize`, `buttons/base.py`, `DSBarChart`, `TestStatusType`, `_DSInputFrame`, `components/tables/table.py`, `test_tabs.py`, `SnapshotHost`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 56 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_snapshot_coverage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12418300653594772 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `components/__init__.py`, `._enter_search`, `DSPalette`, `Hashable`, `DSOption`, `TestSelectInputOptions`, `SignalRecorderMock`, `pyqt6_qtcore`, `._apply_identifier`, `_DSCombo`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._