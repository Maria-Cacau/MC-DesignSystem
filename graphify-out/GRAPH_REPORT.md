# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 300 files · ~104,887 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4793 nodes · 10579 edges · 247 communities (128 shown, 119 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 868 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6cbb4ddb`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- release-type
- DSProgressBar
- pre-merge.yml
- on_modal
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
- ds_scrollbar_setup
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSOption
- DSSelectInput
- _DSTableSizing
- ComponentPages
- test_build.py
- TestSelectInputSearch
- QPixmap
- TestCheckbox
- DSTableColumn
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- TestSelectInputOptions
- TestDSProgressBar
- make_dialog
- DSImageLabel
- make
- DSSelectable
- bump
- _DSTableCells
- mocks/__init__.py
- DSPalette
- DSStatCard
- DSAreaInput
- make
- DSAvatarProfile
- wiki.py
- DSScrollArea
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- render
- test_input_group.py
- DSLabel
- DSIdentifiable
- _DSBand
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
- DSButtonType
- make_profile
- DSContainer
- TestIdentifiable
- SignalRecorderMock
- test_bar_chart.py
- DSDateInput
- test_story_code.py
- test_selectable.py
- api.py
- with_alpha
- DSTable
- _DSSegmentButton
- DSTextCell
- TestHoverable
- make
- make_empty
- .from_pixmap
- TestTableIdentifier
- _DSSearchDelegate
- DSBarChartItem
- _DSSegmentLayout
- DSBadge
- .from_icon
- make_rows
- test_progress_bar.py
- re
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- _DSLazyCells
- masks/types.py
- TestIcon
- components/tables/table.py
- test_segmented.py
- TestTabsNative
- make
- test_tabs.py
- DSMaskable
- TestInputValidator
- DSSlideAnimation
- make_avatar
- DSSidebar
- TestInputGroupSubmit
- test_table.py
- _DSCombo
- DSInputMask
- scrolling.py
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_package.py
- TestSidebarSelection
- recheck
- .message
- CallbackRecorderMock
- DSButtonBase
- tokens/__init__.py
- DSBadgeCell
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
- DSIconLabel
- _DSWidgetSlot
- ds_style_selector
- make
- DSRoundable
- TestSegmentedIndicator
- _DSViewPainter
- snapshot.py
- TestBlinkAnimation
- TestSnapshotCoverage
- DSDetailRow
- DSInputType
- test_dialog.py
- TestSidebarHeader
- DSBarChart
- MC Design System
- TestMaskHandler
- test_input_mask.py
- DSTypographyToken
- TestShimmerAnimation
- test_colors.py
- _DSTableModel
- content_bounds
- DSSizeMode
- test_status_bar.py
- DSBlinkAnimation
- ds_paint_box
- TestContainerShadow
- .blank
- test_sidebar.py
- .from_accent
- HoverableHostSpy
- .__init__
- test_icon_size.py
- pyqt6_qtcore
- .from_file
- make
- Components available
- _DSDateEdit
- TestDSDetailListIdentifier
- release.yml
- site
- ds_paint_bar
- DSBarChartStyle
- _DSInputFrame
- ds_card_mask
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
- _SpyView
- permissions
- DSStatusType
- TestSelectableOnWidgets
- test_image.py
- pyqt6_qtgui
- charts/test_types.py
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- TestCorner
- environment
- _DSPalette
- test_badge.py
- dialogs/test_types.py
- env
- TestCellKind
- test_maskable.py
- test_slide_animation.py
- TestSegmentedRequiredSelection

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 186 edges
2. `DSButton` - 74 edges
3. `DSTableColumn` - 74 edges
4. `DSImage` - 70 edges
5. `DSSelectInput` - 62 edges
6. `DSTable` - 55 edges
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

## Communities (247 total, 119 thin omitted)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.05
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "on_modal"
Cohesion: 0.12
Nodes (7): click(), form(), TestDSDialogGrowingContent, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock, on_modal()

### Community 6 - "component_pages.py"
Cohesion: 0.05
Nodes (21): slug(), without_images(), write_components(), ComponentDoc, parse(), _colors(), _swatches(), _type_sample() (+13 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (7): DSDialog, DSDialogAction, TestDialogIdentifier, _form(), _form_error(), _submit(), identified_dialog()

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
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 14 - "ink_bounds"
Cohesion: 0.15
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "ds_scrollbar_setup"
Cohesion: 0.11
Nodes (7): ds_scrollbar_setup(), DSScrollBar, big_table(), send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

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

### Community 23 - "DSOption"
Cohesion: 0.09
Nodes (7): DSCheckbox, DSOption, TestCheckboxIdentifier, TestOption, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 27 - "test_build.py"
Cohesion: 0.10
Nodes (11): _build(), unfinished(), _wiki(), builds(), use(), folders(), TestBuild, empty_page() (+3 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSTableColumn"
Cohesion: 0.09
Nodes (8): DSTableColumn, CellSpy, make(), TestTableColumnStyle, TestTableCustomCell, TestTableUpdateRow, TestTableWidgetCells, SizedWidgetStub

### Community 34 - "_DSNavItemButton"
Cohesion: 0.07
Nodes (5): _DSNavItemButton, make(), build(), TestLabel, TestPaletteDarkBrand

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "TestSelectInputOptions"
Cohesion: 0.09
Nodes (3): make(), build(), TestSelectInputOptions

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.17
Nodes (4): make_dialog(), build(), TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 41 - "make"
Cohesion: 0.18
Nodes (5): cursor(), key(), make(), build(), type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 46 - "DSPalette"
Cohesion: 0.07
Nodes (8): _calendar_qss(), DSPaletteable, DSPalette, TestScrollAreaPalette, TestScrollBarInComponents, _list(), TestPaletteDefaults, TestPaletteDerived

### Community 47 - "DSStatCard"
Cohesion: 0.11
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (11): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, TestAreaInputIdentifier (+3 more)

### Community 49 - "make"
Cohesion: 0.10
Nodes (3): make(), TestBadge, TestBadgeBorder

### Community 51 - "wiki.py"
Cohesion: 0.10
Nodes (12): call(), clone(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki() (+4 more)

### Community 52 - "DSScrollArea"
Cohesion: 0.10
Nodes (7): DSScrollArea, foreground(), make(), build(), TestInputBase, TestScrollAreaBuild, _scroll_area()

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.14
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.05
Nodes (22): _story(), _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of(), _freeze() (+14 more)

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (3): DSNotice, TestNoticeIdentifier, _notice()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.08
Nodes (5): DSContainerStyle, DSLabel, DSLabelStyle, TestLabelIdentifier, _label()

### Community 62 - "DSIdentifiable"
Cohesion: 0.09
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 63 - "_DSBand"
Cohesion: 0.14
Nodes (3): _DSBand, text_color(), DSTextStyle

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.11
Nodes (6): pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), DSFontFamilyToken, load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (5): DSDialogModel, labels(), TestDSDialogHeader, _confirm(), _notice()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (4): DSButtonType, DSButtonWidth, _button_row(), _warning()

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 77 - "DSContainer"
Cohesion: 0.12
Nodes (3): DSContainer, TestContainerIdentifier, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "SignalRecorderMock"
Cohesion: 0.20
Nodes (9): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_() (+1 more)

### Community 80 - "test_bar_chart.py"
Cohesion: 0.22
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "test_story_code.py"
Cohesion: 0.07
Nodes (13): frames(), record(), story_code(), _changed(), _story(), TestMotion, _draw(), _run() (+5 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "with_alpha"
Cohesion: 0.08
Nodes (6): _DSBarChartGeometry, DSColorTokens, with_alpha(), DSIconStyle, DSPaletteRole, _token()

### Community 87 - "DSTable"
Cohesion: 0.06
Nodes (6): DSTable, _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 89 - "DSTextCell"
Cohesion: 0.11
Nodes (3): DSCellOption, DSTextCell, TestTextCell

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.18
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 95 - "TestTableIdentifier"
Cohesion: 0.16
Nodes (3): TestTableIdentifier, identified_table(), table_rows()

### Community 97 - "DSBarChartItem"
Cohesion: 0.29
Nodes (3): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem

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

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "components/tables/table.py"
Cohesion: 0.08
Nodes (15): column_cell(), band_style(), cell_text(), column_key(), column_style(), header_font(), header_height(), line_height() (+7 more)

### Community 112 - "test_segmented.py"
Cohesion: 0.21
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "make"
Cohesion: 0.21
Nodes (3): enter(), make(), TestDSButtonBaseVisualState

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 119 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 120 - "DSSidebar"
Cohesion: 0.20
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "test_table.py"
Cohesion: 0.06
Nodes (10): columns(), rows(), table(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHighlight, TestTableHover (+2 more)

### Community 125 - "scrolling.py"
Cohesion: 0.28
Nodes (4): _drag(), _point_at(), _press(), _release()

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
Nodes (7): CallbackRecorderMock, alphas(), blink(), target(), positions(), shimmer(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.11
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (8): DSDialogActionRole, DSLayoutTokens, DSShadowConfig, DSShadows, option(), TestCellOption, TestPaletteRole, TestTextStyle

### Community 136 - "DSBadgeCell"
Cohesion: 0.25
Nodes (4): DSBadgeCell, DSTableBadge, painted(), TestBadgeCell

### Community 139 - "make_notice"
Cohesion: 0.15
Nodes (4): make_notice(), build(), TestNotice, TestNoticeTrailing

### Community 144 - "DSImage"
Cohesion: 0.06
Nodes (5): DSAvatar, DSImage, DSImageable, DSIconSize, TestAvatarIdentifier

### Community 152 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 153 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "ds_style_selector"
Cohesion: 0.08
Nodes (8): DSSectionHeader, _make_divider(), _style_divider(), ds_set_style_role(), ds_style_selector(), TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 156 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 157 - "DSRoundable"
Cohesion: 0.10
Nodes (4): DSRoundable, DSCorner, Spy, TestRoundable

### Community 161 - "snapshot.py"
Cohesion: 0.06
Nodes (18): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), TestSelectStoryIds (+10 more)

### Community 166 - "test_dialog.py"
Cohesion: 0.15
Nodes (5): build(), form_with(), TestDSDialogActionPalette, TestDSDialogTestSupport, TestDSDialogWidth

### Community 173 - "DSTypographyToken"
Cohesion: 0.21
Nodes (3): DSFontFamily, DSTypographyToken, DSTypographyTokens

### Community 175 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 178 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 179 - "DSSizeMode"
Cohesion: 0.24
Nodes (4): _check_mode(), _check_mode(), _check_mode(), DSSizeMode

### Community 185 - "test_sidebar.py"
Cohesion: 0.22
Nodes (6): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette

### Community 190 - "pyqt6_qtcore"
Cohesion: 0.04
Nodes (7): _DSCompleter, ds_scrollbar_style(), _orientation_style(), DSStyleRole, DSShimmerAnimation, qss_color(), TestScrollBarStyle

### Community 194 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 198 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 199 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 200 - "ds_paint_bar"
Cohesion: 0.16
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 207 - "_DSRowDelegate"
Cohesion: 0.11
Nodes (3): cell_content_rect(), _DSLiveCell, _DSRowDelegate

### Community 208 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 213 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 216 - "_DSShadowBackdrop"
Cohesion: 0.10
Nodes (3): _DSShadowBackdrop, _shadow_patch(), ds_paint_card()

### Community 219 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 220 - "DSStatusType"
Cohesion: 0.07
Nodes (8): ds_badge_palette(), ds_badge_size(), ds_paint_badge(), _ds_text_size(), _palette(), DSBadgeSize, _status_icon(), DSStatusType

### Community 222 - "test_image.py"
Cohesion: 0.15
Nodes (6): png_path(), search(), source(), TestImageCache, TestImageTinted, ink()

### Community 224 - "pyqt6_qtgui"
Cohesion: 0.07
Nodes (7): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon

### Community 229 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 232 - "test_badge.py"
Cohesion: 0.14
Nodes (5): background(), border_color(), dot_color(), rendered(), TestBadgeIdentifier

### Community 233 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 234 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 238 - "test_slide_animation.py"
Cohesion: 0.47
Nodes (3): positions(), slide(), target()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1582 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **119 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSProgressBar`, `component_pages.py`, `tokens/__init__.py`, `DSDialog`, `make_notice`, `_DSTableView`, `TestContainer`, `DSImage`, `.__init__`, `_DSCheckboxItem`, `DSOption`, `ds_style_selector`, `make`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSInputType`, `test_dialog.py`, `make_dialog`, `DSTypographyToken`, `DSStatCard`, `DSAreaInput`, `make`, `DSSizeMode`, `DSScrollArea`, `DSCircle`, `DSInputGroup`, `DSNotice`, `Hashable`, `.from_accent`, `.__init__`, `DSLabel`, `pyqt6_qtcore`, `_DSBand`, `Components available`, `DSDetailList`, `DSEmptyState`, `DSButtonType`, `_DSInputFrame`, `DSContainer`, `_DSRowDelegate`, `TestPaletteable`, `DSDateInput`, `.add_group`, `test_story_code.py`, `with_alpha`, `.__init__`, `_DSSegmentButton`, `_DSSlot`, `DSStatusType`, `make`, `pyqt6_qtgui`, `_DSSearchDelegate`, `test_progress_bar.py`, `test_badge.py`, `TestStatusType`, `components/tables/table.py`, `test_tabs.py`, `make_avatar`, `test_table.py`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSInputMask` connect `DSInputMask` to `masks/types.py`, `DSMaskHandler`, `.to_decimal`, `DSMaskable`, `pyqt6_qtcore`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSProgressBar` be split into smaller, more focused modules?**
  _Cohesion score 0.05272108843537415 - nodes in this community are weakly interconnected._