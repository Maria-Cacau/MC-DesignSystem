# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 271 files · ~91,268 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .css 1, .ttf 1)

## Summary
- 4181 nodes · 9169 edges · 225 communities (114 shown, 111 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 749 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8818e766`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- test_snapshot_coverage.py
- publish
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- ci.yml
- make
- DSDialog
- policies
- workflow-audit.yml
- Como contribuir
- DSTextInput
- Components available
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
- dialogs/__init__.py
- DSPalette
- pyqt6_qtcore
- TestSelectInputSearch
- DSImage
- TestCheckbox
- DSStory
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
- DSPaletteable
- wiki.py
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- make
- accept
- DSCircle
- DSInputGroup
- test_scroll_bar.py
- DSNotice
- _DSCheckboxItem
- render
- test_input_group.py
- DSLabel
- .from_pixmap
- .from_icon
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
- snapshot
- TestIdentifiable
- test_base.py
- render
- DSDateInput
- with_alpha
- test_selectable.py
- api.py
- LoadingHandlerSpy
- DSTable
- _DSSegmentButton
- components/containers/container.py
- TestHoverable
- make
- make_empty
- parse
- TestSidebarHeader
- _DSSearchDelegate
- DSBarChart
- _DSSegmentLayout
- DSBadge
- render
- test_bar_chart.py
- DSScrollArea
- component_pages.py
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- ._refresh_content_widths
- masks/types.py
- TestIcon
- test_package.py
- test_segmented.py
- TestTabsNative
- ._apply_row_heights
- test_tabs.py
- DSMaskable
- TestInputValidator
- TestTableIdentifier
- DSAvatar
- DSSidebar
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- DSBarChartItem
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_select_input.py
- TestSidebarSelection
- .blank
- on_modal
- mocks/__init__.py
- DSButtonBase
- helpers/__init__.py
- DSImageLabel
- DSDigitSpec
- .__init__
- is_running
- _DSLoopAnimation
- DSInputValidator
- painted_columns
- stories/inputs/text_input.py
- .__init__
- stories/buttons/button.py
- _DSBarChartCanvas
- make_avatar
- TestSlideAnimation
- pyqt6_qtwidgets
- DSIconLabel
- _DSWidgetSlot
- make
- TestSegmentedIndicator
- DSBarChartStyle
- test_component_docs.py
- TestBlinkAnimation
- baseline_path
- DSDetailRow
- DSInputType
- make
- _DSPalette
- test_image.py
- MC Design System
- TestPaletteable
- test_input_mask.py
- TestShimmerAnimation
- _DSTableModel
- dialogs/test_types.py
- TestCellKind
- make
- test_maskable.py
- SnapshotHost
- DSSlideAnimation
- HoverableHostSpy
- test_sidebar.py
- .dark_brand
- .__init__
- test_icon_size.py
- _DSBand
- .test_buttons_match_reference_option_rects_at_every_width
- components/__init__.py
- TestTextStyle
- _DSDateEdit
- TestDSDetailListIdentifier
- stories/dialogs/dialog.py
- .test_typing_past_maximum_is_locked
- stories/indicators/progress_bar.py
- _paint
- tables/types.py
- _DSInputFrame
- TestSidebarItems
- .initials
- ds_paint_bar
- test_slide_animation.py
- TestSelectableOnWidgets
- _search.py
- _DSTableView
- TestSegmentedRequiredSelection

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

## Communities (225 total, 111 thin omitted)

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.09
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (18): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+10 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.11
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (3): DSDialog, build(), TestDialogIdentifier

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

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
Cohesion: 0.07
Nodes (13): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), TestSelectStoryIds, font_report() (+5 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (6): DSFontFamily, DSFontFamilyToken, DSLayoutTokens, DSTextStyle, DSTypographyToken, DSTypographyTokens

### Community 19 - "DSContainer"
Cohesion: 0.05
Nodes (7): DSStatCard, DSContainer, TestStatCard, TestStatCardIdentifier, TestContainer, TestContainerIdentifier, _container()

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.15
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 23 - "DSCheckbox"
Cohesion: 0.11
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.05
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "DSPalette"
Cohesion: 0.06
Nodes (18): _calendar_qss(), ds_scrollbar_style(), _orientation_style(), _check_mode(), _DSHeader, _line_height(), _row_height(), _text_color() (+10 more)

### Community 27 - "pyqt6_qtcore"
Cohesion: 0.06
Nodes (9): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSIcon (+1 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSStory"
Cohesion: 0.11
Nodes (3): _story(), DSStory, DSStoryState

### Community 33 - "make"
Cohesion: 0.06
Nodes (7): _is_light(), make(), render(), TestButton, TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 35 - "DSSegmented"
Cohesion: 0.10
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
Cohesion: 0.19
Nodes (5): DSDialogAction, make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.10
Nodes (8): columns(), build(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTablePalette

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "DSStatusType"
Cohesion: 0.11
Nodes (3): _status_icon(), DSStatusType, _bar()

### Community 45 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSPaletteable"
Cohesion: 0.06
Nodes (8): _DSBarChartGeometry, _make_divider(), _style_divider(), DSPaletteable, ds_set_style_role(), ds_style_selector(), DSStyleRole, DSLabelStyle

### Community 47 - "wiki.py"
Cohesion: 0.09
Nodes (11): _wiki(), clone(), _convert(), pages(), _slug(), WikiPage, write_wiki(), root() (+3 more)

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (11): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, TestAreaInputIdentifier (+3 more)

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

### Community 56 - "test_scroll_bar.py"
Cohesion: 0.15
Nodes (5): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 57 - "DSNotice"
Cohesion: 0.11
Nodes (3): DSNotice, build(), _notice()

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
Cohesion: 0.13
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 63 - ".from_icon"
Cohesion: 0.13
Nodes (5): TestNoticeBackground, TestNoticeIdentifier, TestImageResolved, _button_row(), _warning()

### Community 64 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.09
Nodes (9): pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff(), _relative() (+1 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.08
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "test_fonts.py"
Cohesion: 0.10
Nodes (8): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, _rewarm_icon_font(), TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, identified_dialog()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "test_base.py"
Cohesion: 0.07
Nodes (10): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState, ButtonBaseAbstractHost, ButtonBaseCheckedSpy (+2 more)

### Community 80 - "render"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "with_alpha"
Cohesion: 0.07
Nodes (7): DSColorTokens, with_alpha(), DSIconStyle, _token(), TestColorSources, TestQssColor, TestWithAlpha

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "LoadingHandlerSpy"
Cohesion: 0.12
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 87 - "DSTable"
Cohesion: 0.10
Nodes (10): DSTable, big_table(), _actions_cell(), _column_highlight(), _column_style(), _columns(), _hover_second_row(), _row_highlight() (+2 more)

### Community 89 - "components/containers/container.py"
Cohesion: 0.13
Nodes (3): DSContainerStyle, DSShadowConfig, DSShadows

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 94 - "parse"
Cohesion: 0.13
Nodes (4): parse(), with_imports(), TestParse, TestWithImports

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "render"
Cohesion: 0.21
Nodes (4): TestDSProgressBarPainting, TestDSProgressBarShimmer, close(), render()

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 102 - "DSScrollArea"
Cohesion: 0.21
Nodes (3): DSScrollArea, TestScrollAreaBuild, _scroll_area()

### Community 103 - "component_pages.py"
Cohesion: 0.07
Nodes (15): without_images(), write_components(), ComponentDoc, _colors(), _swatches(), _type_sample(), _typography(), write_foundations() (+7 more)

### Community 105 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "._refresh_content_widths"
Cohesion: 0.18
Nodes (5): _as_badge(), _band_style(), _cell_text(), _column_style(), DSTableBadge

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

### Community 114 - "._apply_row_heights"
Cohesion: 0.13
Nodes (4): _header_font(), _header_height(), _text_width(), _wrapped_height()

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 120 - "DSSidebar"
Cohesion: 0.19
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "DSTableColumn"
Cohesion: 0.15
Nodes (6): DSTableColumn, make(), table(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 125 - "DSBarChartItem"
Cohesion: 0.15
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_select_input.py"
Cohesion: 0.20
Nodes (10): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+2 more)

### Community 133 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (8): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target(), positions(), shimmer(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "helpers/__init__.py"
Cohesion: 0.05
Nodes (9): _check_mode(), ds_scrollbar_setup(), DSSizeMode, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable (+1 more)

### Community 143 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 144 - "stories/inputs/text_input.py"
Cohesion: 0.13
Nodes (6): _focus_editor(), _hover_month(), _hover_last(), focus(), hover(), DSPendingStory

### Community 146 - "stories/buttons/button.py"
Cohesion: 0.43
Nodes (5): _build(), build(), _build_constrained(), build(), _stories_of()

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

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
Cohesion: 0.11
Nodes (5): ComponentPages, slug(), TestComponentPages, TestSnapshots, baseline_path()

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 171 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 178 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 180 - "make"
Cohesion: 0.17
Nodes (5): make(), build(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "test_sidebar.py"
Cohesion: 0.22
Nodes (6): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette

### Community 191 - "_DSBand"
Cohesion: 0.08
Nodes (4): _DSBand, _DSRowDelegate, _DSSlot, _pad_left()

### Community 197 - "stories/dialogs/dialog.py"
Cohesion: 0.29
Nodes (5): _confirm(), _form(), _form_error(), _notice(), _submit()

### Community 202 - "tables/types.py"
Cohesion: 0.11
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 212 - "test_slide_animation.py"
Cohesion: 0.47
Nodes (3): positions(), slide(), target()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1358 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **111 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `helpers/__init__.py`, `DSDialog`, `Hashable`, `.__init__`, `Components available`, `.__init__`, `tokens/__init__.py`, `DSContainer`, `make_avatar`, `pyqt6_qtwidgets`, `pyqt6_qtcore`, `make`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSOption`, `DSInputType`, `DSDialogAction`, `make`, `.__init__`, `test_table.py`, `TestPaletteable`, `DSStatusType`, `DSSectionHeader`, `DSPaletteable`, `_DSTableModel`, `make`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `SnapshotHost`, `DSNotice`, `_DSCheckboxItem`, `.dark_brand`, `.__init__`, `DSLabel`, `_DSBand`, `DSStatusBar`, `DSDetailList`, `DSEmptyState`, `DSButtonType`, `_DSInputFrame`, `DSDateInput`, `.add_group`, `with_alpha`, `_search.py`, `_DSSegmentButton`, `components/containers/container.py`, `make`, `_DSSearchDelegate`, `DSBadge`, `render`, `DSScrollArea`, `component_pages.py`, `TestStatusType`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 63 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `.blank`, `DSButtonBase`, `DSDialog`, `DSImageLabel`, `Components available`, `pyqt6_qtcore`, `_DSNavItemButton`, `test_image.py`, `DSPaletteable`, `DSAvatarProfile`, `DSNotice`, `.from_pixmap`, `.from_icon`, `components/__init__.py`, `DSEmptyState`, `DSButtonType`, `test_base.py`, `DSDateInput`, `DSButton`, `DSAvatar`, `DSSidebar`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSProgressBar` be split into smaller, more focused modules?**
  _Cohesion score 0.08923076923076922 - nodes in this community are weakly interconnected._