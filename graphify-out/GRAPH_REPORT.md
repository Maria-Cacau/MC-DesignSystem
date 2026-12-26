# Graph Report - MC-DesignSystem  (2026-12-26)

## Corpus Check
- 289 files · ~100,885 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4576 nodes · 10053 edges · 234 communities (126 shown, 108 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 776 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `68cf8d17`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- pyqt6_qtcore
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
- MC-DesignSystem
- test_button.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- _Writer
- wiki-sync
- make
- DSLoadingHandler
- DSOption
- DSSelectInput
- dialogs/types.py
- re
- wiki.py
- TestSelectInputSearch
- DSImage
- TestCheckbox
- ds_style_selector
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- TestSelectInputOptions
- test_progress_bar.py
- make_dialog
- TestMaskHandler
- DSSelectable
- bump
- DSStatusType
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
- components/__init__.py
- DSNotice
- render
- test_input_group.py
- DSLabel
- .blank
- .from_icon
- make
- TestInputMask
- SnapshotReport
- standardize
- test_build.py
- DSStatusBar
- DSDetailList
- components/feedback/empty_state.py
- DSHoverable
- read_asset
- DSDialogModel
- buttons/__init__.py
- make_profile
- DSContainer
- TestIdentifiable
- mocks/__init__.py
- render
- DSDateInput
- test_story_code.py
- test_selectable.py
- api.py
- DSScrollArea
- DSTable
- _DSSegmentButton
- TestTableWidgetFactory
- TestHoverable
- make
- make_empty
- .from_pixmap
- _DSCheckboxItem
- DSBarChart
- _DSSegmentLayout
- DSBadge
- _fonts.py
- test_bar_chart.py
- TestSnapshotCoverage
- story_code.py
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- _DSTableModel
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
- DSSidebar
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- render
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- SignalRecorderMock
- TestSidebarSelection
- recheck
- .message
- CallbackRecorderMock
- DSButtonBase
- DSIdentifiable
- painted_columns
- parse
- DSDigitSpec
- test_package.py
- test_dialog.py
- _DSLoopAnimation
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- TestPaletteable
- .__init__
- _DSShadowBackdrop
- make_avatar
- TestSlideAnimation
- _Clock
- buttons/base.py
- DSIconLabel
- test_widget_slot.py
- test_scroll_bar.py
- steps
- .initials
- TestSegmentedIndicator
- DSLabelStyle
- content_bounds
- TestBlinkAnimation
- pytest
- DSDetailRow
- DSInputType
- make
- TestSidebarHeader
- test_image.py
- make
- MC Design System
- test_api.py
- test_input_mask.py
- TestTableHighlight
- TestShimmerAnimation
- test_colors.py
- foundation_pages.py
- scrolling.py
- members
- test_status_bar.py
- release.yml
- site
- test_sidebar.py
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- load_fonts
- test_icon_size.py
- publish
- _DSRowDelegate
- TestContainer
- permissions
- TestDSDetailListIdentifier
- test_stat_card.py
- charts.py
- environment
- env
- TestSidebarItems
- _DSWidgetSlot
- TestTableDecoration
- test_size_mode.py
- is_running
- TestContainerIdentifier
- TestSegmentedRequiredSelection
- _build
- _button_row
- ds_paint_bar
- HoverableHostSpy
- test_table.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 180 edges
2. `DSButton` - 73 edges
3. `DSImage` - 69 edges
4. `qss_color()` - 69 edges
5. `DSSelectInput` - 61 edges
6. `DSTableColumn` - 54 edges
7. `DSIdentifiable` - 54 edges
8. `DSPaletteable` - 52 edges
9. `DSDialog` - 51 edges
10. `DSSegmented` - 51 edges

## Surprising Connections (you probably didn't know these)
- `Site de documentação` --references--> `DSMotionStory`  [INFERRED]
  CONTRIBUTING.md → tests/support/story.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py
- `_colors()` --calls--> `DSPalette`  [INFERRED]
  docs_site/foundation_pages.py → src/mc_designsystem/tokens/_palette.py

## Import Cycles
- None detected.

## Communities (234 total, 108 thin omitted)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.17
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "on_modal"
Cohesion: 0.12
Nodes (7): click(), form(), TestDSDialogGrowingContent, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock, on_modal()

### Community 6 - "component_pages.py"
Cohesion: 0.06
Nodes (19): slug(), without_images(), write_components(), write_foundations(), _check_fonts(), _config(), _home(), main() (+11 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (11): DSDialog, DSDialogAction, build(), TestDialogIdentifier, TestDSDialogAction, _confirm(), _form(), _form_error() (+3 more)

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
Cohesion: 0.07
Nodes (9): DSTextInput, TestTextInputIdentifier, build(), _disabled(), _error(), _filled(), _focus_editor(), _input() (+1 more)

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "test_button.py"
Cohesion: 0.14
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (11): DSColorTokens, _DSPalette, with_alpha(), DSIconStyle, DSLayoutTokens, _token(), DSShadowConfig, DSShadows (+3 more)

### Community 19 - "_Writer"
Cohesion: 0.06
Nodes (21): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+13 more)

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.18
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 22 - "DSLoadingHandler"
Cohesion: 0.06
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 23 - "DSOption"
Cohesion: 0.08
Nodes (7): DSCheckbox, DSOption, TestCheckboxIdentifier, TestOption, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.05
Nodes (6): _DSCompleter, DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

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

### Community 31 - "ds_style_selector"
Cohesion: 0.11
Nodes (5): _make_divider(), _style_divider(), ds_set_style_role(), ds_style_selector(), DSStyleRole

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "TestSelectInputOptions"
Cohesion: 0.11
Nodes (3): make(), build(), TestSelectInputOptions

### Community 38 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarIdentifier, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.18
Nodes (3): make_dialog(), TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 41 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "_DSTableSizing"
Cohesion: 0.12
Nodes (6): header_font(), header_height(), line_height(), row_height(), wrapped_height(), _DSTableSizing

### Community 46 - "DSPalette"
Cohesion: 0.05
Nodes (15): _calendar_qss(), _DSSearchDelegate, ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), _DSHeader, _view_qss(), qss_color() (+7 more)

### Community 48 - "DSAreaInput"
Cohesion: 0.05
Nodes (14): _check_mode(), _DSAreaEdit, DSAreaInput, _check_mode(), DSSizeMode, field_height(), host(), make() (+6 more)

### Community 49 - "make"
Cohesion: 0.06
Nodes (7): make(), TestBadge, TestBadgeBorder, make_notice(), TestNotice, TestNoticeTrailing, TestPaletteFromAccent

### Community 50 - "DSAvatarProfile"
Cohesion: 0.13
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "TestInputBase"
Cohesion: 0.17
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.10
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.07
Nodes (4): DSInputGroup, build(), TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.05
Nodes (18): ComponentPages, _file(), _story(), _stories_of(), _freeze(), _freeze_shimmer(), _hover_month(), _hover_last() (+10 more)

### Community 57 - "DSNotice"
Cohesion: 0.11
Nodes (3): DSNotice, build(), _notice()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.12
Nodes (9): field_box_top(), group(), make_group(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth, TestInputGroupLayout (+1 more)

### Community 61 - "DSLabel"
Cohesion: 0.07
Nodes (6): DSSectionHeader, DSLabel, TestSectionHeader, TestSectionHeaderIdentifier, TestLabelIdentifier, _header()

### Community 62 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 63 - ".from_icon"
Cohesion: 0.15
Nodes (4): DSImageLabel, TestNoticeIdentifier, TestImageLabel, TestImageResolved

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.11
Nodes (6): pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "standardize"
Cohesion: 0.10
Nodes (19): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+11 more)

### Community 68 - "test_build.py"
Cohesion: 0.12
Nodes (10): _build(), unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts (+2 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "components/feedback/empty_state.py"
Cohesion: 0.07
Nodes (5): DSContainerStyle, DSEmptyState, _style_for(), build(), _empty_state()

### Community 73 - "read_asset"
Cohesion: 0.13
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel

### Community 75 - "buttons/__init__.py"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 78 - "TestIdentifiable"
Cohesion: 0.15
Nodes (4): build(), make(), named(), TestIdentifiable

### Community 79 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 80 - "render"
Cohesion: 0.22
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.06
Nodes (10): _DSDateEdit, DSDateInput, _to_qdate(), make(), build(), TestDateInput, TestDateInputIdentifier, _date_input() (+2 more)

### Community 83 - "test_story_code.py"
Cohesion: 0.07
Nodes (13): frames(), record(), story_code(), _changed(), _story(), TestMotion, _draw(), _run() (+5 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.18
Nodes (12): _arguments(), _code(), _description(), _is_support_type(), _lineage(), parameters(), signals(), support_type() (+4 more)

### Community 86 - "DSScrollArea"
Cohesion: 0.21
Nodes (3): DSScrollArea, TestScrollAreaBuild, _scroll_area()

### Community 87 - "DSTable"
Cohesion: 0.06
Nodes (7): DSTable, big_table(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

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
Cohesion: 0.12
Nodes (5): make_empty(), TestEmptyState, TestEmptyStateActions, TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier

### Community 97 - "DSBarChart"
Cohesion: 0.05
Nodes (8): _check_mode(), DSBarChart, _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, DSBarChartStyle, TestDSBarChartItem, TestDSBarChartStyle

### Community 99 - "DSBadge"
Cohesion: 0.10
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "_fonts.py"
Cohesion: 0.14
Nodes (4): DSFontFamily, DSFontFamilyToken, DSTypographyToken, DSTypographyTokens

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 103 - "story_code.py"
Cohesion: 0.12
Nodes (3): Page, _items(), TestComponentDocs

### Community 105 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "_DSTableModel"
Cohesion: 0.05
Nodes (5): _DSBand, _DSSlot, _DSLazyCells, _DSTableModel, _DSTableView

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "components/tables/table.py"
Cohesion: 0.06
Nodes (13): _DSTableCells, as_badge(), band_style(), cell_text(), column_key(), column_style(), pad_left(), text_color() (+5 more)

### Community 112 - "test_segmented.py"
Cohesion: 0.23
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

### Community 120 - "DSSidebar"
Cohesion: 0.19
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

### Community 129 - "SignalRecorderMock"
Cohesion: 0.20
Nodes (9): activate_first(), emitted(), picked(), search_host(), searching(), select(), shown(), type_() (+1 more)

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.16
Nodes (7): CallbackRecorderMock, alphas(), blink(), target(), positions(), shimmer(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "DSIdentifiable"
Cohesion: 0.07
Nodes (9): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart, build(), TestIdentifierKeySegment (+1 more)

### Community 136 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 137 - "parse"
Cohesion: 0.12
Nodes (5): ComponentDoc, parse(), with_imports(), TestParse, TestWithImports

### Community 139 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 140 - "test_dialog.py"
Cohesion: 0.15
Nodes (5): build(), form_with(), TestDSDialogActionPalette, TestDSDialogTestSupport, TestDSDialogWidth

### Community 141 - "_DSLoopAnimation"
Cohesion: 0.07
Nodes (4): DSBlinkAnimation, _DSLoopAnimation, DSShimmerAnimation, DSSlideAnimation

### Community 144 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

### Community 152 - "buttons/base.py"
Cohesion: 0.07
Nodes (9): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSIcon (+1 more)

### Community 153 - "DSIconLabel"
Cohesion: 0.21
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

### Community 159 - "DSLabelStyle"
Cohesion: 0.12
Nodes (4): _DSBarChartGeometry, DSPaletteRole, DSLabelStyle, DSTextStyle

### Community 161 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 163 - "pytest"
Cohesion: 0.04
Nodes (18): TestDSDialogActionRole, image_widget(), TestCellKind, add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport() (+10 more)

### Community 166 - "make"
Cohesion: 0.13
Nodes (5): make(), build(), TestLabel, _label(), TestPaletteDarkBrand

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 171 - "test_api.py"
Cohesion: 0.27
Nodes (3): _row(), TestParameters, TestSupportTypes

### Community 176 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 178 - "scrolling.py"
Cohesion: 0.28
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 179 - "members"
Cohesion: 0.32
Nodes (4): Members, members(), _signal_value(), TestMembers

### Community 181 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 182 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 185 - "test_sidebar.py"
Cohesion: 0.22
Nodes (6): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette

### Community 188 - "load_fonts"
Cohesion: 0.39
Nodes (3): load_fonts(), _fonts(), TestLoadFonts

### Community 190 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 194 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 205 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 218 - "_build"
Cohesion: 0.50
Nodes (5): _accent_palette(), _build(), build(), _build_constrained(), build()

### Community 231 - "test_table.py"
Cohesion: 0.08
Nodes (8): columns(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTablePalette, _TextMarginStyle

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1504 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **108 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `pyqt6_qtcore`, `DSIdentifiable`, `DSDialog`, `test_dialog.py`, `_DSLoopAnimation`, `test_button.py`, `TestPaletteable`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `DSOption`, `buttons/base.py`, `dialogs/types.py`, `TestCheckbox`, `ds_style_selector`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSInputType`, `make`, `make_dialog`, `.color`, `DSStatusType`, `_DSTableSizing`, `foundation_pages.py`, `DSAreaInput`, `make`, `DSBadgeSize`, `TestInputBase`, `DSCircle`, `DSNotice`, `Hashable`, `DSLabel`, `_DSRowDelegate`, `TestContainer`, `DSDetailList`, `components/feedback/empty_state.py`, `buttons/__init__.py`, `DSDateInput`, `.add_group`, `test_story_code.py`, `DSScrollArea`, `_DSSegmentButton`, `make`, `_DSCheckboxItem`, `DSBarChart`, `DSBadge`, `_fonts.py`, `test_table.py`, `TestStatusType`, `_DSTableModel`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`, `DSTableColumn`, `render`?**
  _High betweenness centrality (0.093) - this node is a cross-community bridge._
- **Are the 64 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 64 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.0855614973262032 - nodes in this community are weakly interconnected._
- **Why does `DSButton` connect `DSButton` to `DSInputBase`, `pyqt6_qtcore`, `DSButtonBase`, `DSDialog`, `test_package.py`, `DSLoadingHandler`, `buttons/base.py`, `DSImage`, `DSInputGroup`, `components/__init__.py`, `.test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor`, `test_input_group.py`, `DSLabel`, `components/feedback/empty_state.py`, `buttons/__init__.py`, `_build`, `_button_row`, `make_empty`, `TestInputGroupSubmit`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 29 inferred relationships involving `DSButton` (e.g. with `DSButtonState` and `DSButtonVisualState`) actually correct?**
  _`DSButton` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Should `pyqt6_qtcore` be split into smaller, more focused modules?**
  _Cohesion score 0.052192982456140354 - nodes in this community are weakly interconnected._