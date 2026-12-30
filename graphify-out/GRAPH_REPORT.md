# Graph Report - MC-DesignSystem  (2026-12-17)

## Corpus Check
- 296 files · ~101,556 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4649 nodes · 10199 edges · 252 communities (126 shown, 126 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 818 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `07c0c2b5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- DSBarChart
- release-type
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- __main__.py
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
- Components available
- _Writer
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- _DSTableSizing
- ComponentPages
- test_build.py
- TestSelectInputSearch
- DSImage
- TestCheckbox
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- DSOption
- TestDSProgressBarShimmer
- make_dialog
- .from_icon
- TestMaskHandler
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
- TestInputBase
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- test_detail_list.py
- test_input_group.py
- DSLabel
- ds_part_name
- DSPaletteRole
- make
- TestInputMask
- TestSnapshotReport
- code-standardize.yml
- _DSLoopAnimation
- DSStatusType
- DSDetailList
- DSEmptyState
- DSHoverable
- read_asset
- DSDialogModel
- DSButtonType
- make_profile
- DSContainer
- TestIdentifiable
- SignalRecorderMock
- test_bar_chart.py
- DSDateInput
- DSSidebar
- frames
- test_selectable.py
- api.py
- DSScrollArea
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
- re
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
- DSSlideAnimation
- make_avatar
- DSNavItem
- TestInputGroupSubmit
- DSTableColumn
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
- LoadingHandlerSpy
- parse
- DSDigitSpec
- make_notice
- TestTableWidgetFactory
- TestContainer
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- DSAvatar
- .__init__
- _DSCheckboxItem
- TestDSBarChartIdentifier
- TestSlideAnimation
- TestDSProgressBarIdentifier
- steps
- DSIconLabel
- _DSWidgetSlot
- DSSectionHeader
- make
- DSRoundable
- TestSegmentedIndicator
- make
- snapshot_report.py
- TestBlinkAnimation
- TestSnapshotCoverage
- DSDetailRow
- DSInputType
- make
- TestSidebarHeader
- ds_apply_part_name
- _DSBarChartCanvas
- MC Design System
- masks/types.py
- SnapshotReport
- TestShimmerAnimation
- test_colors.py
- _DSTableModel
- select_story_ids
- foundation_pages.py
- make
- DSBlinkAnimation
- ds_paint_box
- TestContainerShadow
- .dark_brand
- test_sidebar.py
- .from_accent
- HoverableHostSpy
- .__init__
- test_icon_size.py
- pyqt6_qtcore
- Spy
- load_fonts
- IdentifiableHostMock
- _DSDateEdit
- TestDSDetailListIdentifier
- release.yml
- site
- ds_paint_bar
- components/containers/container.py
- _DSInputFrame
- ds_card_mask
- TestSidebarItems
- _DSRowDelegate
- TestTableHighlight
- _DSAreaEdit
- TestTableDecoration
- publish
- test_size_mode.py
- test_scroll_bar.py
- ds_paint_card
- fixture
- _build
- permissions
- components/badges/badge.py
- TestSelectableOnWidgets
- test_image.py
- TestDSBarChartStyle
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- TestCorner
- environment
- _DSPalette
- TestBadgeIdentifier
- TestDSDialogActionRole
- env
- TestCellKind
- TestMaskable
- _button_row
- TestTextStyle
- _list
- TestSegmentedRequiredSelection
- test_identifiable.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 183 edges
2. `DSButton` - 74 edges
3. `DSImage` - 70 edges
4. `DSSelectInput` - 62 edges
5. `DSTableColumn` - 55 edges
6. `DSIdentifiable` - 54 edges
7. `DSContainer` - 52 edges
8. `DSDialog` - 52 edges
9. `DSPaletteable` - 52 edges
10. `DSSegmented` - 52 edges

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

## Communities (252 total, 126 thin omitted)

### Community 1 - "DSBarChart"
Cohesion: 0.08
Nodes (3): DSBarChart, _DSBarChartGeometry, DSBarChartStyle

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.09
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.11
Nodes (11): click(), form(), build(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog() (+3 more)

### Community 6 - "__main__.py"
Cohesion: 0.13
Nodes (9): write_foundations(), _check_fonts(), _config(), _home(), main(), TestFonts, TestBuild, font_report() (+1 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (10): DSDialog, DSDialogAction, TestDialogIdentifier, TestDSDialogAction, _confirm(), _form(), _form_error(), _notice() (+2 more)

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
Cohesion: 0.15
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "Components available"
Cohesion: 0.11
Nodes (12): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage (+4 more)

### Community 19 - "_Writer"
Cohesion: 0.06
Nodes (21): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+13 more)

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.15
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 23 - "DSCheckbox"
Cohesion: 0.14
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.05
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "ComponentPages"
Cohesion: 0.12
Nodes (4): ComponentPages, _file(), ComponentDoc, TestComponentPages

### Community 27 - "test_build.py"
Cohesion: 0.13
Nodes (10): _build(), unfinished(), _wiki(), builds(), use(), folders(), TestBuild, empty_page() (+2 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.09
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "DSOption"
Cohesion: 0.08
Nodes (4): DSOption, TestCheckboxIdentifier, TestSelectInputOptions, TestOption

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 39 - "make_dialog"
Cohesion: 0.12
Nodes (5): make_dialog(), build(), TestDSDialogConfirm, TestDSDialogContentAndActions, on_modal()

### Community 40 - ".from_icon"
Cohesion: 0.16
Nodes (4): DSImageLabel, TestImageLabel, TestImageResolved, _notice()

### Community 41 - "TestMaskHandler"
Cohesion: 0.13
Nodes (7): cursor(), key(), make(), build(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "mocks/__init__.py"
Cohesion: 0.14
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 46 - "DSPalette"
Cohesion: 0.07
Nodes (10): ds_scrollbar_style(), DSPalette, TestScrollBarInComponents, TestScrollBarStyle, palette_case(), make(), TestPaletteable, TestPaletteRole (+2 more)

### Community 47 - "DSStatCard"
Cohesion: 0.12
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.07
Nodes (10): _check_mode(), _check_mode(), DSAreaInput, _check_mode(), DSSizeMode, build(), TestAreaInputIdentifier, _area() (+2 more)

### Community 49 - "make"
Cohesion: 0.07
Nodes (7): background(), border_color(), dot_color(), make(), rendered(), TestBadge, TestBadgeBorder

### Community 50 - "DSAvatarProfile"
Cohesion: 0.09
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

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
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.03
Nodes (29): slug(), without_images(), write_components(), record(), pytest_collection_modifyitems(), pytest_runtest_makereport(), site(), TestCatalog (+21 more)

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (3): DSNotice, build(), TestNoticeIdentifier

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 62 - "ds_part_name"
Cohesion: 0.12
Nodes (4): ds_key_segment(), ds_part_name(), ds_unique_segments(), TestIdentifierKeySegment

### Community 63 - "DSPaletteRole"
Cohesion: 0.10
Nodes (4): _DSBand, _DSSlot, DSPaletteRole, DSTextStyle

### Community 64 - "make"
Cohesion: 0.21
Nodes (3): make(), TestTextInput, typed()

### Community 66 - "TestSnapshotReport"
Cohesion: 0.22
Nodes (3): _png(), TestSnapshotReport, _relative()

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusType"
Cohesion: 0.06
Nodes (6): _status_icon(), DSStatusBar, DSStatusType, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.08
Nodes (6): DSEmptyState, _style_for(), build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "read_asset"
Cohesion: 0.14
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "DSContainer"
Cohesion: 0.12
Nodes (3): DSContainer, TestContainerIdentifier, _container()

### Community 79 - "SignalRecorderMock"
Cohesion: 0.12
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 80 - "test_bar_chart.py"
Cohesion: 0.19
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "frames"
Cohesion: 0.07
Nodes (13): _Clock, frames(), story_code(), _changed(), _story(), TestMotion, _draw(), _story() (+5 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "DSScrollArea"
Cohesion: 0.17
Nodes (4): DSScrollArea, TestScrollAreaBuild, TestScrollAreaPalette, _scroll_area()

### Community 87 - "DSTable"
Cohesion: 0.04
Nodes (11): DSTable, big_table(), TestTableIdentifier, _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight() (+3 more)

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
Cohesion: 0.11
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 97 - "DSBarChartItem"
Cohesion: 0.15
Nodes (3): _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 105 - "DSButton"
Cohesion: 0.09
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "components/tables/table.py"
Cohesion: 0.08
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
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 119 - "make_avatar"
Cohesion: 0.19
Nodes (4): initials_from_name(), make_avatar(), TestAvatar, TestInitialsFromName

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.06
Nodes (15): DSTableColumn, columns(), make(), build(), rows(), table(), TestTableColumns, TestTableColumnStyle (+7 more)

### Community 125 - "scrolling.py"
Cohesion: 0.32
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_package.py"
Cohesion: 0.15
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.21
Nodes (4): CallbackRecorderMock, alphas(), blink(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.10
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (19): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSColorTokens (+11 more)

### Community 136 - "LoadingHandlerSpy"
Cohesion: 0.12
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 137 - "parse"
Cohesion: 0.13
Nodes (4): parse(), with_imports(), TestParse, TestWithImports

### Community 139 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 144 - "DSAvatar"
Cohesion: 0.13
Nodes (3): DSAvatar, build(), TestAvatarIdentifier

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

### Community 152 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 153 - "DSIconLabel"
Cohesion: 0.10
Nodes (6): DSIconLabel, TestIconLabel, TestIconLabelIdentifier, _icon_font_warmed(), warm_up_icon_font(), _rewarm_icon_font()

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "DSSectionHeader"
Cohesion: 0.15
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 156 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 159 - "make"
Cohesion: 0.28
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 161 - "snapshot_report.py"
Cohesion: 0.19
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 166 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 175 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 179 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 190 - "pyqt6_qtcore"
Cohesion: 0.04
Nodes (16): _calendar_qss(), _DSCompleter, _make_divider(), _style_divider(), DSPaletteable, ds_scrollbar_setup(), _orientation_style(), DSIdentifiable (+8 more)

### Community 193 - "load_fonts"
Cohesion: 0.48
Nodes (3): load_fonts(), _fonts(), TestLoadFonts

### Community 198 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 199 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 200 - "ds_paint_bar"
Cohesion: 0.16
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 213 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 217 - "fixture"
Cohesion: 0.40
Nodes (3): add(), image(), snapshot_host()

### Community 218 - "_build"
Cohesion: 0.50
Nodes (5): _accent_palette(), _build(), build(), _build_constrained(), build()

### Community 219 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 220 - "components/badges/badge.py"
Cohesion: 0.11
Nodes (4): ds_badge_size(), ds_paint_badge(), _ds_text_size(), DSBadgeSize

### Community 222 - "test_image.py"
Cohesion: 0.09
Nodes (9): load(), png_path(), search(), source(), TestImageBlank, TestImageBuild, TestImageCache, TestImageTinted (+1 more)

### Community 229 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 234 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 248 - "test_identifiable.py"
Cohesion: 0.22
Nodes (3): build(), named(), Page

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1539 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **126 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSBarChart`, `test_dialog.py`, `DSButtonBase`, `tokens/__init__.py`, `DSDialog`, `make_notice`, `_DSTableView`, `TestButtonPainting`, `TestContainer`, `DSAvatar`, `.__init__`, `Components available`, `_DSCheckboxItem`, `DSSectionHeader`, `make`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSOption`, `DSInputType`, `make_dialog`, `TestDSProgressBarShimmer`, `make`, `.__init__`, `DSStatCard`, `DSAreaInput`, `_DSTableModel`, `DSAvatarProfile`, `foundation_pages.py`, `make`, `TestInputBase`, `DSCircle`, `DSInputGroup`, `.dark_brand`, `DSNotice`, `Hashable`, `.from_accent`, `.__init__`, `DSLabel`, `pyqt6_qtcore`, `DSPaletteRole`, `DSStatusType`, `DSDetailList`, `DSEmptyState`, `components/containers/container.py`, `DSButtonType`, `_DSInputFrame`, `DSContainer`, `_DSRowDelegate`, `DSDateInput`, `DSSidebar`, `frames`, `DSScrollArea`, `DSTable`, `_DSSegmentButton`, `components/badges/badge.py`, `make`, `dialogs/types.py`, `_DSSearchDelegate`, `DSBadge`, `test_progress_bar.py`, `TestStatusType`, `components/tables/table.py`, `_list`, `test_tabs.py`, `make_avatar`, `DSTableColumn`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 69 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSButton` connect `DSButton` to `test_package.py`, `DSButtonBase`, `tokens/__init__.py`, `DSDialog`, `Components available`, `DSLoadingHandler`, `DSSectionHeader`, `DSImage`, `DSInputGroup`, `components/__init__.py`, `test_input_group.py`, `pyqt6_qtcore`, `DSEmptyState`, `DSButtonType`, `DSTable`, `_build`, `make_empty`, `.test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor`, `_button_row`, `TestInputGroupSubmit`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSBarChart` be split into smaller, more focused modules?**
  _Cohesion score 0.08412698412698413 - nodes in this community are weakly interconnected._