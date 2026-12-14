# Graph Report - MC-DesignSystem  (2026-12-14)

## Corpus Check
- 277 files · ~94,885 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .css 1, .ttf 1)

## Summary
- 4323 nodes · 9553 edges · 225 communities (114 shown, 111 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 784 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f783d9c3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- pyqt6_qtwidgets
- publish
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- component_pages.py
- make
- DSDialog
- policies
- pipeline
- Como contribuir
- DSTextInput
- Components available
- TestButtonPainting
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSOption
- DSSelectInput
- dialogs/types.py
- ComponentPages
- wiki.py
- TestSelectInputSearch
- DSImage
- TestCheckbox
- make_notice
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- test_select_input.py
- TestDSProgressBarShimmer
- DSDialogAction
- .from_accent
- TestMaskHandler
- DSSelectable
- bump
- DSSectionHeader
- DSPalette
- DSStatCard
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- make
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- render
- test_input_group.py
- DSLabel
- .blank
- DSImageLabel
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
- buttons/__init__.py
- make_profile
- DSContainer
- TestIdentifiable
- ButtonBaseHostMock
- test_bar_chart.py
- DSDateInput
- DSSidebar
- frames
- test_selectable.py
- api.py
- DSScrollArea
- DSTable
- _DSSegmentButton
- test_story_code.py
- TestHoverable
- make
- make_empty
- .from_pixmap
- _DSCheckboxItem
- _DSSearchDelegate
- DSBarChart
- _DSSegmentLayout
- DSBadge
- test_area_input.py
- make_rows
- component_slug
- re
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- .__init__
- masks/types.py
- TestIcon
- components/tables/table.py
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
- .dark_brand
- TestSidebarSelection
- recheck.yml
- on_modal
- mocks/__init__.py
- DSButtonBase
- helpers/__init__.py
- test_progress_bar.py
- parse
- DSDigitSpec
- DSSizeMode
- ds_scrollbar_style
- _DSLoopAnimation
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- TestPaletteable
- .__init__
- stories/inputs/text_input.py
- make_avatar
- TestSlideAnimation
- _Clock
- buttons/base.py
- DSIconLabel
- test_widget_slot.py
- ds_scrollbar_setup
- make
- .initials
- TestSegmentedIndicator
- components/charts/bar_chart.py
- states.py
- TestBlinkAnimation
- conftest.py
- DSDetailRow
- DSInputType
- make
- TestSidebarHeader
- .from_icon
- stories/tables/table.py
- MC Design System
- select_story_ids
- test_input_mask.py
- TestTableHighlight
- TestShimmerAnimation
- qss_color
- _DSTableModel
- TestDSDialogActionRole
- TestCellKind
- make
- TestMaskable
- _search.py
- test_sidebar.py
- _DSPalette
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- .__init__
- test_icon_size.py
- _DSBand
- TestTextStyle
- _DSDateEdit
- TestDSDetailListIdentifier
- .test_paste
- _paint
- components/cards/stat_card.py
- _DSInputFrame
- TestSidebarItems
- TestDSBarChartIdentifier
- _DSWidgetSlot
- test_checkbox.py
- TestTableDecoration
- TestDSProgressBarIdentifier
- test_size_mode.py
- is_running
- _build
- ds_paint_bar
- DSSlideAnimation
- HoverableHostSpy
- TestTableColumns

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 175 edges
2. `DSButton` - 74 edges
3. `DSImage` - 70 edges
4. `qss_color()` - 69 edges
5. `DSSelectInput` - 62 edges
6. `DSTable` - 60 edges
7. `DSIdentifiable` - 54 edges
8. `DSDialog` - 52 edges
9. `DSPaletteable` - 52 edges
10. `DSSegmented` - 52 edges

## Surprising Connections (you probably didn't know these)
- `Colors` --references--> `DSPalette`  [INFERRED]
  README.md → src/mc_designsystem/tokens/_palette.py
- `Site de documentação` --references--> `DSMotionStory`  [INFERRED]
  CONTRIBUTING.md → tests/support/story.py
- `Components available` --references--> `DSAvatar`  [INFERRED]
  README.md → src/mc_designsystem/components/avatars/avatar.py
- `Components available` --references--> `DSAvatarProfile`  [INFERRED]
  README.md → src/mc_designsystem/components/avatars/avatar_profile.py
- `Components available` --references--> `DSBadge`  [INFERRED]
  README.md → src/mc_designsystem/components/badges/badge.py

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
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.12
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "component_pages.py"
Cohesion: 0.05
Nodes (20): without_images(), write_components(), _colors(), _swatches(), _type_sample(), _typography(), write_foundations(), _config() (+12 more)

### Community 7 - "make"
Cohesion: 0.14
Nodes (7): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (5): DSDialog, TestDialogIdentifier, _form(), _form_error(), _submit()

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
Cohesion: 0.08
Nodes (4): DSTextInput, build(), TestTextInputIdentifier, build()

### Community 13 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 14 - "TestButtonPainting"
Cohesion: 0.15
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (14): DSColorTokens, with_alpha(), DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSPaletteRole, _token() (+6 more)

### Community 19 - "story_code.py"
Cohesion: 0.06
Nodes (23): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+15 more)

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.15
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 22 - "DSLoadingHandler"
Cohesion: 0.06
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 23 - "DSOption"
Cohesion: 0.08
Nodes (7): DSCheckbox, DSOption, TestCheckboxIdentifier, TestOption, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 27 - "wiki.py"
Cohesion: 0.09
Nodes (11): _wiki(), clone(), _convert(), pages(), _slug(), WikiPage, write_wiki(), root() (+3 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 35 - "DSSegmented"
Cohesion: 0.09
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.08
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 39 - "DSDialogAction"
Cohesion: 0.15
Nodes (7): DSDialogAction, make_dialog(), build(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogAction

### Community 41 - "TestMaskHandler"
Cohesion: 0.22
Nodes (5): cursor(), key(), make(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSPalette"
Cohesion: 0.07
Nodes (7): _text_color(), DSPalette, TestScrollBarStyle, TestTablePalette, TestPaletteRole, TestPaletteDefaults, TestPaletteDerived

### Community 47 - "DSStatCard"
Cohesion: 0.11
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.11
Nodes (6): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 49 - "make"
Cohesion: 0.13
Nodes (3): make(), TestBadge, TestBadgeBorder

### Community 50 - "DSAvatarProfile"
Cohesion: 0.13
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.12
Nodes (15): if, permissions, secrets, uses, types, jobs, accept, name (+7 more)

### Community 54 - "DSCircle"
Cohesion: 0.11
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.05
Nodes (19): _story(), _stories_of(), _freeze(), _freeze_shimmer(), _hover_month(), _hover_last(), _bar(), _hover_second_row() (+11 more)

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (3): DSNotice, build(), TestNoticeIdentifier

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 64 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (4): make(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.11
Nodes (7): pytest_collection_modifyitems(), pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (3): DSStatusBar, build(), TestStatusBarIdentifier

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (6): DSEmptyState, _style_for(), build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "load_fonts"
Cohesion: 0.11
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.12
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 75 - "buttons/__init__.py"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "DSContainer"
Cohesion: 0.10
Nodes (4): DSContainer, TestContainer, TestContainerIdentifier, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.06
Nodes (11): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock (+3 more)

### Community 79 - "ButtonBaseHostMock"
Cohesion: 0.12
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "test_bar_chart.py"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.15
Nodes (5): DSSidebar, _make_divider(), _style_divider(), _selected(), _sidebar()

### Community 83 - "frames"
Cohesion: 0.11
Nodes (5): frames(), _changed(), _story(), TestMotion, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "DSScrollArea"
Cohesion: 0.21
Nodes (3): DSScrollArea, TestScrollAreaBuild, _scroll_area()

### Community 89 - "test_story_code.py"
Cohesion: 0.21
Nodes (7): story_code(), _draw(), _run(), _story(), TestStoryCode, _with_code(), build()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_pixmap"
Cohesion: 0.11
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "component_slug"
Cohesion: 0.09
Nodes (5): slug(), TestComponentPages, _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (6): DSButton, build(), TestButtonIdentifier, _button(), _button_row(), _warning()

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - ".__init__"
Cohesion: 0.10
Nodes (4): _check_mode(), _DSRowDelegate, _DSTableView, _row_height()

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "components/tables/table.py"
Cohesion: 0.11
Nodes (13): _as_badge(), _band_style(), _cell_text(), _column_style(), _header_font(), _header_height(), _line_height(), _text_width() (+5 more)

### Community 112 - "test_segmented.py"
Cohesion: 0.21
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "make"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.09
Nodes (12): DSTableColumn, columns(), make(), build(), rows(), table(), TestTableColumnStyle, TestTableContent (+4 more)

### Community 125 - "DSBarChartItem"
Cohesion: 0.13
Nodes (4): _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "recheck.yml"
Cohesion: 0.14
Nodes (13): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+5 more)

### Community 133 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (8): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target(), positions(), slide(), target()

### Community 135 - "helpers/__init__.py"
Cohesion: 0.05
Nodes (14): _status_icon(), DSImageable, DSPaletteable, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable (+6 more)

### Community 136 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 137 - "parse"
Cohesion: 0.12
Nodes (5): ComponentDoc, parse(), with_imports(), TestParse, TestWithImports

### Community 139 - "DSSizeMode"
Cohesion: 0.17
Nodes (3): _check_mode(), _check_mode(), DSSizeMode

### Community 140 - "ds_scrollbar_style"
Cohesion: 0.22
Nodes (3): ds_scrollbar_style(), TestScrollBarInComponents, _list()

### Community 144 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 146 - "stories/inputs/text_input.py"
Cohesion: 0.39
Nodes (6): _disabled(), _error(), _filled(), _focus_editor(), _input(), _mono_number()

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "buttons/base.py"
Cohesion: 0.09
Nodes (7): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon

### Community 153 - "DSIconLabel"
Cohesion: 0.25
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "ds_scrollbar_setup"
Cohesion: 0.09
Nodes (7): _DSAreaEdit, ds_scrollbar_setup(), DSScrollBar, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 156 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 159 - "components/charts/bar_chart.py"
Cohesion: 0.15
Nodes (3): _DSBarChartGeometry, DSBarChartStyle, DSLabelStyle

### Community 163 - "conftest.py"
Cohesion: 0.12
Nodes (10): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), repo(), report() (+2 more)

### Community 166 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 168 - ".from_icon"
Cohesion: 0.09
Nodes (9): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, _notice() (+1 more)

### Community 169 - "stories/tables/table.py"
Cohesion: 0.31
Nodes (7): _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table(), _widget_cells()

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 175 - "qss_color"
Cohesion: 0.10
Nodes (8): _calendar_qss(), _orientation_style(), _DSHeader, _view_qss(), qss_color(), TestScrollAreaPalette, TestColorSources, TestQssColor

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 191 - "_DSBand"
Cohesion: 0.11
Nodes (3): _DSBand, _DSSlot, _pad_left()

### Community 211 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 218 - "_build"
Cohesion: 0.50
Nodes (5): _accent_palette(), _build(), build(), _build_constrained(), build()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1405 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **111 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `pyqt6_qtwidgets`, `.dark_brand`, `component_pages.py`, `helpers/__init__.py`, `DSButtonBase`, `DSDialog`, `test_progress_bar.py`, `DSSizeMode`, `ds_scrollbar_style`, `Components available`, `TestButtonPainting`, `TestPaletteable`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `DSOption`, `buttons/base.py`, `dialogs/types.py`, `make`, `TestCheckbox`, `components/charts/bar_chart.py`, `make_notice`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSInputType`, `TestDSProgressBarShimmer`, `DSDialogAction`, `.from_accent`, `make`, `.palette`, `DSSectionHeader`, `DSStatCard`, `qss_color`, `_DSTableModel`, `make`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `.__init__`, `DSNotice`, `_search.py`, `Hashable`, `.__init__`, `DSLabel`, `DSStatusBar`, `DSDetailList`, `DSEmptyState`, `components/cards/stat_card.py`, `buttons/__init__.py`, `_DSInputFrame`, `DSContainer`, `DSDateInput`, `DSSidebar`, `frames`, `DSScrollArea`, `_DSSegmentButton`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `DSBadge`, `TestStatusType`, `.__init__`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 65 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 65 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `pyqt6_qtwidgets` be split into smaller, more focused modules?**
  _Cohesion score 0.05141242937853107 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSButtonBase`, `helpers/__init__.py`, `DSDialog`, `Components available`, `story_code.py`, `buttons/base.py`, `_DSNavItemButton`, `.from_icon`, `DSAvatarProfile`, `components/__init__.py`, `DSNotice`, `.blank`, `DSImageLabel`, `DSEmptyState`, `buttons/__init__.py`, `ButtonBaseHostMock`, `DSDateInput`, `.from_pixmap`, `DSButton`, `DSAvatar`, `DSNavItem`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._