# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 306 files · ~110,294 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 5017 nodes · 11104 edges · 239 communities (127 shown, 112 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 930 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `02bb57e5`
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
- .from_icon
- load_fonts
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
- test_area_input.py
- TestSelectInputSearch
- shared/__init__.py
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
- TestMaskHandler
- DSSelectable
- bump
- _DSTableCells
- test_base.py
- DSPaletteRole
- DSStatCard
- DSAreaInput
- make
- make_profile
- wiki.py
- text_color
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
- SignalRecorderMock
- TestInputMask
- SnapshotReport
- code-standardize.yml
- pyqt6_qtcore
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- components/__init__.py
- DSDialogModel
- DSButtonType
- _DSLoopAnimation
- DSContainer
- test_identifiable.py
- make
- test_bar_chart.py
- DSDateInput
- snapshot.py
- test_selectable.py
- api.py
- DSAvatarProfile
- _DSSegmentButton
- DSTextCell
- TestHoverable
- make
- make_empty
- .from_pixmap
- ds_paint_card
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
- test_style_role.py
- _DSSlot
- DSCurrencySpec
- TestIcon
- metrics.py
- test_segmented.py
- TestTabsNative
- make
- test_tabs.py
- DSMaskable
- TestInputValidator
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
- TestComponentsRender
- TestSidebarSelection
- recheck
- on_modal
- mocks/__init__.py
- DSButtonBase
- buttons/base.py
- DSTable
- .dark_brand
- DSDigitSpec
- make_notice
- TestTableWidgetFactory
- .initials
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- DSImage
- .__init__
- _DSCheckboxItem
- card_paint.py
- TestPaletteable
- TestSlideAnimation
- scrolling.py
- steps
- ds_scrollbar_setup
- _DSWidgetSlot
- DSSectionHeader
- DSRoundable
- TestSegmentedIndicator
- DSPalette
- DSShadowConfig
- test_status_bar.py
- TestBlinkAnimation
- conftest.py
- DSDetailRow
- test_build.py
- .set_header
- .test_typing_past_maximum_is_locked
- DSBarChart
- _search.py
- MC Design System
- _DSSearchDelegate
- masks/types.py
- TestShimmerAnimation
- is_running
- components/tables/table.py
- test_size_mode.py
- TestStatusBarAccessory
- _DSDateEdit
- _DSInputFrame
- TestCorner
- test_sidebar.py
- .from_accent
- HoverableHostSpy
- test_icon_size.py
- _DSPalette
- TestDSDialogActionRole
- component_slug
- Components available
- .blank
- TestDSDetailListIdentifier
- component_pages.py
- release.yml
- site
- ds_paint_bar
- Date
- _DSLazyCells
- TestCellKind
- _DSTableView
- test_text_color.py
- _Clock
- TestDSProgressBarIdentifier
- TestTextStyle
- TestTableLiveCell
- publish
- TestSidebarHeader
- DSInputType
- _DSShadowBackdrop
- permissions
- DSStatusType
- inspect
- test_image.py
- DSBarChartItem
- environment
- dialogs/types.py
- test_imageable.py
- test_badge.py
- env
- TestMaskable
- TestDSBarChartIdentifier

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 196 edges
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

## Communities (239 total, 112 thin omitted)

### Community 1 - "__main__.py"
Cohesion: 0.08
Nodes (16): without_images(), write_components(), _colors(), _swatches(), _type_sample(), _typography(), write_foundations(), _check_fonts() (+8 more)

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

### Community 7 - "make"
Cohesion: 0.14
Nodes (7): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (10): DSDialog, DSDialogAction, build(), TestDialogIdentifier, TestDSDialogAction, _confirm(), _form(), _form_error() (+2 more)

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
Nodes (8): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _focus_editor(), _input(), _mono_number()

### Community 13 - ".from_icon"
Cohesion: 0.12
Nodes (4): DSImageLabel, TestNoticeIdentifier, TestImageLabel, TestImageResolved

### Community 14 - "load_fonts"
Cohesion: 0.11
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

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

### Community 22 - "DSLoadingHandler"
Cohesion: 0.06
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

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

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSTableColumn"
Cohesion: 0.05
Nodes (18): DSTableColumn, CellSpy, columns(), make(), build(), rows(), table(), TestTableColumns (+10 more)

### Community 33 - "make"
Cohesion: 0.07
Nodes (7): _is_light(), make(), render(), TestButton, TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 35 - "DSSegmented"
Cohesion: 0.09
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.09
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.18
Nodes (3): make_dialog(), TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 41 - "TestMaskHandler"
Cohesion: 0.15
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "test_base.py"
Cohesion: 0.14
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 46 - "DSPaletteRole"
Cohesion: 0.14
Nodes (3): _DSBarChartGeometry, DSBarChartStyle, DSPaletteRole

### Community 47 - "DSStatCard"
Cohesion: 0.11
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.09
Nodes (8): _check_mode(), DSAreaInput, DSSizeMode, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 49 - "make"
Cohesion: 0.10
Nodes (3): make(), TestBadge, TestBadgeBorder

### Community 50 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 51 - "wiki.py"
Cohesion: 0.10
Nodes (12): call(), clone(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki() (+4 more)

### Community 52 - "text_color"
Cohesion: 0.06
Nodes (11): DSScrollArea, make(), build(), TestInputBase, make(), build(), TestLabel, _pixels() (+3 more)

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.07
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSStory"
Cohesion: 0.04
Nodes (19): ComponentPages, _file(), _story(), _accent_palette(), _build(), build(), _build_constrained(), build() (+11 more)

### Community 57 - "DSNotice"
Cohesion: 0.10
Nodes (3): DSNotice, build(), _notice()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.08
Nodes (5): DSContainerStyle, DSLabel, DSLabelStyle, TestLabelIdentifier, _label()

### Community 62 - "TestTableIdentifier"
Cohesion: 0.16
Nodes (3): TestTableIdentifier, identified_table(), table_rows()

### Community 63 - "test_story_code.py"
Cohesion: 0.16
Nodes (8): story_code(), _draw(), _run(), _story(), TestStoryCode, _with_code(), build(), logo_image()

### Community 64 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.12
Nodes (6): pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 68 - "pyqt6_qtcore"
Cohesion: 0.05
Nodes (11): DSImageable, DSPaletteable, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart (+3 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.09
Nodes (3): DSStatusBar, build(), _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.10
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "components/__init__.py"
Cohesion: 0.03
Nodes (9): DSColorTokens, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSShadows, DSTextStyle, DSTypographyToken (+1 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.14
Nodes (5): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _notice()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (4): DSButtonType, DSButtonWidth, _button_row(), _warning()

### Community 76 - "_DSLoopAnimation"
Cohesion: 0.06
Nodes (4): DSBlinkAnimation, _DSLoopAnimation, DSShimmerAnimation, DSSlideAnimation

### Community 77 - "DSContainer"
Cohesion: 0.09
Nodes (6): DSContainer, color_at(), TestContainer, TestContainerIdentifier, TestContainerShadow, _container()

### Community 78 - "test_identifiable.py"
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

### Community 83 - "snapshot.py"
Cohesion: 0.07
Nodes (11): frames(), record(), _changed(), _story(), TestMotion, TestSnapshotHover, TestSnapshots, baseline_path() (+3 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.15
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 89 - "DSTextCell"
Cohesion: 0.08
Nodes (6): DSBadgeCell, DSTextCell, DSTableBadge, painted(), TestBadgeCell, TestTextCell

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
Cohesion: 0.13
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "test_progress_bar.py"
Cohesion: 0.10
Nodes (7): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarShimmer, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 105 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 107 - "test_style_role.py"
Cohesion: 0.17
Nodes (3): roles_of(), selector_lines(), TestStyleRole

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "metrics.py"
Cohesion: 0.05
Nodes (19): _DSBand, column_cell(), band_style(), cell_content_rect(), cell_text(), column_key(), column_style(), header_font() (+11 more)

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

### Community 119 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 120 - "DSSidebar"
Cohesion: 0.17
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "make"
Cohesion: 0.04
Nodes (12): DSTableRow, HeaderSpy, make(), build(), sections(), table(), TestTableSectionCards, TestTableSectionHeader (+4 more)

### Community 125 - "stories/tables/table.py"
Cohesion: 0.27
Nodes (8): _actions_cell(), _column_highlight(), _column_style(), _columns(), _hover_second_row(), _row_highlight(), _table(), _widget_cells()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "TestComponentsRender"
Cohesion: 0.22
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (8): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target(), positions(), shimmer(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "buttons/base.py"
Cohesion: 0.07
Nodes (11): _ink_center(), _measure_ink_center(), DSIconLabel, glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon (+3 more)

### Community 139 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 144 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 147 - "card_paint.py"
Cohesion: 0.17
Nodes (4): ds_card_mask(), _mask(), ds_paint_box(), _paint_border()

### Community 148 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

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
Cohesion: 0.18
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 157 - "DSRoundable"
Cohesion: 0.11
Nodes (4): DSRoundable, DSCorner, Spy, TestRoundable

### Community 159 - "DSPalette"
Cohesion: 0.04
Nodes (18): _calendar_qss(), _view_style(), _divider_color(), _bar_style(), _orientation_style(), qss_color(), with_alpha(), DSPalette (+10 more)

### Community 163 - "conftest.py"
Cohesion: 0.08
Nodes (13): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), TestSelectStoryIds (+5 more)

### Community 165 - "test_build.py"
Cohesion: 0.11
Nodes (11): _build(), unfinished(), _wiki(), builds(), use(), folders(), TestBuild, empty_page() (+3 more)

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 176 - "components/tables/table.py"
Cohesion: 0.04
Nodes (8): _DSTableModel, DSSectionCell, _DSLine, _DSSectionLines, DSCellKind, DSTableBand, DSTableCell, DSTableSection

### Community 185 - "test_sidebar.py"
Cohesion: 0.13
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarItems, TestSidebarPalette

### Community 193 - "component_slug"
Cohesion: 0.14
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 194 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 197 - "component_pages.py"
Cohesion: 0.07
Nodes (7): slug(), ComponentDoc, parse(), with_imports(), TestParse, TestWithImports, TestComponentPages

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
Cohesion: 0.06
Nodes (5): DSCellOption, _DSLiveCell, _DSHeader, _DSRowDelegate, _DSTableView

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

### Community 220 - "DSStatusType"
Cohesion: 0.08
Nodes (8): ds_badge_palette(), ds_badge_size(), ds_paint_badge(), _ds_text_size(), _palette(), DSBadgeSize, _status_icon(), DSStatusType

### Community 222 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 225 - "DSBarChartItem"
Cohesion: 0.17
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 229 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 232 - "test_badge.py"
Cohesion: 0.14
Nodes (5): background(), border_color(), dot_color(), rendered(), TestBadgeIdentifier

### Community 234 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1650 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **112 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `__main__.py`, `DSProgressBar`, `test_dialog.py`, `DSAvatar`, `buttons/base.py`, `DSDialog`, `.dark_brand`, `make_notice`, `.__init__`, `_DSCheckboxItem`, `DSScrollBar`, `TestPaletteable`, `DSOption`, `DSSelectInput`, `ds_scrollbar_setup`, `TestCheckbox`, `DSTableColumn`, `make`, `_DSNavItemButton`, `DSSegmented`, `.set_header`, `make_dialog`, `DSBarChart`, `_search.py`, `_DSSearchDelegate`, `DSPaletteRole`, `DSStatCard`, `DSAreaInput`, `components/tables/table.py`, `make`, `text_color`, `DSCircle`, `_DSInputFrame`, `DSInputGroup`, `DSNotice`, `Hashable`, `.from_accent`, `DSLabel`, `Components available`, `pyqt6_qtcore`, `DSDetailList`, `DSEmptyState`, `components/__init__.py`, `Date`, `DSButtonType`, `DSContainer`, `_DSTableView`, `make`, `DSDateInput`, `snapshot.py`, `.__init__`, `DSInputType`, `_DSSegmentButton`, `DSStatusType`, `make`, `dialogs/types.py`, `test_progress_bar.py`, `test_badge.py`, `TestStatusType`, `_DSSlot`, `metrics.py`, `test_tabs.py`, `make_avatar`, `make`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 77 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 77 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `Components available`, `pyqt6_qtcore`, `test_select_input.py`, `components/__init__.py`, `DSOption`, `Hashable`, `_DSCombo`, `._style_calendar`, `DSPalette`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `DSTableColumn` (e.g. with `_DSBand` and `_DSTableCells`) actually correct?**
  _`DSTableColumn` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Should `__main__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07549361207897794 - nodes in this community are weakly interconnected._