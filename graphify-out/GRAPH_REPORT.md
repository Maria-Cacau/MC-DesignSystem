# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 306 files · ~110,024 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 5008 nodes · 11077 edges · 245 communities (132 shown, 113 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 923 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `24e7c0f4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- snapshot.py
- release-type
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- DSImage
- make
- DSDialog
- policies
- pipeline
- Como contribuir
- DSTextInput
- registry.py
- _fonts.py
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
- ink_bounds
- TestCheckbox
- DSTableColumn
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- SignalRecorderMock
- TestDSProgressBarShimmer
- DSDialogAction
- DSViewCell
- TestMaskHandler
- DSSelectable
- bump
- _DSTableCells
- mocks/__init__.py
- components/charts/bar_chart.py
- DSStatCard
- DSAreaInput
- make
- make_profile
- __main__.py
- TestInputBase
- accept
- DSCircle
- DSInputGroup
- DSStory
- DSNotice
- render
- test_input_group.py
- DSLabel
- TestTableIdentifier
- test_story_code.py
- make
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
- _DSLoopAnimation
- DSContainer
- TestIdentifiable
- make
- test_bar_chart.py
- DSDateInput
- DSSidebar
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
- DSMotionStory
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
- ds_set_style_role
- stories/buttons/button.py
- DSCurrencySpec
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
- DSNavItem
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
- make
- DSDigitSpec
- make_notice
- TestTableWidgetFactory
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- QPixmap
- .__init__
- _DSCheckboxItem
- ds_paint_card
- TestPaletteable
- TestSlideAnimation
- stories/scroll/scroll_area.py
- steps
- ds_scrollbar_setup
- _DSWidgetSlot
- components/__init__.py
- _DSSlot
- DSRoundable
- TestSegmentedIndicator
- DSPalette
- select_story_ids
- TestBlinkAnimation
- conftest.py
- DSDetailRow
- test_build.py
- .set_header
- foundation_pages.py
- DSBarChart
- _DSHeader
- MC Design System
- _DSSearchDelegate
- masks/types.py
- _DSRowDelegate
- TestShimmerAnimation
- is_running
- _DSTableModel
- stories/avatars/avatar.py
- components/containers/container.py
- test_status_bar.py
- _DSDateEdit
- _DSInputFrame
- TestCorner
- test_sidebar.py
- .from_accent
- HoverableHostSpy
- HeaderSpy
- test_icon_size.py
- DSIdentifiable
- _SpyView
- SizedWidgetStub
- test_snapshot_coverage.py
- Components available
- .blank
- TestDSDetailListIdentifier
- component_pages.py
- release.yml
- site
- ds_paint_bar
- .__init__
- DSTypographyToken
- _DSLazyCells
- TestSidebarItems
- _DSTableView
- test_text_color.py
- _Clock
- TestDSProgressBarIdentifier
- TestTableLiveCell
- publish
- TestSidebarHeader
- DSInputType
- _DSShadowBackdrop
- TestTableHighlight
- permissions
- DSStatusType
- re
- .from_icon
- .test_qss_color
- DSBarChartItem
- environment
- dialogs/types.py
- test_imageable.py
- test_badge.py
- env
- test_maskable.py
- .height_mode
- TestSegmentedRequiredSelection
- TestDSBarChartIdentifier

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 194 edges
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

## Communities (245 total, 113 thin omitted)

### Community 1 - "snapshot.py"
Cohesion: 0.07
Nodes (10): slug(), TestBuild, TestCatalog, TestComponentPages, TestFoundationPages, TestSnapshots, baseline_path(), font_report() (+2 more)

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
Cohesion: 0.12
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "DSImage"
Cohesion: 0.05
Nodes (6): DSAvatar, DSImage, DSImageable, DSColoredLabel, DSIconSize, TestAvatarIdentifier

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (5): DSDialog, TestDialogIdentifier, _form(), _form_error(), _submit()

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
Nodes (8): DSTextInput, TestTextInputIdentifier, build(), _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "registry.py"
Cohesion: 0.13
Nodes (7): _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover(), DSPendingStory

### Community 14 - "_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), DSFontFamilyToken, load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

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
Cohesion: 0.05
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 27 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "ink_bounds"
Cohesion: 0.15
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSTableColumn"
Cohesion: 0.11
Nodes (7): DSTableColumn, CellSpy, make(), TestTableColumnStyle, TestTableCustomCell, TestTableUpdateRow, TestTableWidgetCells

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "SignalRecorderMock"
Cohesion: 0.08
Nodes (12): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+4 more)

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 39 - "DSDialogAction"
Cohesion: 0.15
Nodes (7): DSDialogAction, make_dialog(), build(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "DSViewCell"
Cohesion: 0.15
Nodes (3): _DSSectionViewPainter, _DSViewPainter, DSViewCell

### Community 41 - "TestMaskHandler"
Cohesion: 0.17
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "mocks/__init__.py"
Cohesion: 0.12
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 46 - "components/charts/bar_chart.py"
Cohesion: 0.07
Nodes (6): _DSBarChartGeometry, DSBarChartStyle, with_alpha(), DSPaletteRole, _token(), TestWithAlpha

### Community 47 - "DSStatCard"
Cohesion: 0.12
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.09
Nodes (8): _check_mode(), DSAreaInput, DSSizeMode, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 51 - "__main__.py"
Cohesion: 0.06
Nodes (20): without_images(), write_components(), write_foundations(), _check_fonts(), _config(), _home(), main(), _wiki() (+12 more)

### Community 52 - "TestInputBase"
Cohesion: 0.09
Nodes (7): DSScrollArea, make(), build(), TestInputBase, _pixels(), TestScrollAreaPalette, _scroll_area()

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.06
Nodes (7): DSCircle, DSBlinkAnimation, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSStory"
Cohesion: 0.11
Nodes (3): _story(), DSStory, DSStoryState

### Community 57 - "DSNotice"
Cohesion: 0.08
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.08
Nodes (5): DSLabel, DSTextColorable, DSLabelStyle, TestLabelIdentifier, _label()

### Community 62 - "TestTableIdentifier"
Cohesion: 0.16
Nodes (3): TestTableIdentifier, identified_table(), table_rows()

### Community 63 - "test_story_code.py"
Cohesion: 0.16
Nodes (8): story_code(), _draw(), _run(), _story(), TestStoryCode, _with_code(), build(), component_slug()

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.09
Nodes (10): pytest_collection_modifyitems(), pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff() (+2 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 68 - "pyqt6_qtcore"
Cohesion: 0.05
Nodes (3): _DSCompleter, DSShimmerAnimation, DSSlideAnimation

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.07
Nodes (9): DSEmptyState, _style_for(), DSImageLabel, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, TestImageLabel, _empty_state() (+1 more)

### Community 73 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (11): DSColorTokens, _DSPalette, DSFontFamily, DSIconStyle, DSLayoutTokens, DSShadowConfig, DSShadows, DSTypographyTokens (+3 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.12
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (4): DSButtonType, DSButtonWidth, _button_row(), _warning()

### Community 77 - "DSContainer"
Cohesion: 0.08
Nodes (4): DSContainer, TestContainerIdentifier, TestContainerShadow, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 80 - "test_bar_chart.py"
Cohesion: 0.19
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.11
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "frames"
Cohesion: 0.10
Nodes (7): frames(), record(), _changed(), _story(), TestMotion, TestSnapshotHover, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "DSAvatarProfile"
Cohesion: 0.13
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 89 - "DSTextCell"
Cohesion: 0.07
Nodes (9): DSBadgeCell, DSCellOption, DSTextCell, DSTableBadge, option(), painted(), TestBadgeCell, TestCellOption (+1 more)

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 95 - "test_table.py"
Cohesion: 0.08
Nodes (9): columns(), rows(), table(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTablePalette (+1 more)

### Community 96 - "DSMotionStory"
Cohesion: 0.20
Nodes (3): _freeze(), _freeze_shimmer(), DSMotionStory

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 107 - "ds_set_style_role"
Cohesion: 0.12
Nodes (5): ds_set_style_role(), DSStyleRole, roles_of(), selector_lines(), TestStyleRole

### Community 108 - "stories/buttons/button.py"
Cohesion: 0.39
Nodes (6): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of()

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "components/tables/table.py"
Cohesion: 0.06
Nodes (17): _DSBand, column_cell(), band_style(), cell_content_rect(), cell_text(), column_key(), column_style(), header_font() (+9 more)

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

### Community 118 - "LoadingHandlerSpy"
Cohesion: 0.10
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 119 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 120 - "DSNavItem"
Cohesion: 0.23
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "make"
Cohesion: 0.07
Nodes (7): make(), build(), table(), TestTableSectionCards, TestTableSectionLimits, TestTableSectionLiveCell, TestTableSections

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
Nodes (7): CallbackRecorderMock, alphas(), blink(), target(), positions(), shimmer(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "buttons/base.py"
Cohesion: 0.07
Nodes (12): _ink_center(), _measure_ink_center(), _status_icon(), DSIconLabel, glyph(), icon_font(), paint_icon(), _calendar_qss() (+4 more)

### Community 137 - "make"
Cohesion: 0.13
Nodes (4): make(), build(), TestLabel, TestPaletteDarkBrand

### Community 139 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 147 - "ds_paint_card"
Cohesion: 0.20
Nodes (3): ds_paint_card(), ds_paint_box(), _paint_border()

### Community 148 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

### Community 151 - "stories/scroll/scroll_area.py"
Cohesion: 0.18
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

### Community 155 - "components/__init__.py"
Cohesion: 0.10
Nodes (5): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, TestSizeMode, _header()

### Community 157 - "DSRoundable"
Cohesion: 0.11
Nodes (4): DSRoundable, DSCorner, Spy, TestRoundable

### Community 159 - "DSPalette"
Cohesion: 0.06
Nodes (11): _view_style(), DSPaletteable, _bar_style(), _orientation_style(), ds_style_selector(), qss_color(), DSPalette, TestScrollBarInComponents (+3 more)

### Community 163 - "conftest.py"
Cohesion: 0.15
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 165 - "test_build.py"
Cohesion: 0.11
Nodes (11): _build(), unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts (+3 more)

### Community 167 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 173 - "_DSRowDelegate"
Cohesion: 0.17
Nodes (3): ds_card_mask(), _mask(), _DSRowDelegate

### Community 176 - "_DSTableModel"
Cohesion: 0.05
Nodes (8): _DSTableModel, DSCell, DSSectionCell, _DSSectionLines, DSTableBand, DSTableRow, DSTableSection, sections()

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 190 - "DSIdentifiable"
Cohesion: 0.08
Nodes (7): _divider_color(), ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 194 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 195 - ".blank"
Cohesion: 0.13
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 197 - "component_pages.py"
Cohesion: 0.11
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
Cohesion: 0.09
Nodes (3): row_height(), _DSLiveCell, _DSTableView

### Community 208 - "test_text_color.py"
Cohesion: 0.23
Nodes (3): _center(), ColorLabel, TestTextColor

### Community 213 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 219 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 220 - "DSStatusType"
Cohesion: 0.09
Nodes (7): ds_badge_palette(), ds_badge_size(), ds_paint_badge(), _ds_text_size(), _palette(), DSBadgeSize, DSStatusType

### Community 222 - ".from_icon"
Cohesion: 0.10
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, ink()

### Community 225 - "DSBarChartItem"
Cohesion: 0.17
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1649 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **113 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSProgressBar`, `DSImage`, `buttons/base.py`, `DSDialog`, `make`, `make_notice`, `.__init__`, `_DSCheckboxItem`, `DSScrollBar`, `TestPaletteable`, `DSOption`, `DSSelectInput`, `ds_scrollbar_setup`, `_DSSlot`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `.set_header`, `foundation_pages.py`, `DSBarChart`, `_DSHeader`, `DSDialogAction`, `_DSSearchDelegate`, `TestDSProgressBarShimmer`, `components/charts/bar_chart.py`, `DSStatCard`, `DSAreaInput`, `make`, `components/containers/container.py`, `TestInputBase`, `DSCircle`, `_DSInputFrame`, `DSInputGroup`, `DSNotice`, `Hashable`, `.from_accent`, `HeaderSpy`, `DSLabel`, `DSIdentifiable`, `Components available`, `pyqt6_qtcore`, `DSDetailList`, `DSEmptyState`, `tokens/__init__.py`, `.__init__`, `DSTypographyToken`, `DSButtonType`, `DSContainer`, `_DSTableView`, `make`, `DSDateInput`, `frames`, `DSInputType`, `_DSSegmentButton`, `TestContainer`, `DSTextCell`, `DSStatusType`, `make`, `test_table.py`, `DSBadge`, `dialogs/types.py`, `test_progress_bar.py`, `test_badge.py`, `TestStatusType`, `components/tables/table.py`, `test_tabs.py`, `make_avatar`, `make`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 75 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 75 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSInputMask` connect `DSInputMask` to `pyqt6_qtcore`, `masks/types.py`, `DSCurrencySpec`, `DSMaskHandler`, `.to_decimal`, `DSMaskable`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `DSTableColumn` (e.g. with `_DSBand` and `_DSTableCells`) actually correct?**
  _`DSTableColumn` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Should `snapshot.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07207207207207207 - nodes in this community are weakly interconnected._