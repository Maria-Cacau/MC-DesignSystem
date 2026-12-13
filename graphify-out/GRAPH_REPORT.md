# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 273 files · ~93,182 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .css 1, .ttf 1)

## Summary
- 4262 nodes · 9382 edges · 217 communities (114 shown, 103 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 763 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2f2526ca`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- ds_part_name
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
- test_fonts.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- story_code
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- dialogs/types.py
- ComponentPages
- helpers/__init__.py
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
- test_progress_bar.py
- DSDialogAction
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- DSStatusType
- DSSectionHeader
- DSPalette
- make_notice
- DSAreaInput
- qss_color
- DSAvatarProfile
- DSBadgeSize
- make
- accept
- DSCircle
- DSInputGroup
- write_wiki
- DSNotice
- _DSCheckboxItem
- test_detail_list.py
- test_input_group.py
- DSLabel
- .blank
- select_story_ids
- SignalRecorderMock
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- .from_icon
- DSHoverable
- read_asset
- DSDialogModel
- buttons/__init__.py
- make_profile
- DSContainer
- TestIdentifiable
- ButtonBaseHostMock
- render
- DSDateInput
- DSSidebar
- with_alpha
- test_selectable.py
- api.py
- DSScrollArea
- DSTable
- _DSSegmentButton
- components/containers/container.py
- TestHoverable
- make
- make_empty
- .from_pixmap
- TestSidebarHeader
- _DSSearchDelegate
- _DSSegmentLayout
- DSBadge
- render
- test_bar_chart.py
- .from_accent
- parse
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- .__init__
- masks/types.py
- TestIcon
- test_segmented.py
- TestTabsNative
- test_base.py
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
- mocks/__init__.py
- DSButtonBase
- pyqt6_qtwidgets
- painted_columns
- test_select_input.py
- DSDigitSpec
- DSBarChart
- TestPaletteable
- _DSLoopAnimation
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- with_imports
- .__init__
- _DSBarChartCanvas
- make_avatar
- TestSlideAnimation
- ds_paint_bar
- DSPaletteable
- DSIconLabel
- _DSWidgetSlot
- test_identifiable.py
- make
- DSSlideAnimation
- TestSegmentedIndicator
- charts/types.py
- TestBlinkAnimation
- conftest.py
- DSDetailRow
- DSInputType
- make
- TestComponentsRender
- test_image.py
- ds_apply_part_name
- MC Design System
- ink_bounds
- test_input_mask.py
- TestShimmerAnimation
- .test_qss_color
- _DSTableModel
- TestDSDialogActionRole
- TestCellKind
- make
- TestMaskable
- is_running
- HoverableHostSpy
- test_sidebar.py
- _DSPalette
- .__init__
- test_icon_size.py
- _DSBand
- TestSegmentedRequiredSelection
- foundation_pages.py
- TestTextStyle
- _DSDateEdit
- TestDSDetailListIdentifier
- .test_typing_past_maximum_is_locked
- _DSSlot
- _paint
- components/tables/table.py
- _DSInputFrame
- TestSelectableOnWidgets
- TestSidebarItems
- _build
- _DSHeader
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- TestTableDecoration
- test_imageable.py
- test_size_mode.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 174 edges
2. `DSButton` - 74 edges
3. `DSImage` - 70 edges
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

## Communities (217 total, 103 thin omitted)

### Community 1 - "ds_part_name"
Cohesion: 0.13
Nodes (4): ds_key_segment(), ds_part_name(), ds_unique_segments(), TestIdentifierKeySegment

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.08
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.11
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "__main__.py"
Cohesion: 0.10
Nodes (11): without_images(), write_foundations(), _config(), _home(), main(), _wiki(), clone(), _convert() (+3 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (6): DSDialog, build(), TestDialogIdentifier, _form(), _form_error(), _submit()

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
Cohesion: 0.09
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 14 - "test_fonts.py"
Cohesion: 0.11
Nodes (9): load_fonts(), add(), _fonts(), _icon_font_warmed(), image(), FontDatabaseMock, warm_up_icon_font(), _rewarm_icon_font() (+1 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (11): write_components(), DSFontFamily, DSFontFamilyToken, DSLayoutTokens, DSShadowConfig, DSShadows, DSTypographyToken, DSTypographyTokens (+3 more)

### Community 19 - "story_code"
Cohesion: 0.05
Nodes (22): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+14 more)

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
Cohesion: 0.04
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "ComponentPages"
Cohesion: 0.12
Nodes (3): ComponentPages, TestComponentPages, baseline_path()

### Community 27 - "helpers/__init__.py"
Cohesion: 0.05
Nodes (15): _status_icon(), _DSCompleter, ds_scrollbar_setup(), DSScrollBar, DSIdentifiable, DSIdentifierPart, ds_set_style_role(), ds_style_selector() (+7 more)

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
Nodes (15): _recorded(), _story(), _stories_of(), _freeze(), _freeze_shimmer(), _focus_editor(), _hover_month(), _hover_last() (+7 more)

### Community 33 - "make"
Cohesion: 0.07
Nodes (4): make(), render(), TestButton, TestButtonPainting

### Community 35 - "DSSegmented"
Cohesion: 0.09
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "DSOption"
Cohesion: 0.08
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 38 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarIdentifier, TestDSProgressBarRepaint

### Community 39 - "DSDialogAction"
Cohesion: 0.16
Nodes (6): DSDialogAction, make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "test_table.py"
Cohesion: 0.07
Nodes (9): columns(), build(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHighlight, TestTableHover (+1 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSPalette"
Cohesion: 0.07
Nodes (9): ds_scrollbar_style(), _orientation_style(), _view_qss(), DSPalette, TestScrollBarInComponents, TestScrollBarStyle, TestPaletteRole, TestPaletteDefaults (+1 more)

### Community 47 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (13): _check_mode(), _DSAreaEdit, DSAreaInput, DSSizeMode, field_height(), host(), make(), build() (+5 more)

### Community 49 - "qss_color"
Cohesion: 0.12
Nodes (4): qss_color(), make(), TestBadge, TestBadgeBorder

### Community 50 - "DSAvatarProfile"
Cohesion: 0.09
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.12
Nodes (15): if, permissions, secrets, uses, types, jobs, accept, name (+7 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (5): DSCircle, TestCircleIdentifier, TestDSCircle, _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "write_wiki"
Cohesion: 0.16
Nodes (6): pages(), write_wiki(), root(), TestPages, TestWriteWiki, wiki()

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 62 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 64 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.09
Nodes (9): pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff(), _relative() (+1 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 71 - ".from_icon"
Cohesion: 0.08
Nodes (7): DSEmptyState, _style_for(), DSImageLabel, TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, TestImageLabel, _empty_state()

### Community 73 - "read_asset"
Cohesion: 0.14
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 74 - "DSDialogModel"
Cohesion: 0.12
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 75 - "buttons/__init__.py"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "DSContainer"
Cohesion: 0.05
Nodes (7): DSStatCard, DSContainer, TestStatCard, TestStatCardIdentifier, TestContainer, TestContainerIdentifier, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.15
Nodes (4): build(), make(), named(), TestIdentifiable

### Community 79 - "ButtonBaseHostMock"
Cohesion: 0.12
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "render"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.18
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.15
Nodes (5): DSSidebar, _make_divider(), _style_divider(), _selected(), _sidebar()

### Community 83 - "with_alpha"
Cohesion: 0.08
Nodes (5): DSColorTokens, with_alpha(), DSPaletteRole, _token(), TestWithAlpha

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "DSScrollArea"
Cohesion: 0.17
Nodes (4): DSScrollArea, TestScrollAreaBuild, TestScrollAreaPalette, _scroll_area()

### Community 87 - "DSTable"
Cohesion: 0.08
Nodes (9): _check_mode(), DSTable, _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table() (+1 more)

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_pixmap"
Cohesion: 0.15
Nodes (3): TestImagePadded, TestImageResolved, TestImageSized

### Community 99 - "DSBadge"
Cohesion: 0.10
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "render"
Cohesion: 0.21
Nodes (4): TestDSProgressBarPainting, TestDSProgressBarShimmer, close(), render()

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 103 - "parse"
Cohesion: 0.13
Nodes (5): ComponentDoc, parse(), TestParse, _items(), TestComponentDocs

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (6): DSButton, build(), TestButtonIdentifier, _button(), _button_row(), _warning()

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - ".__init__"
Cohesion: 0.15
Nodes (3): _DSRowDelegate, _DSTableView, _row_height()

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 112 - "test_segmented.py"
Cohesion: 0.21
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "test_base.py"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 119 - "DSAvatar"
Cohesion: 0.10
Nodes (4): DSAvatar, initials_from_name(), TestAvatarIdentifier, TestInitialsFromName

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.14
Nodes (7): DSTableColumn, big_table(), make(), table(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 125 - "DSBarChartItem"
Cohesion: 0.17
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "recheck.yml"
Cohesion: 0.14
Nodes (13): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+5 more)

### Community 133 - "mocks/__init__.py"
Cohesion: 0.16
Nodes (7): CallbackRecorderMock, positions(), shimmer(), target(), positions(), slide(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 136 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 137 - "test_select_input.py"
Cohesion: 0.20
Nodes (10): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+2 more)

### Community 140 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "DSPaletteable"
Cohesion: 0.05
Nodes (11): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSPaletteable (+3 more)

### Community 153 - "DSIconLabel"
Cohesion: 0.25
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "test_identifiable.py"
Cohesion: 0.20
Nodes (3): build(), Page, IdentifiableHostMock

### Community 156 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 162 - "TestBlinkAnimation"
Cohesion: 0.12
Nodes (4): alphas(), blink(), target(), TestBlinkAnimation

### Community 163 - "conftest.py"
Cohesion: 0.05
Nodes (14): slug(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), _draw(), _run(), _public_widgets(), TestSnapshotCoverage (+6 more)

### Community 166 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 167 - "TestComponentsRender"
Cohesion: 0.22
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 171 - "ink_bounds"
Cohesion: 0.39
Nodes (3): _is_light(), TestButtonTextElision, ink_bounds()

### Community 180 - "make"
Cohesion: 0.17
Nodes (5): make(), build(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 191 - "_DSBand"
Cohesion: 0.10
Nodes (4): _DSBand, _pad_left(), _text_color(), DSTextStyle

### Community 193 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 202 - "components/tables/table.py"
Cohesion: 0.12
Nodes (13): _as_badge(), _band_style(), _cell_text(), _column_style(), _header_font(), _header_height(), _line_height(), _text_width() (+5 more)

### Community 207 - "_build"
Cohesion: 0.50
Nodes (5): _accent_palette(), _build(), build(), _build_constrained(), build()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1387 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **103 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `.dark_brand`, `pyqt6_qtwidgets`, `DSDialog`, `DSBarChart`, `TestPaletteable`, `Components available`, `.__init__`, `tokens/__init__.py`, `.__init__`, `make_avatar`, `DSPaletteable`, `dialogs/types.py`, `DSSelectInput`, `helpers/__init__.py`, `make`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `conftest.py`, `DSOption`, `DSInputType`, `DSDialogAction`, `make`, `test_table.py`, `DSStatusType`, `DSSectionHeader`, `make_notice`, `DSAreaInput`, `_DSTableModel`, `qss_color`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `DSNotice`, `_DSCheckboxItem`, `.__init__`, `DSLabel`, `_DSBand`, `foundation_pages.py`, `DSStatusBar`, `DSDetailList`, `.from_icon`, `_DSSlot`, `components/tables/table.py`, `buttons/__init__.py`, `_DSInputFrame`, `DSContainer`, `_DSHeader`, `DSDateInput`, `DSSidebar`, `with_alpha`, `DSScrollArea`, `_DSSegmentButton`, `components/containers/container.py`, `make`, `_DSSearchDelegate`, `DSBadge`, `render`, `.from_accent`, `TestStatusType`, `.__init__`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 64 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 64 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ds_part_name` be split into smaller, more focused modules?**
  _Cohesion score 0.13405797101449277 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSButtonBase`, `DSDialog`, `Components available`, `story_code`, `DSPaletteable`, `helpers/__init__.py`, `components/__init__.py`, `_DSNavItemButton`, `test_image.py`, `DSAvatarProfile`, `DSNotice`, `.blank`, `.from_icon`, `buttons/__init__.py`, `ButtonBaseHostMock`, `DSDateInput`, `.from_pixmap`, `DSButton`, `DSAvatar`, `DSNavItem`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._