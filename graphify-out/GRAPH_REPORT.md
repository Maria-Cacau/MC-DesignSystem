# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 302 files · ~109,020 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4952 nodes · 11002 edges · 247 communities (129 shown, 118 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 926 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c19eb022`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- release-type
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
- _DSTableView
- ink_bounds
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- DSScrollBar
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- _DSTableSizing
- ComponentPages
- test_build.py
- TestSelectInputSearch
- DSScrollArea
- TestCheckbox
- DSTableColumn
- TestSelectable
- make
- with_alpha
- DSSegmented
- DSTabs
- TestSelectInputOptions
- TestDSProgressBarShimmer
- DSDialogAction
- qss_color
- TestMaskHandler
- DSSelectable
- bump
- _DSTableCells
- ButtonBaseHostMock
- DSPalette
- DSStatCard
- DSAreaInput
- make
- DSAvatarProfile
- wiki.py
- TestInputBase
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- test_detail_list.py
- test_input_group.py
- DSLabel
- ds_apply_part_name
- test_story_code.py
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- _DSLoopAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- _fonts.py
- DSDialogModel
- buttons/__init__.py
- DSStatusType
- DSContainer
- TestIdentifiable
- test_select_input.py
- test_bar_chart.py
- DSDateInput
- DSSidebar
- frames
- test_selectable.py
- api.py
- make
- DSTable
- _DSSegmentButton
- DSTextCell
- TestHoverable
- make
- make_empty
- .from_pixmap
- TestTableIdentifier
- parse
- DSBarChartItem
- _DSSegmentLayout
- DSBadge
- .from_icon
- make_rows
- test_progress_bar.py
- inspect
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- _DSLazyCells
- DSCurrencySpec
- TestIcon
- components/tables/table.py
- test_segmented.py
- TestTabsNative
- make
- test_tabs.py
- DSMaskable
- TestInputValidator
- DSOption
- make_avatar
- DSNavItem
- TestInputGroupSubmit
- make
- _DSCombo
- DSInputMask
- stories/buttons/button.py
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_table.py
- TestSidebarSelection
- recheck
- on_modal
- mocks/__init__.py
- DSButtonBase
- tokens/__init__.py
- with_imports
- DSDigitSpec
- make_notice
- TestTableWidgetFactory
- TestContainer
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- DSImage
- .__init__
- _DSCheckboxItem
- TestDSBarChartIdentifier
- TestSlideAnimation
- TestDSProgressBarIdentifier
- steps
- test_area_input.py
- test_widget_slot.py
- DSSectionHeader
- DSRoundable
- TestSegmentedIndicator
- SignalRecorderMock
- DSShadowConfig
- conftest.py
- TestBlinkAnimation
- TestSnapshotCoverage
- DSDetailRow
- DSInputType
- ds_paint_bar
- foundation_pages.py
- DSBarChart
- MC Design System
- .__init__
- masks/types.py
- select_story_ids
- TestShimmerAnimation
- .test_qss_color
- _DSTableModel
- ._is_sectioned
- make
- dialogs/types.py
- card_paint.py
- TestContainerShadow
- items
- .from_accent
- HoverableHostSpy
- test_icon_size.py
- pyqt6_qtwidgets
- test_sidebar.py
- _DSAreaEdit
- Components available
- TestTableColumns
- TestDSDetailListIdentifier
- test_palette_role.py
- release.yml
- site
- _paint
- charts/types.py
- test_imageable.py
- TestTableHover
- TestSidebarItems
- _DSRowDelegate
- TestPaletteable
- _Clock
- is_running
- TestTableLiveCell
- publish
- test_size_mode.py
- _DSShadowBackdrop
- _DSSlot
- _actions_cell
- permissions
- DSBadgeSize
- TestTextStyle
- test_image.py
- buttons/base.py
- TestDSBarChartItem
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- TestCorner
- environment
- test_badge.py
- dialogs/test_types.py
- env
- TestCellKind
- test_maskable.py
- TestSegmentedRequiredSelection

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 192 edges
2. `DSTableColumn` - 88 edges
3. `DSTable` - 78 edges
4. `DSButton` - 74 edges
5. `DSImage` - 70 edges
6. `DSSelectInput` - 62 edges
7. `DSIdentifiable` - 54 edges
8. `DSContainer` - 52 edges
9. `DSDialog` - 52 edges
10. `DSPaletteable` - 52 edges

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

## Communities (247 total, 118 thin omitted)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.14
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.13
Nodes (9): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+1 more)

### Community 6 - "component_pages.py"
Cohesion: 0.07
Nodes (17): without_images(), write_components(), ComponentDoc, write_foundations(), _check_fonts(), _config(), _home(), main() (+9 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.10
Nodes (4): DSDialog, _form(), _form_error(), _submit()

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
Cohesion: 0.07
Nodes (9): DSTextInput, build(), TestTextInputIdentifier, build(), _disabled(), _error(), _filled(), _input() (+1 more)

### Community 14 - "ink_bounds"
Cohesion: 0.13
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "DSScrollBar"
Cohesion: 0.20
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 19 - "story_code.py"
Cohesion: 0.06
Nodes (21): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+13 more)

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
Cohesion: 0.14
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 27 - "test_build.py"
Cohesion: 0.11
Nodes (11): _build(), unfinished(), _wiki(), builds(), use(), folders(), TestBuild, empty_page() (+3 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSScrollArea"
Cohesion: 0.11
Nodes (6): DSScrollArea, ds_scrollbar_setup(), TestScrollAreaBuild, TestScrollAreaPalette, TestScrollBarSetup, _scroll_area()

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "DSTableColumn"
Cohesion: 0.05
Nodes (15): DSTableColumn, CellSpy, columns(), make(), build(), rows(), _SpyView, table() (+7 more)

### Community 34 - "with_alpha"
Cohesion: 0.06
Nodes (4): _DSNavItemButton, _DSPalette, with_alpha(), _token()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "TestSelectInputOptions"
Cohesion: 0.11
Nodes (3): make(), build(), TestSelectInputOptions

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 39 - "DSDialogAction"
Cohesion: 0.10
Nodes (9): DSDialogAction, make_dialog(), build(), TestDialogIdentifier, TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogWidth (+1 more)

### Community 40 - "qss_color"
Cohesion: 0.11
Nodes (6): DSImageLabel, _calendar_qss(), _make_divider(), _style_divider(), qss_color(), TestImageLabel

### Community 41 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "ButtonBaseHostMock"
Cohesion: 0.17
Nodes (3): ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 46 - "DSPalette"
Cohesion: 0.05
Nodes (10): _DSCompleter, _DSSearchDelegate, ds_scrollbar_style(), _orientation_style(), DSPalette, TestScrollBarInComponents, TestScrollBarStyle, _list() (+2 more)

### Community 47 - "DSStatCard"
Cohesion: 0.10
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.09
Nodes (8): _check_mode(), DSAreaInput, DSSizeMode, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 50 - "DSAvatarProfile"
Cohesion: 0.05
Nodes (6): DSAvatarProfile, make_profile(), build(), TestAvatarProfile, TestAvatarProfileIdentifier, TestSidebarHeader

### Community 51 - "wiki.py"
Cohesion: 0.10
Nodes (12): call(), clone(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki() (+4 more)

### Community 52 - "TestInputBase"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.07
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.07
Nodes (10): _story(), _freeze(), _freeze_shimmer(), _focus_editor(), logo_image(), focus(), DSMotionStory, DSPendingStory (+2 more)

### Community 57 - "DSNotice"
Cohesion: 0.08
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.12
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.07
Nodes (5): DSContainerStyle, DSLabel, DSLabelStyle, TestLabelIdentifier, _container()

### Community 62 - "ds_apply_part_name"
Cohesion: 0.08
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), build(), IdentifiableHostMock

### Community 63 - "test_story_code.py"
Cohesion: 0.16
Nodes (8): story_code(), _draw(), _run(), _story(), TestStoryCode, _with_code(), build(), component_slug()

### Community 64 - "make"
Cohesion: 0.20
Nodes (3): make(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.08
Nodes (10): pytest_collection_modifyitems(), pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff() (+2 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 68 - "_DSLoopAnimation"
Cohesion: 0.06
Nodes (4): DSBlinkAnimation, _DSLoopAnimation, DSShimmerAnimation, DSSlideAnimation

### Community 69 - "DSStatusBar"
Cohesion: 0.09
Nodes (3): DSStatusBar, build(), TestStatusBarIdentifier

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "_fonts.py"
Cohesion: 0.07
Nodes (7): read_asset(), DSFontFamily, DSFontFamilyToken, DSTypographyToken, DSTypographyTokens, TestReadAsset, TestFontFamily

### Community 74 - "DSDialogModel"
Cohesion: 0.12
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 76 - "DSStatusType"
Cohesion: 0.11
Nodes (3): _status_icon(), DSStatusType, _bar()

### Community 78 - "TestIdentifiable"
Cohesion: 0.10
Nodes (6): build(), make(), named(), Page, TestIdentifiable, TestIdentifierKeySegment

### Community 79 - "test_select_input.py"
Cohesion: 0.24
Nodes (8): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_()

### Community 80 - "test_bar_chart.py"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.06
Nodes (10): _DSDateEdit, DSDateInput, _to_qdate(), make(), build(), TestDateInput, TestDateInputIdentifier, _date_input() (+2 more)

### Community 82 - "DSSidebar"
Cohesion: 0.17
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "frames"
Cohesion: 0.10
Nodes (6): frames(), record(), _changed(), _story(), TestMotion, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "make"
Cohesion: 0.13
Nodes (5): make(), build(), TestLabel, _label(), TestPaletteDarkBrand

### Community 87 - "DSTable"
Cohesion: 0.11
Nodes (7): DSTable, big_table(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 89 - "DSTextCell"
Cohesion: 0.06
Nodes (9): DSBadgeCell, DSTextCell, DSTableBadge, option(), painted(), TestBadgeCell, TestCellOption, TestTextCell (+1 more)

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_pixmap"
Cohesion: 0.09
Nodes (5): load(), TestImageBlank, TestImagePadded, TestImageSized, TestImageSources

### Community 95 - "TestTableIdentifier"
Cohesion: 0.16
Nodes (3): TestTableIdentifier, identified_table(), table_rows()

### Community 96 - "parse"
Cohesion: 0.15
Nodes (4): slug(), parse(), TestParse, TestComponentPages

### Community 97 - "DSBarChartItem"
Cohesion: 0.28
Nodes (3): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (6): DSButton, build(), TestButtonIdentifier, _button(), _button_row(), _warning()

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "components/tables/table.py"
Cohesion: 0.05
Nodes (24): _DSBand, column_cell(), band_style(), cell_content_rect(), cell_text(), column_key(), column_style(), header_font() (+16 more)

### Community 112 - "test_segmented.py"
Cohesion: 0.23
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

### Community 118 - "DSOption"
Cohesion: 0.15
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 119 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "make"
Cohesion: 0.04
Nodes (12): DSTableRow, HeaderSpy, make(), build(), sections(), table(), TestTableSectionCards, TestTableSectionHeader (+4 more)

### Community 125 - "stories/buttons/button.py"
Cohesion: 0.11
Nodes (14): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of(), _hover_month(), _hover_last() (+6 more)

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_table.py"
Cohesion: 0.08
Nodes (4): TestTablePalette, TestComponentsRender, TestPackageImports, TestPublicApi

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (6): ReadAssetSpy, CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.12
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (5): DSColorTokens, DSIconStyle, DSShadows, ButtonBaseAbstractHost, TestWithAlpha

### Community 139 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 144 - "DSImage"
Cohesion: 0.04
Nodes (6): DSAvatar, _DSIconSpec, DSImage, _DSImageConfig, DSImageable, TestAvatarIdentifier

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

### Community 152 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 153 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "DSSectionHeader"
Cohesion: 0.15
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 157 - "DSRoundable"
Cohesion: 0.09
Nodes (5): DSRoundable, DSCorner, DSLayoutTokens, Spy, TestRoundable

### Community 159 - "SignalRecorderMock"
Cohesion: 0.23
Nodes (6): boxes(), emitted(), Flag, group(), selected(), SignalRecorderMock

### Community 161 - "conftest.py"
Cohesion: 0.12
Nodes (10): load_fonts(), add(), _fonts(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font() (+2 more)

### Community 167 - "foundation_pages.py"
Cohesion: 0.24
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 176 - "_DSTableModel"
Cohesion: 0.05
Nodes (5): _DSTableModel, DSSectionCell, _DSSectionLines, DSTableBand, DSTableSection

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 182 - "card_paint.py"
Cohesion: 0.13
Nodes (5): ds_card_mask(), ds_paint_card(), _mask(), ds_paint_box(), _paint_border()

### Community 185 - "items"
Cohesion: 0.33
Nodes (4): items(), sidebar(), TestSidebarGroups, with_header()

### Community 190 - "pyqt6_qtwidgets"
Cohesion: 0.06
Nodes (6): DSPaletteable, DSIdentifiable, DSIdentifierPart, ds_set_style_role(), ds_style_selector(), DSStyleRole

### Community 194 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 198 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 199 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 207 - "_DSRowDelegate"
Cohesion: 0.09
Nodes (3): DSCellOption, _DSLiveCell, _DSRowDelegate

### Community 208 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 213 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 219 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 220 - "DSBadgeSize"
Cohesion: 0.14
Nodes (6): ds_badge_palette(), ds_badge_size(), ds_paint_badge(), _ds_text_size(), _palette(), DSBadgeSize

### Community 222 - "test_image.py"
Cohesion: 0.15
Nodes (6): png_path(), search(), source(), TestImageCache, TestImageTinted, ink()

### Community 224 - "buttons/base.py"
Cohesion: 0.07
Nodes (11): _ink_center(), _measure_ink_center(), DSIconLabel, glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon (+3 more)

### Community 229 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 232 - "test_badge.py"
Cohesion: 0.10
Nodes (6): background(), border_color(), dot_color(), rendered(), TestBadgeBorder, TestBadgeIdentifier

### Community 234 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1630 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **118 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `test_table.py`, `tokens/__init__.py`, `DSDialog`, `make_notice`, `_DSTableView`, `ink_bounds`, `TestContainer`, `DSImage`, `.__init__`, `_DSCheckboxItem`, `DSSectionHeader`, `DSScrollArea`, `TestCheckbox`, `make`, `with_alpha`, `DSSegmented`, `DSDetailRow`, `DSInputType`, `TestDSProgressBarShimmer`, `foundation_pages.py`, `DSBarChart`, `qss_color`, `DSDialogAction`, `.__init__`, `DSStatCard`, `DSAreaInput`, `make`, `TestInputBase`, `dialogs/types.py`, `DSCircle`, `DSInputGroup`, `.__init__`, `DSNotice`, `Hashable`, `.from_accent`, `DSLabel`, `pyqt6_qtwidgets`, `Components available`, `DSStatusBar`, `test_palette_role.py`, `DSEmptyState`, `_fonts.py`, `buttons/__init__.py`, `DSStatusType`, `DSContainer`, `_DSRowDelegate`, `TestPaletteable`, `DSDateInput`, `DSSidebar`, `frames`, `make`, `_DSSegmentButton`, `_DSSlot`, `DSTextCell`, `DSBadgeSize`, `make`, `buttons/base.py`, `test_progress_bar.py`, `test_badge.py`, `TestStatusType`, `components/tables/table.py`, `test_tabs.py`, `DSOption`, `make_avatar`, `make`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 75 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 75 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.0907258064516129 - nodes in this community are weakly interconnected._
- **Why does `DSTableColumn` connect `DSTableColumn` to `DSTextCell`, `_DSTableCells`, `_DSTableView`, `components/tables/table.py`, `_DSTableModel`, `_DSRowDelegate`, `DSTable`, `components/__init__.py`, `_DSTableSizing`, `make`, `TestTableIdentifier`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `DSTableColumn` (e.g. with `_DSBand` and `_DSTableCells`) actually correct?**
  _`DSTableColumn` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Should `.build` be split into smaller, more focused modules?**
  _Cohesion score 0.14035087719298245 - nodes in this community are weakly interconnected._