# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 298 files · ~106,180 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4782 nodes · 10627 edges · 249 communities (125 shown, 124 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 800 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bbbc7c01`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- pyqt6_qtwidgets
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
- MC-DesignSystem
- test_button.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- render
- re
- wiki.py
- TestSelectInputSearch
- DSImage
- TestCheckbox
- DSSectionHeader
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- test_select_input.py
- test_progress_bar.py
- DSDialogAction
- DSStatusType
- TestMaskHandler
- DSSelectable
- bump
- _DSTableSizing
- DSPalette
- DSStatCard
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- DSScrollArea
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- test_loading.py
- test_detail_list.py
- test_input_group.py
- DSLabel
- DSLoading
- DSImageLabel
- SignalRecorderMock
- TestInputMask
- SnapshotReport
- standardize
- make_notice
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- test_fonts.py
- TestDSDialogHeader
- buttons/__init__.py
- make_profile
- DSContainer
- TestIdentifiable
- test_base.py
- test_bar_chart.py
- DSDateInput
- test_story_code.py
- test_selectable.py
- api.py
- LoadingHandlerSpy
- DSTable
- _DSSegmentButton
- TestTableWidgetFactory
- TestHoverable
- make
- make_empty
- .blank
- _DSCheckboxItem
- _DSSearchDelegate
- DSBarChart
- _DSSegmentLayout
- DSBadge
- make_rows
- inspect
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
- make_loading
- DSAvatar
- DSSidebar
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- render
- TestTabsInteraction
- test_label_style.py
- TestTypographyToken
- painted_columns
- TestSidebarSelection
- recheck
- on_modal
- mocks/__init__.py
- DSButtonBase
- ComponentPages
- DSAnimation
- .from_accent
- DSDigitSpec
- test_package.py
- test_animation.py
- _DSLoopAnimation
- ds_paint_bar
- .test_buttons_match_reference_option_rects_at_every_width
- TestPaletteable
- .__init__
- _DSShadowBackdrop
- DSSizeMode
- make_avatar
- TestSlideAnimation
- _Clock
- DSOption
- DSIconLabel
- test_widget_slot.py
- DSScrollBar
- steps
- .initials
- TestSegmentedIndicator
- DSBarChartStyle
- DSShadowConfig
- _DSTableCells
- TestBlinkAnimation
- snapshot.py
- DSDetailRow
- DSInputType
- make
- .from_icon
- _DSWidgetSlot
- MC Design System
- _DSBarChartCanvas
- test_input_mask.py
- tables/__init__.py
- TestShimmerAnimation
- pytest
- __main__.py
- test_area_input.py
- DSBarChartItem
- make
- release.yml
- site
- test_sidebar.py
- _DSTableModel
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- TestPaletteDefaults
- test_icon_size.py
- publish
- .__init__
- TestContainer
- make
- permissions
- label_of
- TestDSDetailListIdentifier
- .from_pixmap
- test_bar_paint.py
- environment
- components/containers/container.py
- env
- TestSidebarItems
- is_running
- .__init__
- test_size_mode.py
- _DSMovieFrame
- InsetBevelStyleMock
- TestSegmentedRequiredSelection
- _DSAreaEdit
- DSBlinkAnimation
- DSSlideAnimation
- dialogs/test_types.py
- HoverableHostSpy
- _DSInputFrame
- _DSDateEdit
- test_table.py
- charts/types.py
- TestSelectableOnWidgets
- _build
- _DSPalette
- TestDSBarChartIdentifier
- TestContainerIdentifier
- _button_row
- TestTextStyle

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 187 edges
2. `DSButton` - 79 edges
3. `DSImage` - 69 edges
4. `qss_color()` - 69 edges
5. `DSSelectInput` - 61 edges
6. `DSIdentifiable` - 56 edges
7. `DSPaletteable` - 54 edges
8. `DSTableColumn` - 54 edges
9. `make()` - 54 edges
10. `DSStory` - 52 edges

## Surprising Connections (you probably didn't know these)
- `Site de documentação` --references--> `DSMotionStory`  [INFERRED]
  CONTRIBUTING.md → tests/support/story.py
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py

## Import Cycles
- None detected.

## Communities (249 total, 124 thin omitted)

### Community 1 - "pyqt6_qtwidgets"
Cohesion: 0.04
Nodes (10): DSPaletteable, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart, DSShimmerAnimation (+2 more)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.08
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.12
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "component_pages.py"
Cohesion: 0.06
Nodes (9): slug(), ComponentDoc, parse(), with_imports(), TestParse, TestWithImports, TestCatalog, TestComponentPages (+1 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (9): DSDialog, DSDialogModel, TestDialogIdentifier, _confirm(), _form(), _form_error(), _notice(), _submit() (+1 more)

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "pipeline"
Cohesion: 0.07
Nodes (31): if, permissions, uses, concurrency, cancel-in-progress, group, jobs, actions-flow-diff (+23 more)

### Community 11 - "Como contribuir"
Cohesion: 0.11
Nodes (17): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Site de documentação, Snapshots no PR, Testes locais (+9 more)

### Community 12 - "DSTextInput"
Cohesion: 0.09
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "test_button.py"
Cohesion: 0.18
Nodes (7): _changed_bounds(), _is_light(), _show_idle(), shown(), _strongest_color(), TestButtonTextElision, ink_bounds()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (16): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSFontFamily (+8 more)

### Community 19 - "story_code.py"
Cohesion: 0.06
Nodes (21): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+13 more)

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.15
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 23 - "DSCheckbox"
Cohesion: 0.13
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 25 - "render"
Cohesion: 0.17
Nodes (6): _advance(), _assert_underlined(), _enter(), render(), TestButtonText, text_button()

### Community 26 - "re"
Cohesion: 0.08
Nodes (18): broken(), describe(), _missing_copy(), _paths(), plugin(), _board(), _item(), _labels() (+10 more)

### Community 27 - "wiki.py"
Cohesion: 0.10
Nodes (12): call(), clone(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki() (+4 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 33 - "make"
Cohesion: 0.07
Nodes (4): make(), TestButton, TestButtonPainting, build()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.08
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 38 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarIdentifier, TestDSProgressBarRepaint

### Community 39 - "DSDialogAction"
Cohesion: 0.15
Nodes (6): DSDialogAction, make_dialog(), build(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 40 - "DSStatusType"
Cohesion: 0.05
Nodes (8): _status_icon(), DSDialogActionRole, DSColorTokens, with_alpha(), _token(), DSStatusType, _bar(), TestPaletteDerived

### Community 41 - "TestMaskHandler"
Cohesion: 0.14
Nodes (7): cursor(), key(), make(), build(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 46 - "DSPalette"
Cohesion: 0.04
Nodes (20): _calendar_qss(), _DSCompleter, _make_divider(), _style_divider(), ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), _DSHeader (+12 more)

### Community 47 - "DSStatCard"
Cohesion: 0.14
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.11
Nodes (6): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 49 - "make"
Cohesion: 0.13
Nodes (3): make(), TestBadge, TestBadgeBorder

### Community 50 - "DSAvatarProfile"
Cohesion: 0.15
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "DSScrollArea"
Cohesion: 0.10
Nodes (6): DSScrollArea, foreground(), make(), build(), TestInputBase, TestScrollAreaBuild

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.11
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.05
Nodes (18): _story(), _stories_of(), _freeze(), _freeze_shimmer(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row() (+10 more)

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 58 - "test_loading.py"
Cohesion: 0.13
Nodes (9): advance(), box_of(), flush_deleted(), own_painting(), painted_area(), solid(), TestLoadingAnimation, TestLoadingBox (+1 more)

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.15
Nodes (5): DSLabel, TestLabelIdentifier, _container(), _label(), _scroll_area()

### Community 64 - "SignalRecorderMock"
Cohesion: 0.14
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.12
Nodes (6): pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "standardize"
Cohesion: 0.10
Nodes (19): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+11 more)

### Community 68 - "make_notice"
Cohesion: 0.15
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (3): DSStatusBar, build(), TestStatusBarIdentifier

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "test_fonts.py"
Cohesion: 0.10
Nodes (7): read_asset(), load_fonts(), _fonts(), TestReadAsset, _rewarm_icon_font(), TestFontFamily, TestLoadFonts

### Community 75 - "buttons/__init__.py"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 78 - "TestIdentifiable"
Cohesion: 0.10
Nodes (7): build(), make(), build(), named(), Page, TestIdentifiable, IdentifiableHostMock

### Community 79 - "test_base.py"
Cohesion: 0.13
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "test_bar_chart.py"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "test_story_code.py"
Cohesion: 0.08
Nodes (13): frames(), record(), story_code(), _changed(), _story(), TestMotion, _draw(), _run() (+5 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.08
Nodes (23): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+15 more)

### Community 86 - "LoadingHandlerSpy"
Cohesion: 0.10
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 87 - "DSTable"
Cohesion: 0.06
Nodes (11): DSTable, big_table(), TestTableIdentifier, _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight() (+3 more)

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".blank"
Cohesion: 0.12
Nodes (4): load(), TestImageBlank, TestImageSources, logo_image()

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 105 - "DSButton"
Cohesion: 0.07
Nodes (5): DSButton, build(), TestButtonIdentifier, _press(), _button()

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
Cohesion: 0.05
Nodes (18): _DSBand, _DSSlot, as_badge(), band_style(), cell_text(), column_style(), header_font(), header_height() (+10 more)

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

### Community 118 - "make_loading"
Cohesion: 0.22
Nodes (4): make_loading(), movie_of(), TestLoadingIdentifier, TestLoadingPlayback

### Community 120 - "DSSidebar"
Cohesion: 0.21
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "DSTableColumn"
Cohesion: 0.15
Nodes (5): DSTableColumn, make(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 125 - "render"
Cohesion: 0.21
Nodes (4): TestDSProgressBarPainting, TestDSProgressBarShimmer, close(), render()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "mocks/__init__.py"
Cohesion: 0.11
Nodes (9): ReadAssetSpy, CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target(), positions(), slide() (+1 more)

### Community 134 - "DSButtonBase"
Cohesion: 0.11
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 136 - "DSAnimation"
Cohesion: 0.12
Nodes (8): DSAnimation, build(), from_bytes(), from_file(), _loading(), build(), _moving(), loading_animation()

### Community 139 - "test_package.py"
Cohesion: 0.18
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 140 - "test_animation.py"
Cohesion: 0.16
Nodes (5): color_of(), parent(), TestAnimationMovie, TestAnimationSources, animated_bytes()

### Community 144 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 147 - "DSSizeMode"
Cohesion: 0.13
Nodes (4): _check_mode(), _check_mode(), _check_mode(), DSSizeMode

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "DSOption"
Cohesion: 0.14
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 153 - "DSIconLabel"
Cohesion: 0.16
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "DSScrollBar"
Cohesion: 0.20
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 156 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 161 - "_DSTableCells"
Cohesion: 0.14
Nodes (3): _DSTableCells, column_key(), DSTableBadge

### Community 163 - "snapshot.py"
Cohesion: 0.05
Nodes (20): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), _public_widgets() (+12 more)

### Community 166 - "make"
Cohesion: 0.14
Nodes (4): make(), build(), TestLabel, TestPaletteDarkBrand

### Community 168 - ".from_icon"
Cohesion: 0.09
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, ink()

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 175 - "pytest"
Cohesion: 0.08
Nodes (5): TestCellKind, TestMaskable, TestColorSources, TestQssColor, TestWithAlpha

### Community 176 - "__main__.py"
Cohesion: 0.06
Nodes (20): without_images(), write_components(), write_foundations(), _build(), _check_fonts(), _config(), _home(), main() (+12 more)

### Community 178 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 179 - "DSBarChartItem"
Cohesion: 0.13
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 181 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 182 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 185 - "test_sidebar.py"
Cohesion: 0.13
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarHeader, TestSidebarPalette

### Community 190 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 193 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 194 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 195 - "label_of"
Cohesion: 0.18
Nodes (3): label_of(), TestLoadingLayout, TestLoadingText

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 205 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 223 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 231 - "test_table.py"
Cohesion: 0.07
Nodes (10): columns(), rows(), table(), TestTableColumns, TestTableContent, TestTableDecoration, TestTableHeight, TestTableHover (+2 more)

### Community 237 - "_build"
Cohesion: 0.50
Nodes (5): _accent_palette(), _build(), build(), _build_constrained(), build()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1546 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **124 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `pyqt6_qtwidgets`, `DSDialog`, `.from_accent`, `TestPaletteable`, `.__init__`, `tokens/__init__.py`, `DSSizeMode`, `make_avatar`, `DSCheckbox`, `render`, `TestCheckbox`, `DSSectionHeader`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSDetailRow`, `DSInputType`, `make`, `DSDialogAction`, `DSStatusType`, `.from_icon`, `make`, `DSAvatarProfile`, `DSBadgeSize`, `DSScrollArea`, `DSCircle`, `DSInputGroup`, `.__init__`, `DSNotice`, `_DSTableModel`, `TestPaletteDefaults`, `DSLabel`, `DSLoading`, `.__init__`, `TestContainer`, `make`, `label_of`, `make_notice`, `DSStatusBar`, `.__init__`, `DSEmptyState`, `buttons/__init__.py`, `components/containers/container.py`, `DSDateInput`, `.__init__`, `test_story_code.py`, `api.py`, `_DSSegmentButton`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `_DSInputFrame`, `DSBadge`, `Hashable`, `test_table.py`, `TestStatusType`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`, `render`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 69 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSButton` connect `DSButton` to `pyqt6_qtwidgets`, `DSButtonBase`, `DSDialog`, `test_package.py`, `tokens/__init__.py`, `DSLoadingHandler`, `render`, `DSImage`, `DSSectionHeader`, `DSPalette`, `DSInputGroup`, `components/__init__.py`, `.test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor`, `test_input_group.py`, `SignalRecorderMock`, `DSEmptyState`, `buttons/__init__.py`, `DSTable`, `make_empty`, `_button_row`, `TestInputGroupSubmit`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `DSButton` (e.g. with `DSButtonState` and `DSButtonVisualState`) actually correct?**
  _`DSButton` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Should `pyqt6_qtwidgets` be split into smaller, more focused modules?**
  _Cohesion score 0.0403343023255814 - nodes in this community are weakly interconnected._