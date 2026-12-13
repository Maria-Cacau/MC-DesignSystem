# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 270 files · ~91,344 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .css 1, .ttf 1)

## Summary
- 4179 nodes · 9169 edges · 222 communities (115 shown, 107 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 749 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b083a2d5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- DSStory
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
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- DSStatCard
- wiki-sync
- make
- DSLoadingHandler
- DSOption
- DSSelectInput
- dialogs/__init__.py
- components/tables/table.py
- components/dialogs/dialog.py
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
- TestDSProgressBar
- make_dialog
- TestTableColumns
- TestMaskHandler
- DSSelectable
- bump
- DSStatusType
- DSSectionHeader
- DSPalette
- write_wiki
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
- .blank
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- mocks/__init__.py
- DSDialogModel
- DSButtonType
- make_profile
- DSContainer
- TestIdentifiable
- test_base.py
- render
- DSDateInput
- DSSidebar
- with_alpha
- test_selectable.py
- api.py
- LoadingHandlerSpy
- DSTable
- _DSSegmentButton
- dataclasses
- TestHoverable
- make
- make_empty
- with_imports
- TestSidebarHeader
- DSBarChart
- _DSSegmentLayout
- DSBadge
- test_progress_bar.py
- test_bar_chart.py
- make_notice
- component_pages.py
- TestStatusType
- DSButton
- test_paletteable.py
- TestStyleRole
- test_area_input.py
- masks/types.py
- TestIcon
- test_package.py
- test_segmented.py
- TestTabsNative
- make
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
- SignalRecorderMock
- TestSidebarSelection
- recheck.yml
- on_modal
- CallbackRecorderMock
- DSButtonBase
- DSIdentifiable
- .from_icon
- DSDigitSpec
- DSSizeMode
- is_running
- _DSLoopAnimation
- DSInputValidator
- .from_pixmap
- stories/inputs/text_input.py
- .__init__
- stories/buttons/button.py
- _DSBarChartCanvas
- make_avatar
- TestSlideAnimation
- tokens/__init__.py
- DSIconLabel
- _DSWidgetSlot
- make
- TestSegmentedIndicator
- DSBarChartStyle
- DSShadowConfig
- .from_accent
- TestBlinkAnimation
- baseline_path
- DSDetailRow
- DSInputType
- make
- content_bounds
- test_image.py
- MC Design System
- ink_bounds
- test_input_mask.py
- TestShimmerAnimation
- test_colors.py
- _DSTableModel
- dialogs/test_types.py
- test_cell_kind.py
- make
- test_maskable.py
- .dark_brand
- DSSlideAnimation
- HoverableHostSpy
- test_sidebar.py
- TestPaletteDefaults
- .__init__
- test_icon_size.py
- stories/tables/table.py
- _DSBand
- _DSAreaEdit
- stories/avatars/avatar.py
- test_text_style.py
- _DSDateEdit
- TestDSDetailListIdentifier
- .test_typing_past_maximum_is_locked
- stories/indicators/progress_bar.py
- ds_paint_bar
- tables/__init__.py
- _DSInputFrame
- test_badge.py
- TestSidebarItems
- .initials
- TestDSBarChartStyle
- TestTableDecoration
- TestTableHeight
- test_size_mode.py
- _DSTableView

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 173 edges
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

## Communities (222 total, 107 thin omitted)

### Community 1 - "DSStory"
Cohesion: 0.19
Nodes (3): _public_widgets(), TestSnapshotCoverage, DSStory

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.09
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.10
Nodes (11): click(), form(), build(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog() (+3 more)

### Community 6 - "__main__.py"
Cohesion: 0.07
Nodes (14): _colors(), _swatches(), _type_sample(), _typography(), write_foundations(), _config(), _home(), main() (+6 more)

### Community 7 - "make"
Cohesion: 0.14
Nodes (7): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (11): DSDialog, DSDialogAction, build(), TestDialogIdentifier, TestDSDialogAction, _confirm(), _form(), _form_error() (+3 more)

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "pipeline"
Cohesion: 0.09
Nodes (21): jobs, pipeline, name, on, pull_request, permissions, actions, contents (+13 more)

### Community 11 - "Como contribuir"
Cohesion: 0.11
Nodes (17): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Site de documentação, Snapshots no PR, Testes locais (+9 more)

### Community 12 - "DSTextInput"
Cohesion: 0.09
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 14 - "conftest.py"
Cohesion: 0.08
Nodes (12): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), TestSelectStoryIds, TestSnapshots, font_report() (+4 more)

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

### Community 26 - "components/tables/table.py"
Cohesion: 0.06
Nodes (18): _DSBarChartGeometry, _band_style(), _cell_text(), _column_style(), _DSHeader, _header_font(), _header_height(), _line_height() (+10 more)

### Community 27 - "components/dialogs/dialog.py"
Cohesion: 0.06
Nodes (12): _ink_center(), _measure_ink_center(), DSButtonState, glyph(), icon_font(), paint_icon(), DSImageable, _calendar_qss() (+4 more)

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
Cohesion: 0.09
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "TestSelectInputOptions"
Cohesion: 0.11
Nodes (3): make(), build(), TestSelectInputOptions

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.18
Nodes (3): make_dialog(), TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "DSStatusType"
Cohesion: 0.10
Nodes (3): _status_icon(), DSStatusType, _bar()

### Community 45 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSPalette"
Cohesion: 0.06
Nodes (15): _DSCompleter, _DSSearchDelegate, _make_divider(), _style_divider(), ds_scrollbar_style(), _orientation_style(), _view_qss(), ds_set_style_role() (+7 more)

### Community 47 - "write_wiki"
Cohesion: 0.16
Nodes (6): pages(), write_wiki(), root(), TestPages, TestWriteWiki, wiki()

### Community 48 - "DSAreaInput"
Cohesion: 0.12
Nodes (5): DSAreaInput, TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 50 - "DSAvatarProfile"
Cohesion: 0.14
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.11
Nodes (5): DSCircle, TestCircleIdentifier, TestDSCircle, _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.09
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSScrollArea"
Cohesion: 0.09
Nodes (8): DSScrollArea, ds_scrollbar_setup(), DSScrollBar, TestScrollAreaBuild, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 57 - "DSNotice"
Cohesion: 0.10
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.12
Nodes (5): DSLabel, build(), TestLabelIdentifier, _container(), _scroll_area()

### Community 62 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 64 - "make"
Cohesion: 0.19
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.08
Nodes (10): pytest_collection_modifyitems(), pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff() (+2 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.09
Nodes (3): DSStatusBar, build(), TestStatusBarIdentifier

### Community 71 - "DSEmptyState"
Cohesion: 0.08
Nodes (5): DSEmptyState, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "mocks/__init__.py"
Cohesion: 0.07
Nodes (10): read_asset(), DSFontFamilyToken, load_fonts(), _fonts(), ReadAssetSpy, FontDatabaseMock, TestReadAsset, _rewarm_icon_font() (+2 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel

### Community 75 - "DSButtonType"
Cohesion: 0.09
Nodes (5): DSButtonType, DSButtonWidth, load(), _button_row(), _warning()

### Community 77 - "DSContainer"
Cohesion: 0.12
Nodes (3): DSContainer, TestContainer, TestContainerIdentifier

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "test_base.py"
Cohesion: 0.13
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "render"
Cohesion: 0.22
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.17
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "with_alpha"
Cohesion: 0.07
Nodes (6): DSColorTokens, _DSPalette, with_alpha(), DSIconStyle, _token(), TestPaletteDerived

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "LoadingHandlerSpy"
Cohesion: 0.11
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 87 - "DSTable"
Cohesion: 0.08
Nodes (9): _as_badge(), _check_mode(), DSTable, big_table(), _column_highlight(), _column_style(), _columns(), _row_highlight() (+1 more)

### Community 89 - "dataclasses"
Cohesion: 0.08
Nodes (4): DSContainerStyle, _style_for(), DSLayoutTokens, TestPaletteRole

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 99 - "DSBadge"
Cohesion: 0.10
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (8): TestDSProgressBarIdentifier, TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarShimmer, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 102 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 103 - "component_pages.py"
Cohesion: 0.07
Nodes (9): write_components(), ComponentDoc, parse(), TestParse, site(), TestCatalog, TestFoundationPages, _items() (+1 more)

### Community 105 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 106 - "test_paletteable.py"
Cohesion: 0.11
Nodes (6): image_widget(), TestImageable, palette_case(), make(), TestPaletteable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "test_area_input.py"
Cohesion: 0.21
Nodes (5): field_height(), host(), make(), build(), TestAreaInput

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 112 - "test_segmented.py"
Cohesion: 0.13
Nodes (7): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard, TestSegmentedLayout, reference_option_rects()

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "make"
Cohesion: 0.21
Nodes (3): enter(), make(), TestDSButtonBaseVisualState

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 120 - "DSNavItem"
Cohesion: 0.23
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.09
Nodes (12): DSTableColumn, columns(), make(), build(), rows(), table(), TestTableColumnStyle, TestTableContent (+4 more)

### Community 125 - "DSBarChartItem"
Cohesion: 0.16
Nodes (3): _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "SignalRecorderMock"
Cohesion: 0.18
Nodes (9): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_() (+1 more)

### Community 131 - "recheck.yml"
Cohesion: 0.14
Nodes (13): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+5 more)

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.12
Nodes (10): CallbackRecorderMock, alphas(), blink(), target(), positions(), shimmer(), target(), positions() (+2 more)

### Community 135 - "DSIdentifiable"
Cohesion: 0.10
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 137 - ".from_icon"
Cohesion: 0.17
Nodes (3): DSImageLabel, TestImageLabel, TestImageResolved

### Community 139 - "DSSizeMode"
Cohesion: 0.16
Nodes (3): _check_mode(), _check_mode(), DSSizeMode

### Community 144 - "stories/inputs/text_input.py"
Cohesion: 0.13
Nodes (6): _focus_editor(), _hover_month(), _hover_last(), focus(), hover(), DSPendingStory

### Community 146 - "stories/buttons/button.py"
Cohesion: 0.43
Nodes (5): _build(), build(), _build_constrained(), build(), _stories_of()

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "tokens/__init__.py"
Cohesion: 0.05
Nodes (3): DSPaletteable, DSShimmerAnimation, DSShadows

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
Cohesion: 0.10
Nodes (6): ComponentPages, slug(), without_images(), TestComponentPages, baseline_path(), component_slug()

### Community 167 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 171 - "ink_bounds"
Cohesion: 0.33
Nodes (3): _is_light(), TestButtonTextElision, ink_bounds()

### Community 175 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 182 - ".dark_brand"
Cohesion: 0.13
Nodes (3): _label(), SnapshotHost, TestPaletteDarkBrand

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 190 - "stories/tables/table.py"
Cohesion: 0.40
Nodes (3): _actions_cell(), _hover_second_row(), _widget_cells()

### Community 191 - "_DSBand"
Cohesion: 0.08
Nodes (5): _DSBand, _DSRowDelegate, _DSSlot, _pad_left(), DSTableBadge

### Community 200 - "ds_paint_bar"
Cohesion: 0.14
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 202 - "tables/__init__.py"
Cohesion: 0.13
Nodes (3): DSCellKind, DSTableRow, TestTableHighlight

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1359 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **107 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `test_dialog.py`, `__main__.py`, `DSDialog`, `Hashable`, `DSSizeMode`, `Components available`, `.__init__`, `DSStatCard`, `make_avatar`, `DSOption`, `tokens/__init__.py`, `components/tables/table.py`, `components/dialogs/dialog.py`, `make`, `TestCheckbox`, `.from_accent`, `_DSNavItemButton`, `DSSegmented`, `make`, `DSInputType`, `make`, `make_dialog`, `.__init__`, `ink_bounds`, `DSStatusType`, `DSSectionHeader`, `_DSTableModel`, `make`, `DSAvatarProfile`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `.dark_brand`, `DSNotice`, `_DSCheckboxItem`, `DSScrollArea`, `.__init__`, `DSLabel`, `TestPaletteDefaults`, `_DSBand`, `.set_palette`, `DSDetailList`, `DSStatusBar`, `DSButtonType`, `_DSInputFrame`, `DSContainer`, `DSDateInput`, `DSSidebar`, `with_alpha`, `_DSSegmentButton`, `dataclasses`, `make`, `DSBadge`, `test_progress_bar.py`, `make_notice`, `TestStatusType`, `test_paletteable.py`, `test_tabs.py`, `DSAvatar`, `DSTableColumn`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 63 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSButtonBase`, `DSDialog`, `.from_icon`, `Components available`, `.from_pixmap`, `tokens/__init__.py`, `components/dialogs/dialog.py`, `components/__init__.py`, `_DSNavItemButton`, `test_image.py`, `DSPalette`, `DSAvatarProfile`, `DSNotice`, `.blank`, `stories/avatars/avatar.py`, `DSEmptyState`, `DSButtonType`, `test_base.py`, `DSDateInput`, `dataclasses`, `DSButton`, `DSAvatar`, `DSNavItem`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSProgressBar` be split into smaller, more focused modules?**
  _Cohesion score 0.08923076923076922 - nodes in this community are weakly interconnected._