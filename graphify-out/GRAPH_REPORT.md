# Graph Report - MC-DesignSystem  (2026-12-17)

## Corpus Check
- 288 files · ~100,142 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4569 nodes · 10043 edges · 206 communities (122 shown, 84 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 819 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8492b17a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- components/charts/bar_chart.py
- release-type
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- dataclasses
- make
- DSDialog
- policies
- pipeline
- Como contribuir
- DSTextInput
- _DSTableView
- TestButtonPainting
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
- _DSTableSizing
- ComponentPages
- write_wiki
- TestSelectInputSearch
- DSImage
- TestCheckbox
- DSStatusType
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- DSOption
- TestDSProgressBar
- DSDialogAction
- .from_icon
- TestMaskHandler
- DSSelectable
- bump
- _DSTableCells
- test_base.py
- DSPalette
- DSStatCard
- DSAreaInput
- make
- DSAvatar
- _DSCapCenteredLabel
- TestInputBase
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- test_detail_list.py
- make_group
- DSLabel
- TestTableIdentifier
- _DSBand
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- _DSLoopAnimation
- DSStatusBar
- DSDetailList
- qss_color
- DSHoverable
- test_fonts.py
- DSDialogModel
- components/inputs/input_group.py
- make_profile
- TestIdentifiable
- SignalRecorderMock
- test_bar_chart.py
- DSDateInput
- DSSidebar
- frames
- test_selectable.py
- api.py
- Components available
- DSTable
- _DSSegmentButton
- TestHoverable
- make
- make_empty
- .from_pixmap
- dialogs/types.py
- _DSSearchDelegate
- DSBarChartItem
- _DSSegmentLayout
- DSBadge
- _DSShadowBackdrop
- make_rows
- test_progress_bar.py
- story_code.py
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
- motion/__init__.py
- make_avatar
- DSNavItem
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- test_table.py
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_package.py
- TestSidebarSelection
- recheck
- on_modal
- mocks/__init__.py
- DSButtonBase
- components/feedback/empty_state.py
- TestInputGroupAlignment
- pytest
- DSDigitSpec
- DSButtonState
- TestTableWidgetFactory
- DSContainer
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- TestTableColumns
- .__init__
- test_palette_role.py
- TestDSBarChartIdentifier
- TestSlideAnimation
- TestDSProgressBarIdentifier
- steps
- DSIconLabel
- _DSWidgetSlot
- make
- TestSegmentedIndicator
- _shadows.py
- TestBlinkAnimation
- conftest.py
- DSDetailRow
- DSInputType
- make
- TestSidebarHeader
- MC Design System
- masks/types.py
- TestShimmerAnimation
- test_colors.py
- _DSTableModel
- make
- test_sidebar.py
- with_alpha
- .__init__
- test_icon_size.py
- helpers/__init__.py
- _DSDateEdit
- TestDSDetailListIdentifier
- release.yml
- site
- ds_paint_bar
- components/containers/container.py
- _DSInputFrame
- TestSidebarItems
- _DSRowDelegate
- ds_style_selector
- TestTableDecoration
- publish
- test_size_mode.py
- is_running
- card_paint.py
- _build
- permissions
- DSTypographyToken
- test_image.py
- environment
- DSTableBadge
- env
- TestSegmentedRequiredSelection
- pyqt6_qtwidgets

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 181 edges
2. `DSButton` - 74 edges
3. `DSImage` - 70 edges
4. `DSSelectInput` - 62 edges
5. `qss_color()` - 61 edges
6. `DSTableColumn` - 55 edges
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

## Communities (206 total, 84 thin omitted)

### Community 1 - "components/charts/bar_chart.py"
Cohesion: 0.06
Nodes (6): _check_mode(), DSBarChart, _DSBarChartGeometry, DSBarChartStyle, DSPaletteRole, DSTextStyle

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
Cohesion: 0.11
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "dataclasses"
Cohesion: 0.04
Nodes (29): slug(), without_images(), write_components(), ComponentDoc, parse(), _colors(), _swatches(), _type_sample() (+21 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (6): DSDialog, build(), TestDialogIdentifier, _form(), _form_error(), _submit()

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

### Community 14 - "TestButtonPainting"
Cohesion: 0.14
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (9): DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSTypographyTokens, send_enter(), send_leave(), TestScrollBarHover (+1 more)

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
Cohesion: 0.05
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 27 - "write_wiki"
Cohesion: 0.06
Nodes (18): _build(), unfinished(), _wiki(), clone(), pages(), write_wiki(), builds(), use() (+10 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.07
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSStatusType"
Cohesion: 0.11
Nodes (3): _status_icon(), DSStatusType, _bar()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "DSOption"
Cohesion: 0.09
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "DSDialogAction"
Cohesion: 0.16
Nodes (6): DSDialogAction, make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - ".from_icon"
Cohesion: 0.09
Nodes (6): TestNoticeBackground, TestNoticeIdentifier, TestImageBuild, TestImageResolved, _button_row(), _warning()

### Community 41 - "TestMaskHandler"
Cohesion: 0.13
Nodes (7): cursor(), key(), make(), build(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "test_base.py"
Cohesion: 0.14
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 46 - "DSPalette"
Cohesion: 0.08
Nodes (8): ds_scrollbar_style(), _orientation_style(), DSPalette, TestScrollBarInComponents, TestScrollBarStyle, _list(), TestPaletteDefaults, TestPaletteDerived

### Community 47 - "DSStatCard"
Cohesion: 0.09
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (12): _check_mode(), _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput (+4 more)

### Community 49 - "make"
Cohesion: 0.06
Nodes (7): make(), TestBadge, TestBadgeBorder, make_notice(), TestNotice, TestNoticeTrailing, TestPaletteFromAccent

### Community 50 - "DSAvatar"
Cohesion: 0.06
Nodes (4): DSAvatar, DSAvatarProfile, TestAvatarProfileIdentifier, TestAvatarIdentifier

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
Nodes (11): _story(), _stories_of(), _freeze(), _freeze_shimmer(), _focus_editor(), logo_image(), focus(), DSMotionStory (+3 more)

### Community 57 - "DSNotice"
Cohesion: 0.12
Nodes (3): DSNotice, build(), _notice()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "make_group"
Cohesion: 0.14
Nodes (7): group(), make_group(), build(), parts(), submit_group(), TestInputGroupButtonWidth, TestInputGroupLayout

### Community 61 - "DSLabel"
Cohesion: 0.07
Nodes (7): DSSectionHeader, DSLabel, TestSectionHeader, TestSectionHeaderIdentifier, TestLabelIdentifier, _container(), _header()

### Community 64 - "make"
Cohesion: 0.20
Nodes (3): make(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.09
Nodes (8): pytest_configure(), _png(), repo(), report(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (3): DSStatusBar, build(), TestStatusBarIdentifier

### Community 71 - "qss_color"
Cohesion: 0.09
Nodes (8): DSEmptyState, _style_for(), DSImageLabel, _calendar_qss(), qss_color(), TestEmptyStateIdentifier, TestImageLabel, _empty_state()

### Community 73 - "test_fonts.py"
Cohesion: 0.10
Nodes (7): read_asset(), load_fonts(), _fonts(), TestReadAsset, _rewarm_icon_font(), TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.12
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 75 - "components/inputs/input_group.py"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 78 - "TestIdentifiable"
Cohesion: 0.11
Nodes (6): build(), make(), build(), named(), TestIdentifiable, IdentifiableHostMock

### Community 79 - "SignalRecorderMock"
Cohesion: 0.14
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 80 - "test_bar_chart.py"
Cohesion: 0.22
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "frames"
Cohesion: 0.06
Nodes (14): _Clock, frames(), record(), story_code(), _changed(), _story(), TestMotion, _draw() (+6 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "Components available"
Cohesion: 0.06
Nodes (16): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage (+8 more)

### Community 87 - "DSTable"
Cohesion: 0.06
Nodes (10): DSTable, big_table(), _actions_cell(), _column_highlight(), _column_style(), _columns(), _hover_second_row(), _row_highlight() (+2 more)

### Community 91 - "TestHoverable"
Cohesion: 0.11
Nodes (5): enter(), host(), leave(), TestHoverable, HoverableHostSpy

### Community 92 - "make"
Cohesion: 0.18
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_pixmap"
Cohesion: 0.10
Nodes (5): load(), TestImageBlank, TestImagePadded, TestImageSized, TestImageSources

### Community 97 - "DSBarChartItem"
Cohesion: 0.07
Nodes (5): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 99 - "DSBadge"
Cohesion: 0.08
Nodes (4): DSBadge, DSBadgeSize, build(), TestBadgeIdentifier

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "test_progress_bar.py"
Cohesion: 0.10
Nodes (7): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarShimmer, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (5): DSButton, build(), TestButtonIdentifier, TestEmptyStateActionsIdentifier, _button()

### Community 106 - "MethodSpy"
Cohesion: 0.14
Nodes (5): TestImageable, palette_case(), make(), TestPaletteable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "components/tables/table.py"
Cohesion: 0.07
Nodes (15): as_badge(), band_style(), cell_text(), column_style(), header_font(), header_height(), line_height(), pad_left() (+7 more)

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
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.10
Nodes (8): DSTableColumn, columns(), make(), build(), TestTableColumnStyle, TestTableWidgetCells, _TextMarginStyle, SizedWidgetStub

### Community 125 - "test_table.py"
Cohesion: 0.10
Nodes (9): table(), TestTablePalette, _hover_month(), _hover_last(), hover(), _drag(), _point_at(), _press() (+1 more)

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "mocks/__init__.py"
Cohesion: 0.11
Nodes (9): ReadAssetSpy, CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target(), positions(), slide() (+1 more)

### Community 135 - "components/feedback/empty_state.py"
Cohesion: 0.06
Nodes (9): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSIcon (+1 more)

### Community 136 - "TestInputGroupAlignment"
Cohesion: 0.39
Nodes (3): field_box_top(), TestInputGroupAlignment, top_of()

### Community 137 - "pytest"
Cohesion: 0.05
Nodes (7): with_imports(), TestDSDialogActionRole, image_widget(), TestCellKind, TestWithImports, _run(), TestMaskable

### Community 141 - "DSContainer"
Cohesion: 0.09
Nodes (5): DSContainer, color_at(), TestContainer, TestContainerIdentifier, TestContainerShadow

### Community 152 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 153 - "DSIconLabel"
Cohesion: 0.16
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.12
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 156 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 163 - "conftest.py"
Cohesion: 0.06
Nodes (13): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), _public_widgets() (+5 more)

### Community 166 - "make"
Cohesion: 0.13
Nodes (5): make(), build(), TestLabel, _label(), TestPaletteDarkBrand

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 175 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 176 - "_DSTableModel"
Cohesion: 0.10
Nodes (3): _DSTableModel, DSTableRow, TestTableHighlight

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 186 - "with_alpha"
Cohesion: 0.09
Nodes (4): DSColorTokens, _DSPalette, with_alpha(), _token()

### Community 190 - "helpers/__init__.py"
Cohesion: 0.05
Nodes (9): DSPaletteable, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart, DSLabelStyle (+1 more)

### Community 198 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 199 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 200 - "ds_paint_bar"
Cohesion: 0.16
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 209 - "ds_style_selector"
Cohesion: 0.14
Nodes (5): _make_divider(), _style_divider(), ds_set_style_role(), ds_style_selector(), DSStyleRole

### Community 213 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 216 - "card_paint.py"
Cohesion: 0.18
Nodes (4): ds_card_mask(), ds_paint_card(), _mask(), _paint_border()

### Community 218 - "_build"
Cohesion: 0.50
Nodes (5): _accent_palette(), _build(), build(), _build_constrained(), build()

### Community 219 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 222 - "test_image.py"
Cohesion: 0.17
Nodes (6): png_path(), search(), source(), TestImageCache, TestImageTinted, ink()

### Community 229 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 231 - "DSTableBadge"
Cohesion: 0.12
Nodes (5): DSTableBadge, rows(), TestTableContent, TestTableHeight, TestTableHover

### Community 234 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1506 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **84 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `components/charts/bar_chart.py`, `dataclasses`, `components/feedback/empty_state.py`, `DSDialog`, `_DSTableView`, `TestButtonPainting`, `DSContainer`, `.__init__`, `tokens/__init__.py`, `test_palette_role.py`, `make`, `TestCheckbox`, `DSStatusType`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSOption`, `DSInputType`, `make`, `DSDialogAction`, `DSStatCard`, `DSAreaInput`, `_DSTableModel`, `DSAvatar`, `make`, `TestInputBase`, `DSCircle`, `DSInputGroup`, `DSNotice`, `Hashable`, `with_alpha`, `.__init__`, `DSLabel`, `helpers/__init__.py`, `_DSBand`, `DSStatusBar`, `DSDetailList`, `qss_color`, `DSHoverable`, `components/containers/container.py`, `components/inputs/input_group.py`, `_DSInputFrame`, `.__init__`, `_DSRowDelegate`, `ds_style_selector`, `DSDateInput`, `DSSidebar`, `frames`, `Components available`, `DSTable`, `_DSSegmentButton`, `DSTypographyToken`, `make`, `dialogs/types.py`, `_DSSearchDelegate`, `DSBadge`, `test_progress_bar.py`, `TestStatusType`, `MethodSpy`, `components/tables/table.py`, `test_tabs.py`, `motion/__init__.py`, `make_avatar`, `test_table.py`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 67 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 67 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.1225296442687747 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `DSOption`, `SignalRecorderMock`, `ds_style_selector`, `Components available`, `components/__init__.py`, `Hashable`, `helpers/__init__.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `components/charts/bar_chart.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05851063829787234 - nodes in this community are weakly interconnected._