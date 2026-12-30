# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 297 files · ~104,155 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4727 nodes · 10449 edges · 241 communities (121 shown, 120 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 792 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `89892dd0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- pyqt6_qtcore
- release-type
- DSProgressBar
- pre-merge.yml
- form
- component_pages.py
- make
- DSDialog
- policies
- pipeline
- Como contribuir
- DSTextInput
- MC-DesignSystem
- ink_bounds
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- _Writer
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- dialogs/__init__.py
- re
- write_wiki
- TestSelectInputSearch
- DSImage
- TestCheckbox
- DSSectionHeader
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- DSOption
- test_progress_bar.py
- DSDialogAction
- with_alpha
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
- TestInputBase
- accept
- DSCircle
- DSInputGroup
- DSStory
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
- DSDialogModel
- buttons/__init__.py
- make_profile
- DSContainer
- TestIdentifiable
- ButtonBaseHostMock
- render
- DSDateInput
- test_story_code.py
- test_selectable.py
- api.py
- DSTable
- _DSSegmentButton
- TestTableWidgetFactory
- TestHoverable
- make
- make_empty
- .from_pixmap
- _DSCheckboxItem
- _DSSearchDelegate
- _DSSegmentLayout
- DSBadge
- test_bar_chart.py
- story_code.py
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- _DSLazyCells
- masks/types.py
- TestIcon
- components/__init__.py
- test_segmented.py
- TestTabsNative
- test_base.py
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
- TestLabelStyle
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
- DSBarChart
- make_avatar
- TestSlideAnimation
- _Clock
- foundation_pages.py
- DSIconLabel
- test_widget_slot.py
- test_scroll_bar.py
- steps
- .initials
- TestSegmentedIndicator
- charts/types.py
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
- TestTableHighlight
- TestShimmerAnimation
- test_colors.py
- __main__.py
- scrolling.py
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
- _paint
- environment
- .blank
- env
- TestSidebarItems
- _DSSlot
- .__init__
- TestTableDecoration
- test_size_mode.py
- _DSMovieFrame
- test_badge.py
- TestSegmentedRequiredSelection
- test_palette_role.py
- DSBlinkAnimation
- DSSlideAnimation
- TestDSDialogActionRole
- HoverableHostSpy
- _DSInputFrame
- _DSDateEdit
- test_table.py
- TestMaskable
- _DSPalette
- TestCellKind
- TestTextStyle

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 185 edges
2. `DSButton` - 73 edges
3. `DSImage` - 69 edges
4. `qss_color()` - 69 edges
5. `DSSelectInput` - 61 edges
6. `DSIdentifiable` - 56 edges
7. `DSPaletteable` - 54 edges
8. `DSTableColumn` - 54 edges
9. `DSStory` - 52 edges
10. `DSDialog` - 51 edges

## Surprising Connections (you probably didn't know these)
- `Site de documentação` --references--> `DSMotionStory`  [INFERRED]
  CONTRIBUTING.md → tests/support/story.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py
- `_file()` --uses--> `DSMotionStory`  [INFERRED]
  docs_site/component_pages.py → tests/support/story.py

## Import Cycles
- None detected.

## Communities (241 total, 120 thin omitted)

### Community 1 - "pyqt6_qtcore"
Cohesion: 0.04
Nodes (9): DSImageable, DSPaletteable, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart (+1 more)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.08
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "form"
Cohesion: 0.15
Nodes (7): click(), form(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock

### Community 6 - "component_pages.py"
Cohesion: 0.06
Nodes (10): slug(), ComponentDoc, parse(), with_imports(), TestParse, TestWithImports, TestBuild, TestCatalog (+2 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (8): DSDialog, build(), TestDialogIdentifier, _confirm(), _form(), _form_error(), _notice(), _submit()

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
Cohesion: 0.08
Nodes (10): DSTextInput, build(), TestTextInputIdentifier, build(), _disabled(), _error(), _filled(), _focus_editor() (+2 more)

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "ink_bounds"
Cohesion: 0.15
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (20): _ink_center(), _measure_ink_center(), _status_icon(), glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSColorTokens (+12 more)

### Community 19 - "_Writer"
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
Cohesion: 0.11
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "re"
Cohesion: 0.08
Nodes (18): broken(), describe(), _missing_copy(), _paths(), plugin(), _board(), _item(), _labels() (+10 more)

### Community 27 - "write_wiki"
Cohesion: 0.16
Nodes (6): pages(), write_wiki(), root(), TestPages, TestWriteWiki, wiki()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.08
Nodes (13): activate_first(), emitted(), focus_out(), make(), build(), picked(), search_host(), searching() (+5 more)

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.09
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "DSOption"
Cohesion: 0.08
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 38 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarIdentifier, TestDSProgressBarRepaint

### Community 39 - "DSDialogAction"
Cohesion: 0.12
Nodes (8): DSDialogAction, build(), form_with(), make_dialog(), TestDSDialogActionPalette, TestDSDialogContentAndActions, TestDSDialogWidth, TestDSDialogAction

### Community 40 - "with_alpha"
Cohesion: 0.14
Nodes (3): with_alpha(), _token(), TestPaletteDerived

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 46 - "DSPalette"
Cohesion: 0.04
Nodes (22): _calendar_qss(), _DSCompleter, _make_divider(), _style_divider(), DSScrollArea, ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style() (+14 more)

### Community 47 - "DSStatCard"
Cohesion: 0.18
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.05
Nodes (14): _check_mode(), _DSAreaEdit, DSAreaInput, _check_mode(), DSSizeMode, field_height(), host(), make() (+6 more)

### Community 50 - "DSAvatarProfile"
Cohesion: 0.15
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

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

### Community 56 - "DSStory"
Cohesion: 0.06
Nodes (18): _story(), _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of(), _freeze() (+10 more)

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (3): DSNotice, build(), TestNoticeIdentifier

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
Cohesion: 0.09
Nodes (5): DSContainerStyle, DSLabel, DSLabelStyle, TestLabelIdentifier, _label()

### Community 64 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (4): make(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.11
Nodes (6): pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "standardize"
Cohesion: 0.10
Nodes (19): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+11 more)

### Community 68 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (6): DSEmptyState, _style_for(), build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "test_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, _rewarm_icon_font(), TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.13
Nodes (5): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, identified_dialog()

### Community 75 - "buttons/__init__.py"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "DSContainer"
Cohesion: 0.13
Nodes (3): DSContainer, TestContainerIdentifier, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "ButtonBaseHostMock"
Cohesion: 0.13
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "render"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "test_story_code.py"
Cohesion: 0.09
Nodes (12): frames(), record(), story_code(), _story(), TestMotion, _draw(), _run(), _story() (+4 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 87 - "DSTable"
Cohesion: 0.06
Nodes (10): DSTable, big_table(), _actions_cell(), _column_highlight(), _column_style(), _columns(), _hover_second_row(), _row_highlight() (+2 more)

### Community 89 - "TestTableWidgetFactory"
Cohesion: 0.15
Nodes (3): build(), table(), TestTableWidgetFactory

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
Cohesion: 0.13
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 99 - "DSBadge"
Cohesion: 0.10
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (6): DSButton, build(), TestButtonIdentifier, _button(), _button_row(), _warning()

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "components/__init__.py"
Cohesion: 0.03
Nodes (18): _DSBand, as_badge(), band_style(), cell_text(), column_style(), header_font(), header_height(), line_height() (+10 more)

### Community 112 - "test_segmented.py"
Cohesion: 0.23
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "test_base.py"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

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

### Community 132 - "on_modal"
Cohesion: 0.19
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (8): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target(), positions(), slide(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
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

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 153 - "DSIconLabel"
Cohesion: 0.16
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "test_scroll_bar.py"
Cohesion: 0.15
Nodes (5): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 156 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 163 - "snapshot.py"
Cohesion: 0.04
Nodes (21): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), _changed() (+13 more)

### Community 166 - "make"
Cohesion: 0.13
Nodes (4): make(), build(), TestLabel, TestPaletteDarkBrand

### Community 168 - ".from_icon"
Cohesion: 0.08
Nodes (9): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, _notice() (+1 more)

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 175 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 176 - "__main__.py"
Cohesion: 0.05
Nodes (25): without_images(), write_components(), write_foundations(), _build(), _check_fonts(), _config(), _home(), main() (+17 more)

### Community 178 - "scrolling.py"
Cohesion: 0.28
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 179 - "DSBarChartItem"
Cohesion: 0.17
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

### Community 231 - "test_table.py"
Cohesion: 0.07
Nodes (10): columns(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTableIdentifier, TestTablePalette (+2 more)

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1543 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **120 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `pyqt6_qtcore`, `DSDialog`, `.from_accent`, `ink_bounds`, `TestPaletteable`, `.__init__`, `tokens/__init__.py`, `DSBarChart`, `make_avatar`, `foundation_pages.py`, `TestCheckbox`, `DSSectionHeader`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSDetailRow`, `DSOption`, `DSInputType`, `make`, `with_alpha`, `DSDialogAction`, `.palette`, `DSAreaInput`, `make`, `DSBadgeSize`, `TestInputBase`, `DSCircle`, `DSInputGroup`, `.__init__`, `DSNotice`, `_DSTableModel`, `TestPaletteDefaults`, `DSLabel`, `DSLoading`, `.__init__`, `make`, `label_of`, `make_notice`, `DSStatusBar`, `.__init__`, `DSEmptyState`, `buttons/__init__.py`, `.__init__`, `DSDateInput`, `.__init__`, `test_story_code.py`, `_DSSegmentButton`, `test_palette_role.py`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `_DSInputFrame`, `DSBadge`, `Hashable`, `test_table.py`, `TestStatusType`, `components/__init__.py`, `test_tabs.py`, `DSAvatar`, `render`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 67 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 67 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSButton` connect `DSButton` to `pyqt6_qtcore`, `DSButtonBase`, `DSDialog`, `test_package.py`, `tokens/__init__.py`, `DSLoadingHandler`, `DSImage`, `DSSectionHeader`, `DSPalette`, `DSInputGroup`, `DSStory`, `.test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor`, `test_input_group.py`, `DSEmptyState`, `buttons/__init__.py`, `DSTable`, `make_empty`, `components/__init__.py`, `TestInputGroupSubmit`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Should `pyqt6_qtcore` be split into smaller, more focused modules?**
  _Cohesion score 0.04008667388949079 - nodes in this community are weakly interconnected._
- **Why does `DSSelectable` connect `DSSelectable` to `pyqt6_qtcore`, `DSSegmented`, `test_selectable.py`, `DSCheckbox`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._