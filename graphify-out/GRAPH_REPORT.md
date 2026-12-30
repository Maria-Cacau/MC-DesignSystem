# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 306 files · ~109,766 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4993 nodes · 11064 edges · 252 communities (136 shown, 116 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 914 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6f361bde`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- __main__.py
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
- _DSWidgetSlot
- read_asset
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
- DSStory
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
- TestSelectInputOptions
- test_progress_bar.py
- make_dialog
- DSImageLabel
- TestMaskHandler
- DSSelectable
- bump
- _DSTableCells
- mocks/__init__.py
- DSPalette
- DSStatCard
- DSAreaInput
- make
- make_profile
- write_wiki
- TestInputBase
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- test_detail_list.py
- test_input_group.py
- DSLabel
- DSPaletteable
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
- tokens/__init__.py
- DSDialogModel
- buttons/__init__.py
- DSContainer
- TestIdentifiable
- SignalRecorderMock
- test_bar_chart.py
- DSDateInput
- DSSidebar
- frames
- test_selectable.py
- api.py
- DSAvatarProfile
- painted_columns
- _DSSegmentButton
- DSCell
- TestHoverable
- make
- make_empty
- .from_pixmap
- TestTableIdentifier
- test_pages.py
- _DSBarChartCanvas
- _DSSegmentLayout
- DSBadge
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- make_rows
- render
- make
- TestStatusType
- DSButton
- test_paletteable.py
- TestStyleRole
- stories/buttons/button.py
- DSCurrencySpec
- TestIcon
- components/tables/table.py
- test_segmented.py
- TestTabsNative
- make
- test_tabs.py
- DSMaskable
- test_input_validator.py
- LoadingHandlerSpy
- make_avatar
- DSNavItem
- TestInputGroupSubmit
- DSTableSection
- _DSCombo
- DSInputMask
- stories/tables/table.py
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- stories/indicators/progress_bar.py
- TestSidebarSelection
- recheck
- on_modal
- CallbackRecorderMock
- DSButtonBase
- pyqt6_qtgui
- DSTable
- text_color
- DSDigitSpec
- make_notice
- TestTableWidgetFactory
- test_button.py
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- DSImage
- .__init__
- _DSCheckboxItem
- TestSlideAnimation
- scrolling.py
- steps
- ds_scrollbar_setup
- test_widget_slot.py
- ds_set_style_role
- _DSSlot
- DSRoundable
- TestSegmentedIndicator
- _DSDateEdit
- snapshot.py
- TestBlinkAnimation
- conftest.py
- DSDetailRow
- test_build.py
- ds_paint_bar
- .dark_brand
- DSBarChart
- test_painted_cells.py
- MC Design System
- _DSSearchDelegate
- masks/types.py
- _DSRowDelegate
- TestShimmerAnimation
- test_colors.py
- _DSTableModel
- DSBlinkAnimation
- components/containers/container.py
- make
- DSSlideAnimation
- .initials
- _DSInputFrame
- _DSSectionLines
- test_sidebar.py
- .from_accent
- HoverableHostSpy
- DSViewCell
- test_icon_size.py
- pyqt6_qtwidgets
- .__init__
- motion/__init__.py
- component_slug
- Components available
- .blank
- TestDSDetailListIdentifier
- with_imports
- release.yml
- site
- test_bar_paint.py
- DSBarChartStyle
- TestSidebarHeader
- _DSLazyCells
- TestSidebarItems
- _DSTableView
- test_text_color.py
- _Clock
- .from_icon
- DSImageable
- TestTableLiveCell
- publish
- test_size_mode.py
- DSInputType
- ds_paint_card
- TestTableUpdateRow
- foundation_pages.py
- permissions
- nav_item.py
- inspect
- test_image.py
- _DSHeader
- DSBarChartItem
- _SpyView
- test_table.py
- SizedWidgetStub
- environment
- dialogs/__init__.py
- test_badge.py
- dialogs/test_types.py
- env
- pytest
- TestTableHighlight
- pathlib
- _DSEmptyStateLabel
- TestSegmentedRequiredSelection
- test_text_style.py
- TestDSBarChartIdentifier
- _TextMarginStyle
- .test_paste
- TestBadgeIdentifier
- TestLabelIdentifier

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 192 edges
2. `DSTableColumn` - 88 edges
3. `DSTable` - 78 edges
4. `DSButton` - 74 edges
5. `DSImage` - 70 edges
6. `DSSelectInput` - 62 edges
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

## Communities (252 total, 116 thin omitted)

### Community 1 - "__main__.py"
Cohesion: 0.10
Nodes (12): without_images(), write_components(), write_foundations(), _build(), _check_fonts(), _config(), _home(), main() (+4 more)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.06
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.12
Nodes (9): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+1 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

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
Cohesion: 0.07
Nodes (8): DSTextInput, TestTextInputIdentifier, build(), _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 14 - "read_asset"
Cohesion: 0.13
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 18 - "DSScrollBar"
Cohesion: 0.10
Nodes (7): DSScrollBar, TestScrollAreaBuild, big_table(), send_enter(), send_leave(), TestScrollBarHover, TestScrollBarStyle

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

### Community 26 - "DSStory"
Cohesion: 0.13
Nodes (4): ComponentPages, _file(), DSMotionStory, DSStory

### Community 27 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSScrollArea"
Cohesion: 0.20
Nodes (4): DSScrollArea, _pixels(), TestScrollAreaPalette, _scroll_area()

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSTableColumn"
Cohesion: 0.17
Nodes (6): DSTableColumn, CellSpy, make(), TestTableColumnStyle, TestTableCustomCell, TestTableWidgetCells

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.09
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "TestSelectInputOptions"
Cohesion: 0.09
Nodes (3): make(), build(), TestSelectInputOptions

### Community 38 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarIdentifier, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.14
Nodes (5): make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogWidth

### Community 41 - "TestMaskHandler"
Cohesion: 0.22
Nodes (5): cursor(), key(), make(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 46 - "DSPalette"
Cohesion: 0.05
Nodes (13): _calendar_qss(), _make_divider(), _style_divider(), _bar_style(), _orientation_style(), ds_style_selector(), qss_color(), with_alpha() (+5 more)

### Community 47 - "DSStatCard"
Cohesion: 0.09
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.09
Nodes (8): _check_mode(), DSAreaInput, DSSizeMode, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 50 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 51 - "write_wiki"
Cohesion: 0.11
Nodes (10): call(), _convert(), target(), pages(), WikiPage, write_wiki(), root(), TestPages (+2 more)

### Community 52 - "TestInputBase"
Cohesion: 0.17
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

### Community 57 - "DSNotice"
Cohesion: 0.11
Nodes (3): DSNotice, build(), _notice()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.09
Nodes (3): DSLabel, DSTextColorable, build()

### Community 63 - "test_story_code.py"
Cohesion: 0.21
Nodes (7): story_code(), _draw(), _run(), _story(), TestStoryCode, _with_code(), build()

### Community 64 - "make"
Cohesion: 0.19
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.09
Nodes (9): pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff(), _relative() (+1 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.10
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (17): _DSBarChartGeometry, _status_icon(), DSColorTokens, _DSPalette, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens (+9 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (5): DSDialogModel, labels(), TestDSDialogHeader, _confirm(), _notice()

### Community 77 - "DSContainer"
Cohesion: 0.06
Nodes (6): DSContainer, color_at(), TestContainer, TestContainerIdentifier, TestContainerShadow, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "SignalRecorderMock"
Cohesion: 0.20
Nodes (9): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_() (+1 more)

### Community 80 - "test_bar_chart.py"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "frames"
Cohesion: 0.09
Nodes (7): frames(), record(), _changed(), _story(), TestMotion, TestSnapshotHover, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.13
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 87 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 89 - "DSCell"
Cohesion: 0.09
Nodes (5): DSCell, DSSectionCell, DSTextCell, DSTableBand, TestTextCell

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
Cohesion: 0.11
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 95 - "TestTableIdentifier"
Cohesion: 0.16
Nodes (3): TestTableIdentifier, identified_table(), table_rows()

### Community 96 - "test_pages.py"
Cohesion: 0.08
Nodes (8): slug(), ComponentDoc, parse(), TestParse, TestBuild, TestCatalog, TestComponentPages, TestFoundationPages

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "render"
Cohesion: 0.21
Nodes (4): TestDSProgressBarPainting, TestDSProgressBarShimmer, close(), render()

### Community 103 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (6): DSButton, build(), TestButtonIdentifier, _button(), _button_row(), _warning()

### Community 106 - "test_paletteable.py"
Cohesion: 0.11
Nodes (6): image_widget(), TestImageable, palette_case(), make(), TestPaletteable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "stories/buttons/button.py"
Cohesion: 0.11
Nodes (13): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of(), _focus_editor(), _hover_month() (+5 more)

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "components/tables/table.py"
Cohesion: 0.06
Nodes (17): _DSBand, column_cell(), band_style(), cell_content_rect(), cell_text(), column_key(), column_style(), header_font() (+9 more)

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
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 118 - "LoadingHandlerSpy"
Cohesion: 0.11
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 119 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableSection"
Cohesion: 0.05
Nodes (12): DSTableRow, DSTableSection, HeaderSpy, make(), build(), sections(), table(), TestTableSectionCards (+4 more)

### Community 125 - "stories/tables/table.py"
Cohesion: 0.31
Nodes (7): _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table(), _widget_cells()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "stories/indicators/progress_bar.py"
Cohesion: 0.14
Nodes (5): _freeze(), _freeze_shimmer(), TestComponentsRender, TestPackageImports, TestPublicApi

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.16
Nodes (7): CallbackRecorderMock, alphas(), blink(), target(), positions(), slide(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "pyqt6_qtgui"
Cohesion: 0.05
Nodes (11): _ink_center(), _measure_ink_center(), DSIconLabel, glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon (+3 more)

### Community 137 - "text_color"
Cohesion: 0.20
Nodes (3): make(), TestLabel, text_color()

### Community 139 - "make_notice"
Cohesion: 0.15
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 140 - "TestTableWidgetFactory"
Cohesion: 0.13
Nodes (3): build(), table(), TestTableWidgetFactory

### Community 141 - "test_button.py"
Cohesion: 0.14
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 144 - "DSImage"
Cohesion: 0.08
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 151 - "scrolling.py"
Cohesion: 0.32
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 152 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 153 - "ds_scrollbar_setup"
Cohesion: 0.15
Nodes (4): _DSAreaEdit, ds_scrollbar_setup(), TestScrollBarSetup, _list()

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "ds_set_style_role"
Cohesion: 0.10
Nodes (6): DSSectionHeader, ds_set_style_role(), DSStyleRole, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 157 - "DSRoundable"
Cohesion: 0.11
Nodes (4): DSRoundable, DSCorner, Spy, TestRoundable

### Community 161 - "snapshot.py"
Cohesion: 0.12
Nodes (8): pytest_collection_modifyitems(), TestSelectStoryIds, TestSnapshots, baseline_path(), font_report(), main(), missing_ids(), select_story_ids()

### Community 163 - "conftest.py"
Cohesion: 0.11
Nodes (10): load_fonts(), add(), _fonts(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font() (+2 more)

### Community 165 - "test_build.py"
Cohesion: 0.13
Nodes (9): unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts, TestUnfinished (+1 more)

### Community 169 - "test_painted_cells.py"
Cohesion: 0.14
Nodes (6): DSBadgeCell, DSTableBadge, option(), painted(), TestBadgeCell, TestCellOption

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 173 - "_DSRowDelegate"
Cohesion: 0.16
Nodes (4): ds_card_mask(), _mask(), DSCellOption, _DSRowDelegate

### Community 175 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 188 - "DSViewCell"
Cohesion: 0.13
Nodes (3): _DSSectionViewPainter, _DSViewPainter, DSViewCell

### Community 190 - "pyqt6_qtwidgets"
Cohesion: 0.05
Nodes (6): _DSCompleter, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifierPart

### Community 192 - "motion/__init__.py"
Cohesion: 0.15
Nodes (4): DSShimmerAnimation, positions(), shimmer(), target()

### Community 193 - "component_slug"
Cohesion: 0.13
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 194 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 198 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 199 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 207 - "_DSTableView"
Cohesion: 0.09
Nodes (3): row_height(), _DSLiveCell, _DSTableView

### Community 208 - "test_text_color.py"
Cohesion: 0.23
Nodes (3): _center(), ColorLabel, TestTextColor

### Community 213 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 216 - "ds_paint_card"
Cohesion: 0.10
Nodes (3): _DSShadowBackdrop, _shadow_patch(), ds_paint_card()

### Community 218 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 219 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 220 - "nav_item.py"
Cohesion: 0.08
Nodes (8): ds_badge_palette(), ds_badge_size(), ds_paint_badge(), _ds_text_size(), _palette(), DSBadgeSize, ds_paint_box(), _paint_border()

### Community 222 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 225 - "DSBarChartItem"
Cohesion: 0.15
Nodes (4): _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 227 - "test_table.py"
Cohesion: 0.09
Nodes (7): columns(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTablePalette

### Community 229 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 232 - "test_badge.py"
Cohesion: 0.12
Nodes (5): background(), border_color(), dot_color(), rendered(), TestBadgeBorder

### Community 233 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 234 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 236 - "pytest"
Cohesion: 0.09
Nodes (3): TestCellKind, TestMaskable, TestCorner

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1645 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **116 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSProgressBar`, `DSAvatar`, `pyqt6_qtgui`, `DSDialog`, `text_color`, `make_notice`, `.__init__`, `_DSCheckboxItem`, `DSScrollBar`, `DSOption`, `ds_scrollbar_setup`, `ds_set_style_role`, `_DSSlot`, `DSScrollArea`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSDetailRow`, `.dark_brand`, `DSBarChart`, `make_dialog`, `test_painted_cells.py`, `_DSSearchDelegate`, `DSStatCard`, `DSAreaInput`, `make`, `components/containers/container.py`, `TestInputBase`, `DSCircle`, `_DSInputFrame`, `DSInputGroup`, `DSNotice`, `Hashable`, `.from_accent`, `DSLabel`, `DSPaletteable`, `pyqt6_qtwidgets`, `.__init__`, `Components available`, `DSStatusBar`, `DSEmptyState`, `tokens/__init__.py`, `buttons/__init__.py`, `DSContainer`, `_DSTableView`, `DSDateInput`, `DSSidebar`, `frames`, `DSAvatarProfile`, `DSInputType`, `_DSSegmentButton`, `foundation_pages.py`, `nav_item.py`, `make`, `_DSHeader`, `test_table.py`, `render`, `make`, `test_badge.py`, `TestStatusType`, `test_paletteable.py`, `components/tables/table.py`, `test_tabs.py`, `make_avatar`, `DSTableSection`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 73 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 73 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSAvatar`, `pyqt6_qtgui`, `DSButtonBase`, `DSDialog`, `story_code.py`, `_DSNavItemButton`, `DSImageLabel`, `components/__init__.py`, `DSNotice`, `DSPaletteable`, `Components available`, `.blank`, `DSEmptyState`, `tokens/__init__.py`, `buttons/__init__.py`, `DSDateInput`, `.from_icon`, `DSImageable`, `DSAvatarProfile`, `nav_item.py`, `.from_pixmap`, `test_image.py`, `QColor`, `DSButton`, `pathlib`, `DSNavItem`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `DSTableColumn` (e.g. with `_DSBand` and `_DSTableCells`) actually correct?**
  _`DSTableColumn` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Should `__main__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10037878787878787 - nodes in this community are weakly interconnected._