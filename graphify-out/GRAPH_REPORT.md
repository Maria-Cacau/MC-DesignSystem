# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 306 files · ~110,064 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 5005 nodes · 11093 edges · 237 communities (130 shown, 107 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 923 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ba1c73be`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- component_pages.py
- release-type
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- DSAvatar
- make
- DSDialog
- policies
- pipeline
- Como contribuir
- DSTextInput
- DSIconLabel
- test_fonts.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- DSScrollBar
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSOption
- DSSelectInput
- _DSTableSizing
- ComponentPages
- test_area_input.py
- TestSelectInputSearch
- DSScrollArea
- TestCheckbox
- DSTableColumn
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- test_select_input.py
- TestDSProgressBar
- make_dialog
- .from_icon
- TestMaskHandler
- DSSelectable
- bump
- _DSTableCells
- mocks/__init__.py
- with_alpha
- DSStatCard
- DSAreaInput
- make
- make_profile
- wiki.py
- TestInputBase
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- render
- test_input_group.py
- DSLabel
- charts/types.py
- test_story_code.py
- SignalRecorderMock
- TestInputMask
- SnapshotReport
- code-standardize.yml
- pyqt6_qtcore
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- tokens/__init__.py
- DSDialogModel
- DSButtonType
- DSStatusType
- DSContainer
- TestIdentifiable
- DSCellOption
- test_bar_chart.py
- DSDateInput
- frames
- test_selectable.py
- api.py
- DSAvatarProfile
- TestContainer
- _DSSegmentButton
- DSTextCell
- TestHoverable
- make
- make_empty
- .from_pixmap
- test_table.py
- shared/__init__.py
- _DSBarChartCanvas
- _DSSegmentLayout
- DSBadge
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- make_rows
- test_progress_bar.py
- make
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- _build
- masks/types.py
- TestIcon
- components/tables/table.py
- test_segmented.py
- TestTabsNative
- make
- test_tabs.py
- DSMaskable
- TestInputValidator
- LoadingHandlerSpy
- make_avatar
- DSSidebar
- TestInputGroupSubmit
- make
- _DSCombo
- DSInputMask
- stories/tables/table.py
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_package.py
- TestSidebarSelection
- recheck
- on_modal
- CallbackRecorderMock
- DSButtonBase
- buttons/base.py
- DSTable
- text_color
- DSDigitSpec
- make_notice
- TestTableWidgetFactory
- ds_paint_card
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- DSImage
- .__init__
- _DSCheckboxItem
- ds_paint_box
- TestPaletteable
- TestSlideAnimation
- scrolling.py
- steps
- ds_scrollbar_setup
- _DSWidgetSlot
- DSSectionHeader
- _DSSlot
- DSRoundable
- TestSegmentedIndicator
- TestPaletteDefaults
- DSShadowConfig
- TestBlinkAnimation
- conftest.py
- DSDetailRow
- test_build.py
- .dark_brand
- DSBarChart
- test_painted_cells.py
- MC Design System
- _DSSearchDelegate
- test_input_mask.py
- _DSRowDelegate
- TestShimmerAnimation
- _DSTableModel
- DSBlinkAnimation
- components/containers/container.py
- test_status_bar.py
- TestSelectableOnWidgets
- TestCorner
- test_sidebar.py
- .from_accent
- HoverableHostSpy
- HeaderSpy
- test_icon_size.py
- DSPalette
- _DSPalette
- component_slug
- Components available
- .blank
- TestDSDetailListIdentifier
- parse
- release.yml
- site
- ds_paint_bar
- DSBarChartStyle
- _DSLazyCells
- TestSidebarItems
- _DSTableView
- test_text_color.py
- _Clock
- TestDSProgressBarIdentifier
- TestCellKind
- TestTableLiveCell
- publish
- test_size_mode.py
- DSInputType
- _DSShadowBackdrop
- TestPaletteRole
- permissions
- DSBadgeSize
- inspect
- test_image.py
- DSBarChartItem
- environment
- dialogs/__init__.py
- test_badge.py
- dialogs/test_types.py
- env
- test_maskable.py
- TestTextStyle
- TestDSBarChartIdentifier
- .test_typing_past_maximum_is_locked

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 195 edges
2. `DSTableColumn` - 88 edges
3. `DSTable` - 78 edges
4. `DSButton` - 74 edges
5. `DSImage` - 70 edges
6. `DSSelectInput` - 64 edges
7. `DSPaletteable` - 54 edges
8. `DSIdentifiable` - 54 edges
9. `DSContainer` - 52 edges
10. `DSDialog` - 52 edges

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

## Communities (237 total, 107 thin omitted)

### Community 1 - "component_pages.py"
Cohesion: 0.05
Nodes (19): slug(), without_images(), write_components(), write_foundations(), _check_fonts(), _config(), _home(), main() (+11 more)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.05
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.10
Nodes (11): click(), form(), build(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog() (+3 more)

### Community 6 - "DSAvatar"
Cohesion: 0.09
Nodes (4): DSAvatar, initials_from_name(), TestAvatarIdentifier, TestInitialsFromName

### Community 7 - "make"
Cohesion: 0.14
Nodes (7): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (8): DSDialog, DSDialogAction, build(), TestDialogIdentifier, _form(), _form_error(), _submit(), identified_dialog()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "pipeline"
Cohesion: 0.08
Nodes (24): jobs, pipeline, name, on, pull_request, permissions, actions, contents (+16 more)

### Community 11 - "Como contribuir"
Cohesion: 0.11
Nodes (17): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Site de documentação, Snapshots no PR, Testes locais (+9 more)

### Community 12 - "DSTextInput"
Cohesion: 0.09
Nodes (8): DSTextInput, build(), TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "DSIconLabel"
Cohesion: 0.16
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 14 - "test_fonts.py"
Cohesion: 0.10
Nodes (8): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, _rewarm_icon_font(), TestFontFamily, TestLoadFonts

### Community 18 - "DSScrollBar"
Cohesion: 0.07
Nodes (8): DSScrollBar, TestScrollAreaBuild, big_table(), send_enter(), send_leave(), TestScrollBarHover, TestScrollBarStyle, show()

### Community 19 - "story_code.py"
Cohesion: 0.06
Nodes (21): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+13 more)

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

### Community 27 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSScrollArea"
Cohesion: 0.22
Nodes (3): DSScrollArea, _pixels(), TestScrollAreaPalette

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSTableColumn"
Cohesion: 0.08
Nodes (12): DSTableColumn, CellSpy, columns(), make(), rows(), table(), TestTableColumnStyle, TestTableContent (+4 more)

### Community 33 - "make"
Cohesion: 0.07
Nodes (7): _is_light(), make(), render(), TestButton, TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 35 - "DSSegmented"
Cohesion: 0.09
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.09
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.09
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.17
Nodes (3): make_dialog(), TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 40 - ".from_icon"
Cohesion: 0.14
Nodes (5): DSImageLabel, TestImageLabel, TestImageResolved, _button_row(), _warning()

### Community 41 - "TestMaskHandler"
Cohesion: 0.15
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 46 - "with_alpha"
Cohesion: 0.12
Nodes (4): with_alpha(), _token(), TestWithAlpha, TestPaletteDerived

### Community 47 - "DSStatCard"
Cohesion: 0.10
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.09
Nodes (8): _check_mode(), DSAreaInput, DSSizeMode, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 51 - "wiki.py"
Cohesion: 0.10
Nodes (12): call(), clone(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki() (+4 more)

### Community 52 - "TestInputBase"
Cohesion: 0.17
Nodes (3): make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.08
Nodes (4): DSInputGroup, build(), TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.06
Nodes (15): _story(), _stories_of(), _freeze(), _freeze_shimmer(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row() (+7 more)

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.12
Nodes (9): field_box_top(), group(), make_group(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth, TestInputGroupLayout (+1 more)

### Community 61 - "DSLabel"
Cohesion: 0.11
Nodes (3): DSLabel, TestLabelIdentifier, _scroll_area()

### Community 63 - "test_story_code.py"
Cohesion: 0.21
Nodes (6): story_code(), _run(), _story(), TestStoryCode, _with_code(), build()

### Community 64 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (4): make(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.12
Nodes (6): pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 68 - "pyqt6_qtcore"
Cohesion: 0.04
Nodes (4): DSImageable, _DSLoopAnimation, DSShimmerAnimation, DSSlideAnimation

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (11): _DSCompleter, DSColorTokens, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSShadows, DSTypographyToken (+3 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (5): DSDialogModel, labels(), TestDSDialogHeader, _confirm(), _notice()

### Community 76 - "DSStatusType"
Cohesion: 0.17
Nodes (3): _palette(), _status_icon(), DSStatusType

### Community 77 - "DSContainer"
Cohesion: 0.09
Nodes (4): DSContainer, TestContainerIdentifier, TestContainerShadow, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 80 - "test_bar_chart.py"
Cohesion: 0.22
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.06
Nodes (10): _DSDateEdit, DSDateInput, _to_qdate(), make(), build(), TestDateInput, TestDateInputIdentifier, _date_input() (+2 more)

### Community 83 - "frames"
Cohesion: 0.09
Nodes (8): frames(), record(), _changed(), _story(), TestMotion, _draw(), TestSnapshotHover, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.08
Nodes (23): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+15 more)

### Community 86 - "DSAvatarProfile"
Cohesion: 0.09
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.18
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 95 - "test_table.py"
Cohesion: 0.06
Nodes (8): TestTableColumns, TestTableHeight, TestTableHover, TestTableIdentifier, TestTablePalette, _TextMarginStyle, identified_table(), table_rows()

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "test_progress_bar.py"
Cohesion: 0.10
Nodes (7): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarShimmer, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 105 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "_build"
Cohesion: 0.50
Nodes (5): _accent_palette(), _build(), build(), _build_constrained(), build()

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "components/tables/table.py"
Cohesion: 0.04
Nodes (27): _DSBand, column_cell(), band_style(), cell_content_rect(), cell_text(), column_key(), column_style(), header_font() (+19 more)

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
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 118 - "LoadingHandlerSpy"
Cohesion: 0.12
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 119 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 120 - "DSSidebar"
Cohesion: 0.21
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "make"
Cohesion: 0.05
Nodes (9): DSTableRow, make(), build(), table(), TestTableSectionCards, TestTableSectionLimits, TestTableSectionLiveCell, TestTableSections (+1 more)

### Community 125 - "stories/tables/table.py"
Cohesion: 0.31
Nodes (7): _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table(), _widget_cells()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.16
Nodes (7): CallbackRecorderMock, alphas(), blink(), target(), positions(), slide(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "buttons/base.py"
Cohesion: 0.10
Nodes (8): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon, DSIconSize

### Community 137 - "text_color"
Cohesion: 0.21
Nodes (4): make(), build(), TestLabel, text_color()

### Community 139 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 144 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 148 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 151 - "scrolling.py"
Cohesion: 0.28
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 152 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 153 - "ds_scrollbar_setup"
Cohesion: 0.15
Nodes (4): _DSAreaEdit, ds_scrollbar_setup(), TestScrollBarSetup, _list()

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "DSSectionHeader"
Cohesion: 0.12
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 157 - "DSRoundable"
Cohesion: 0.11
Nodes (4): DSRoundable, DSCorner, Spy, TestRoundable

### Community 163 - "conftest.py"
Cohesion: 0.09
Nodes (12): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), TestSelectStoryIds (+4 more)

### Community 165 - "test_build.py"
Cohesion: 0.12
Nodes (10): _build(), unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts (+2 more)

### Community 169 - "test_painted_cells.py"
Cohesion: 0.18
Nodes (4): option(), painted(), TestBadgeCell, TestCellOption

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 176 - "_DSTableModel"
Cohesion: 0.05
Nodes (6): _DSTableModel, DSSectionCell, _DSSectionLines, DSTableBand, DSTableSection, sections()

### Community 179 - "components/containers/container.py"
Cohesion: 0.15
Nodes (4): ds_card_mask(), _mask(), DSContainerStyle, _style_for()

### Community 185 - "test_sidebar.py"
Cohesion: 0.13
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarHeader, TestSidebarPalette

### Community 190 - "DSPalette"
Cohesion: 0.04
Nodes (19): _calendar_qss(), _view_style(), _make_divider(), _style_divider(), DSPaletteable, _bar_style(), _orientation_style(), ds_apply_part_name() (+11 more)

### Community 193 - "component_slug"
Cohesion: 0.13
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 194 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 195 - ".blank"
Cohesion: 0.13
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 197 - "parse"
Cohesion: 0.12
Nodes (5): ComponentDoc, parse(), with_imports(), TestParse, TestWithImports

### Community 198 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 199 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 200 - "ds_paint_bar"
Cohesion: 0.16
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 207 - "_DSTableView"
Cohesion: 0.07
Nodes (3): _DSLiveCell, _DSHeader, _DSTableView

### Community 208 - "test_text_color.py"
Cohesion: 0.23
Nodes (3): _center(), ColorLabel, TestTextColor

### Community 212 - "TestTableLiveCell"
Cohesion: 0.10
Nodes (3): _SpyView, TestTableDecoration, TestTableLiveCell

### Community 213 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 219 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 220 - "DSBadgeSize"
Cohesion: 0.13
Nodes (5): ds_badge_palette(), ds_badge_size(), ds_paint_badge(), _ds_text_size(), DSBadgeSize

### Community 222 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 225 - "DSBarChartItem"
Cohesion: 0.15
Nodes (4): _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 229 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 232 - "test_badge.py"
Cohesion: 0.10
Nodes (6): background(), border_color(), dot_color(), rendered(), TestBadgeBorder, TestBadgeIdentifier

### Community 233 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 234 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1648 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **107 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSProgressBar`, `test_dialog.py`, `DSAvatar`, `buttons/base.py`, `DSDialog`, `text_color`, `make_notice`, `.__init__`, `_DSCheckboxItem`, `DSScrollBar`, `TestPaletteable`, `DSOption`, `DSSelectInput`, `ds_scrollbar_setup`, `DSSectionHeader`, `_DSSlot`, `DSScrollArea`, `TestCheckbox`, `TestPaletteDefaults`, `.__init__`, `_DSNavItemButton`, `DSSegmented`, `make`, `.__init__`, `.dark_brand`, `DSBarChart`, `make_dialog`, `test_painted_cells.py`, `_DSSearchDelegate`, `with_alpha`, `DSStatCard`, `DSAreaInput`, `make`, `components/containers/container.py`, `TestInputBase`, `DSCircle`, `DSInputGroup`, `DSNotice`, `Hashable`, `.from_accent`, `HeaderSpy`, `DSLabel`, `Components available`, `pyqt6_qtcore`, `DSDetailList`, `DSEmptyState`, `tokens/__init__.py`, `DSButtonType`, `DSStatusType`, `_DSTableView`, `DSDateInput`, `frames`, `api.py`, `DSInputType`, `_DSSegmentButton`, `TestContainer`, `TestPaletteRole`, `DSBadgeSize`, `make`, `test_table.py`, `DSBadge`, `test_progress_bar.py`, `test_badge.py`, `TestStatusType`, `components/tables/table.py`, `test_tabs.py`, `make_avatar`, `make`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 75 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 75 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.0907258064516129 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSAvatar`, `buttons/base.py`, `DSButtonBase`, `DSDialog`, `story_code.py`, `_DSNavItemButton`, `.from_icon`, `mocks/__init__.py`, `components/__init__.py`, `DSNotice`, `DSLabel`, `DSPalette`, `Components available`, `.blank`, `pyqt6_qtcore`, `DSEmptyState`, `tokens/__init__.py`, `DSButtonType`, `DSDateInput`, `DSAvatarProfile`, `.from_pixmap`, `test_image.py`, `DSButton`, `DSSidebar`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `DSTableColumn` (e.g. with `_DSBand` and `_DSTableCells`) actually correct?**
  _`DSTableColumn` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Should `component_pages.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05456095481670929 - nodes in this community are weakly interconnected._