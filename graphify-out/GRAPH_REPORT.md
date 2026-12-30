# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 303 files · ~109,386 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4964 nodes · 11003 edges · 246 communities (127 shown, 119 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 921 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f2e8e31c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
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
- qss_color
- test_fonts.py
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
- test_area_input.py
- TestSelectInputSearch
- Components available
- TestCheckbox
- DSTableColumn
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- DSOption
- test_progress_bar.py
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
- make_profile
- wiki.py
- TestInputBase
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- render
- test_input_group.py
- DSLabel
- ds_apply_part_name
- test_story_code.py
- make
- TestInputMask
- motion.py
- code-standardize.yml
- _DSLoopAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- tokens/__init__.py
- DSDialogModel
- buttons/__init__.py
- DSStatusType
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
- DSTextCell
- TestHoverable
- make
- make_empty
- .from_pixmap
- TestTableIdentifier
- component_pages.py
- _DSBarChartCanvas
- _DSSegmentLayout
- DSBadge
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- make_rows
- render
- test_date_input.py
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- masks/types.py
- TestIcon
- components/tables/table.py
- test_segmented.py
- TestTabsNative
- make
- test_tabs.py
- DSMaskable
- test_input_validator.py
- HeaderSpy
- make_avatar
- DSNavItem
- TestInputGroupSubmit
- make
- _DSCombo
- DSInputMask
- _actions_cell
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_package.py
- TestSidebarSelection
- recheck
- on_modal
- CallbackRecorderMock
- DSButtonBase
- components/inputs/select_input.py
- DSTable
- make
- DSDigitSpec
- make_notice
- TestTableWidgetFactory
- TestContainer
- DSInputType
- .test_buttons_match_reference_option_rects_at_every_width
- DSImage
- .__init__
- _DSCheckboxItem
- TestSlideAnimation
- scrolling.py
- steps
- ds_scrollbar_setup
- test_widget_slot.py
- DSSectionHeader
- _DSSlot
- DSRoundable
- TestSegmentedIndicator
- _DSDateEdit
- DSShadowConfig
- pytest
- TestBlinkAnimation
- make
- DSDetailRow
- DSSizeMode
- ds_paint_bar
- .dark_brand
- DSBarChart
- MC Design System
- _DSSearchDelegate
- test_input_mask.py
- _DSLiveCell
- TestShimmerAnimation
- test_colors.py
- _DSTableModel
- DSBlinkAnimation
- components/containers/container.py
- test_status_bar.py
- DSSlideAnimation
- .initials
- _DSInputFrame
- test_sidebar.py
- .from_accent
- HoverableHostSpy
- DSViewCell
- test_icon_size.py
- pyqt6_qtcore
- .__init__
- MC-DesignSystem
- .blank
- TestDSDetailListIdentifier
- release.yml
- site
- test_bar_paint.py
- DSBarChartStyle
- TestSidebarHeader
- _DSAreaEdit
- TestSidebarItems
- _DSTableView
- TestPaletteable
- _Clock
- is_running
- TestTableLiveCell
- publish
- test_size_mode.py
- _DSShadowBackdrop
- _bar_style
- permissions
- components/badges/badge.py
- TestScrollAreaBuild
- test_image.py
- test_cell_kind.py
- DSIconLabel
- DSBarChartItem
- TestTableColumns
- test_maskable.py
- environment
- test_badge.py
- dialogs/test_types.py
- env
- test_corner.py
- TestSegmentedRequiredSelection
- _DSPalette
- TestDSBarChartIdentifier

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

## Communities (246 total, 119 thin omitted)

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

### Community 6 - "DSAvatar"
Cohesion: 0.11
Nodes (3): DSAvatar, build(), TestAvatarIdentifier

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (9): DSDialog, DSDialogAction, build(), TestDialogIdentifier, _form(), _form_error(), _notice(), _submit() (+1 more)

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

### Community 13 - "qss_color"
Cohesion: 0.07
Nodes (10): DSImageable, _calendar_qss(), _make_divider(), _style_divider(), _orientation_style(), _DSWidgetSlot, ds_set_style_role(), ds_style_selector() (+2 more)

### Community 14 - "test_fonts.py"
Cohesion: 0.08
Nodes (9): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, FontDatabaseMock, TestReadAsset, _rewarm_icon_font(), TestFontFamily (+1 more)

### Community 18 - "DSScrollBar"
Cohesion: 0.15
Nodes (6): DSScrollBar, big_table(), send_enter(), send_leave(), TestScrollBarHover, TestScrollBarStyle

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
Cohesion: 0.11
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 27 - "test_area_input.py"
Cohesion: 0.21
Nodes (5): field_height(), host(), make(), build(), TestAreaInput

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "Components available"
Cohesion: 0.29
Nodes (3): Components available, DSScrollArea, _scroll_area()

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSTableColumn"
Cohesion: 0.06
Nodes (16): DSTableColumn, CellSpy, columns(), make(), rows(), table(), TestTableColumnStyle, TestTableContent (+8 more)

### Community 33 - "make"
Cohesion: 0.07
Nodes (7): _is_light(), make(), render(), TestButton, TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "DSOption"
Cohesion: 0.08
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 38 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarIdentifier, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.14
Nodes (5): make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogWidth

### Community 40 - ".from_icon"
Cohesion: 0.12
Nodes (4): DSImageLabel, TestNoticeIdentifier, TestImageLabel, TestImageResolved

### Community 41 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "mocks/__init__.py"
Cohesion: 0.15
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 46 - "DSPalette"
Cohesion: 0.05
Nodes (9): with_alpha(), DSPalette, _token(), _pixels(), TestScrollAreaPalette, TestScrollBarInComponents, TestPaletteRole, TestPaletteDefaults (+1 more)

### Community 47 - "DSStatCard"
Cohesion: 0.10
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.11
Nodes (6): _check_mode(), DSAreaInput, TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 49 - "make"
Cohesion: 0.10
Nodes (3): make(), TestBadge, TestBadgeBorder

### Community 51 - "wiki.py"
Cohesion: 0.05
Nodes (23): _build(), unfinished(), _wiki(), call(), clone(), _convert(), target(), pages() (+15 more)

### Community 52 - "TestInputBase"
Cohesion: 0.17
Nodes (4): foreground(), make(), build(), TestInputBase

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
Cohesion: 0.06
Nodes (20): _story(), _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of(), _freeze() (+12 more)

### Community 57 - "DSNotice"
Cohesion: 0.10
Nodes (3): DSNotice, build(), _notice()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.12
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.13
Nodes (3): DSLabel, build(), TestLabelIdentifier

### Community 62 - "ds_apply_part_name"
Cohesion: 0.11
Nodes (5): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifierPart

### Community 63 - "test_story_code.py"
Cohesion: 0.11
Nodes (9): with_imports(), story_code(), TestWithImports, _draw(), _run(), _story(), TestStoryCode, _with_code() (+1 more)

### Community 64 - "make"
Cohesion: 0.19
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "motion.py"
Cohesion: 0.08
Nodes (9): pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff(), _relative() (+1 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (13): _DSBarChartGeometry, DSColorTokens, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSPaletteRole, DSShadows (+5 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.16
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, _confirm()

### Community 76 - "DSStatusType"
Cohesion: 0.11
Nodes (4): _palette(), _status_icon(), DSDialogActionRole, DSStatusType

### Community 77 - "DSContainer"
Cohesion: 0.10
Nodes (4): DSContainer, TestContainerIdentifier, TestContainerShadow, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 80 - "test_bar_chart.py"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.15
Nodes (6): DSDateInput, build(), TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "frames"
Cohesion: 0.09
Nodes (7): frames(), record(), _changed(), _story(), TestMotion, TestSnapshotHover, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.08
Nodes (23): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+15 more)

### Community 86 - "DSAvatarProfile"
Cohesion: 0.12
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 87 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 89 - "DSTextCell"
Cohesion: 0.06
Nodes (9): DSBadgeCell, DSCellOption, DSTextCell, _DSRowDelegate, option(), painted(), TestBadgeCell, TestCellOption (+1 more)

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

### Community 95 - "TestTableIdentifier"
Cohesion: 0.16
Nodes (3): TestTableIdentifier, identified_table(), table_rows()

### Community 96 - "component_pages.py"
Cohesion: 0.05
Nodes (18): slug(), without_images(), write_components(), ComponentDoc, parse(), write_foundations(), _check_fonts(), _config() (+10 more)

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "render"
Cohesion: 0.21
Nodes (4): TestDSProgressBarPainting, TestDSProgressBarShimmer, close(), render()

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (6): DSButton, build(), TestButtonIdentifier, _button(), _button_row(), _warning()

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
Nodes (22): ds_card_mask(), _mask(), _DSBand, column_cell(), band_style(), cell_content_rect(), cell_text(), column_key() (+14 more)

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

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "make"
Cohesion: 0.05
Nodes (9): DSTableRow, make(), build(), table(), TestTableSectionCards, TestTableSectionLimits, TestTableSectionLiveCell, TestTableSections (+1 more)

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

### Community 135 - "components/inputs/select_input.py"
Cohesion: 0.07
Nodes (9): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), paint_drop_icon(), _DSCompleter, DSIcon (+1 more)

### Community 136 - "DSTable"
Cohesion: 0.05
Nodes (6): DSTable, _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 139 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 144 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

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
Cohesion: 0.23
Nodes (3): ds_scrollbar_setup(), TestScrollBarSetup, _list()

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 157 - "DSRoundable"
Cohesion: 0.10
Nodes (4): DSRoundable, DSCorner, Spy, TestRoundable

### Community 161 - "pytest"
Cohesion: 0.05
Nodes (17): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), _public_widgets(), TestSnapshotCoverage (+9 more)

### Community 175 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 176 - "_DSTableModel"
Cohesion: 0.05
Nodes (6): _DSTableModel, DSSectionCell, _DSSectionLines, DSTableBand, DSTableSection, sections()

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 188 - "DSViewCell"
Cohesion: 0.14
Nodes (3): _DSSectionViewPainter, _DSViewPainter, DSViewCell

### Community 190 - "pyqt6_qtcore"
Cohesion: 0.05
Nodes (3): DSPaletteable, DSIdentifiable, DSShimmerAnimation

### Community 194 - "MC-DesignSystem"
Cohesion: 0.25
Nodes (7): Colors, Coming from 1.x, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 198 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 199 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 208 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 212 - "TestTableLiveCell"
Cohesion: 0.10
Nodes (3): _SpyView, TestTableDecoration, TestTableLiveCell

### Community 213 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 219 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 220 - "components/badges/badge.py"
Cohesion: 0.10
Nodes (7): ds_badge_palette(), ds_badge_size(), ds_paint_badge(), _ds_text_size(), DSBadgeSize, ds_paint_box(), _paint_border()

### Community 222 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 224 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 225 - "DSBarChartItem"
Cohesion: 0.15
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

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

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1635 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **119 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSAvatar`, `components/inputs/select_input.py`, `DSDialog`, `DSTable`, `make`, `make_notice`, `qss_color`, `DSInputType`, `TestContainer`, `.__init__`, `_DSCheckboxItem`, `ds_scrollbar_setup`, `DSSectionHeader`, `_DSSlot`, `Components available`, `TestCheckbox`, `DSTableColumn`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSOption`, `.dark_brand`, `DSBarChart`, `make_dialog`, `_DSSearchDelegate`, `DSStatCard`, `DSAreaInput`, `make`, `components/containers/container.py`, `TestInputBase`, `DSCircle`, `_DSInputFrame`, `.__init__`, `DSNotice`, `DSInputGroup`, `Hashable`, `.from_accent`, `DSLabel`, `pyqt6_qtcore`, `.__init__`, `.__init__`, `MC-DesignSystem`, `DSDetailList`, `DSEmptyState`, `tokens/__init__.py`, `buttons/__init__.py`, `DSStatusType`, `_DSTableView`, `TestPaletteable`, `DSDateInput`, `DSSidebar`, `frames`, `api.py`, `_DSSegmentButton`, `_bar_style`, `DSTextCell`, `components/badges/badge.py`, `make`, `render`, `test_date_input.py`, `test_badge.py`, `TestStatusType`, `.__init__`, `components/tables/table.py`, `test_tabs.py`, `HeaderSpy`, `make_avatar`, `make`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Are the 73 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 73 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSTableColumn` connect `DSTableColumn` to `DSTextCell`, `DSTable`, `_DSTableCells`, `_DSLiveCell`, `DSPalette`, `components/tables/table.py`, `_DSTableModel`, `_DSTableView`, `DSScrollBar`, `TestTableWidgetFactory`, `TestTableLiveCell`, `HeaderSpy`, `components/__init__.py`, `_DSTableSizing`, `make`, `TestTableIdentifier`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `DSTableColumn` (e.g. with `_DSBand` and `_DSTableCells`) actually correct?**
  _`DSTableColumn` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSProgressBar` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._