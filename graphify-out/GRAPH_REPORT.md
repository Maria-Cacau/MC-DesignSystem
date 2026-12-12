# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 241 files · ~77,946 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3711 nodes · 8162 edges · 198 communities (101 shown, 97 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 674 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4f8c08bb`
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
- tokens/__init__.py
- DSStatCard
- wiki-sync
- make
- DSLoadingHandler
- DSOption
- DSSelectInput
- dialogs/types.py
- with_alpha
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
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- stories/buttons/button.py
- DSSectionHeader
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
- _DSCheckboxItem
- render
- test_input_group.py
- DSLabel
- .from_pixmap
- test_date_input.py
- make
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
- DSButtonType
- make_profile
- make
- TestIdentifiable
- make
- make
- DSDateInput
- DSSidebar
- mocks/__init__.py
- test_selectable.py
- _DSTableModel
- DSBarChart
- DSTable
- _DSSegmentButton
- DSSizeMode
- TestHoverable
- DSInputType
- test_scroll_bar.py
- _DSTableView
- TestSidebarHeader
- _DSSearchDelegate
- DSBarChartItem
- _DSSegmentLayout
- DSBadge
- pyqt6_qtgui
- _DSBarChartCanvas
- test_area_input.py
- TestStatusType
- make_empty
- MethodSpy
- TestStyleRole
- _DSInputFrame
- DSCurrencySpec
- TestIcon
- test_package.py
- test_segmented.py
- TestTabsNative
- tables/__init__.py
- test_tabs.py
- DSMaskable
- test_input_validator.py
- TestTableIdentifier
- DSAvatar
- DSNavItem
- TestInputGroupSubmit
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
- test_blink_animation.py
- DSButtonBase
- DSIdentifiable
- ._badge_cell
- DSDigitSpec
- charts/types.py
- .blank
- .from_icon
- DSInputValidator
- DSTableColumn
- test_palette_role.py
- .__init__
- TestSidebarItems
- _DSDateEdit
- make_avatar
- ._refresh_content_widths
- .__init__
- TestSelectableOnWidgets
- .test_buttons_match_reference_option_rects_at_every_width
- .test_typing_past_maximum_is_locked
- TestSegmentedIndicator
- make
- TestBlinkAnimation
- SnapshotHost
- .dark_brand
- .initials
- DSPalette
- test_image.py
- DSButtonVisualState
- _DSSlot
- TestPaletteable
- masks/types.py
- _button_row
- test_colors.py
- dialogs/test_types.py
- TestCellKind
- DSPaletteable
- test_maskable.py
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- test_size_mode.py
- HoverableHostSpy
- test_sidebar.py
- _DSAreaEdit
- test_icon_size.py
- TestSegmentedRequiredSelection
- TestTextStyle
- TestDSDetailListIdentifier
- TestStatusBarIdentifier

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
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/helpers/masks/test_mask_handler.py → src/mc_designsystem/components/inputs/text_input.py

## Import Cycles
- None detected.

## Communities (198 total, 97 thin omitted)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.13
Nodes (4): _public_widgets(), TestSnapshotCoverage, missing_ids(), component_slug()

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
Cohesion: 0.10
Nodes (11): click(), form(), build(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog() (+3 more)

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

### Community 12 - "LoadingHandlerSpy"
Cohesion: 0.10
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.07
Nodes (12): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), TestSelectStoryIds, logo_image(), font_report() (+4 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (8): DSFontFamily, DSFontFamilyToken, DSLayoutTokens, DSPaletteRole, DSShadowConfig, DSLabelStyle, DSTypographyToken, DSTypographyTokens

### Community 19 - "DSStatCard"
Cohesion: 0.10
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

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

### Community 26 - "with_alpha"
Cohesion: 0.06
Nodes (6): DSColorTokens, with_alpha(), DSIconStyle, _token(), TestPaletteDefaults, TestPaletteDerived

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
Cohesion: 0.09
Nodes (6): _story(), _focus_editor(), focus(), DSPendingStory, DSStory, DSStoryState

### Community 33 - "make"
Cohesion: 0.07
Nodes (7): _is_light(), make(), render(), TestButton, TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 35 - "DSSegmented"
Cohesion: 0.10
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

### Community 44 - "stories/buttons/button.py"
Cohesion: 0.19
Nodes (9): _build(), build(), _build_constrained(), build(), _stories_of(), _hover_month(), _hover_last(), _hover_second_row() (+1 more)

### Community 45 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSContainer"
Cohesion: 0.08
Nodes (6): DSContainer, DSContainerStyle, DSShadows, TestContainer, TestContainerIdentifier, _container()

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (3): DSButton, build(), TestButtonIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.11
Nodes (6): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 49 - "make"
Cohesion: 0.06
Nodes (7): make(), TestBadge, TestBadgeBorder, make_notice(), TestNotice, TestNoticeTrailing, TestPaletteFromAccent

### Community 50 - "DSAvatarProfile"
Cohesion: 0.15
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
Cohesion: 0.17
Nodes (4): DSScrollArea, TestScrollAreaBuild, TestScrollAreaPalette, _scroll_area()

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.13
Nodes (4): DSLabel, build(), TestLabelIdentifier, _label()

### Community 62 - ".from_pixmap"
Cohesion: 0.11
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 63 - "test_date_input.py"
Cohesion: 0.21
Nodes (3): make(), build(), TestDateInput

### Community 64 - "make"
Cohesion: 0.19
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.08
Nodes (11): pytest_collection_modifyitems(), pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, baseline_path() (+3 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 70 - "DSDetailList"
Cohesion: 0.11
Nodes (3): DSDetailList, DSDetailRow, TestDSDetailRow

### Community 71 - "DSEmptyState"
Cohesion: 0.15
Nodes (4): DSEmptyState, _style_for(), TestEmptyStateIdentifier, _empty_state()

### Community 73 - "load_fonts"
Cohesion: 0.11
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.16
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, _confirm()

### Community 75 - "DSButtonType"
Cohesion: 0.12
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "make"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 80 - "make"
Cohesion: 0.08
Nodes (15): make(), build(), make_rows(), build(), numbered_items(), TestDSBarChart, TestDSBarChartHeight, TestDSBarChartIdentifier (+7 more)

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "mocks/__init__.py"
Cohesion: 0.14
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 84 - "test_selectable.py"
Cohesion: 0.19
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 87 - "DSTable"
Cohesion: 0.08
Nodes (9): _check_mode(), DSTable, _header_font(), _header_height(), _text_width(), _wrapped_height(), _column_highlight(), _row_highlight() (+1 more)

### Community 89 - "DSSizeMode"
Cohesion: 0.15
Nodes (3): _check_mode(), _check_mode(), DSSizeMode

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 93 - "test_scroll_bar.py"
Cohesion: 0.15
Nodes (5): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 97 - "DSBarChartItem"
Cohesion: 0.15
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "pyqt6_qtgui"
Cohesion: 0.06
Nodes (9): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSIcon (+1 more)

### Community 103 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 105 - "make_empty"
Cohesion: 0.33
Nodes (3): make_empty(), build(), TestEmptyState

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

### Community 114 - "tables/__init__.py"
Cohesion: 0.10
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 125 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "SignalRecorderMock"
Cohesion: 0.18
Nodes (9): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_() (+1 more)

### Community 131 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 133 - "test_blink_animation.py"
Cohesion: 0.23
Nodes (4): CallbackRecorderMock, alphas(), blink(), target()

### Community 135 - "DSIdentifiable"
Cohesion: 0.08
Nodes (8): _status_icon(), ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart, DSStatusType

### Community 141 - ".from_icon"
Cohesion: 0.17
Nodes (3): DSImageLabel, TestImageLabel, TestImageResolved

### Community 143 - "DSTableColumn"
Cohesion: 0.10
Nodes (8): _band_style(), _DSBand, _DSRowDelegate, _line_height(), _row_height(), DSTableColumn, big_table(), _columns()

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 161 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 167 - "DSPalette"
Cohesion: 0.06
Nodes (18): _calendar_qss(), _DSCompleter, _make_divider(), _style_divider(), ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), _DSHeader (+10 more)

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 171 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 176 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 178 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1191 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **97 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `test_dialog.py`, `DSIdentifiable`, `DSDialog`, `Hashable`, `DSTableColumn`, `test_palette_role.py`, `.__init__`, `tokens/__init__.py`, `DSStatCard`, `make_avatar`, `DSOption`, `pyqt6_qtwidgets`, `dialogs/types.py`, `.__init__`, `with_alpha`, `.palette`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `SnapshotHost`, `.dark_brand`, `make_dialog`, `test_table.py`, `TestPaletteable`, `DSSectionHeader`, `DSContainer`, `make`, `DSBadgeSize`, `DSPaletteable`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `_DSCheckboxItem`, `DSLabel`, `test_date_input.py`, `DSDetailList`, `DSEmptyState`, `DSButtonType`, `make`, `make`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `_DSSegmentButton`, `DSSizeMode`, `DSInputType`, `_DSSearchDelegate`, `DSBadge`, `pyqt6_qtgui`, `TestStatusType`, `_DSInputFrame`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 57 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_snapshot_coverage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1286549707602339 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `SignalRecorderMock`, `TestSelectInputOptions`, `DSPalette`, `Hashable`, `DSOption`, `_DSCombo`, `components/__init__.py`, `._apply_identifier`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._