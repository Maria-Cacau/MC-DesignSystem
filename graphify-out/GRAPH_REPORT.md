# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 303 files · ~109,186 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4957 nodes · 11009 edges · 244 communities (138 shown, 106 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 928 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d4ba16d5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- release-type
- DSProgressBar
- pre-merge.yml
- on_modal
- __main__.py
- make
- DSDialog
- policies
- pipeline
- Como contribuir
- DSTextInput
- components/dialogs/dialog.py
- test_fonts.py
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
- test_build.py
- TestSelectInputSearch
- values.py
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
- TestMaskHandler
- DSSelectable
- bump
- _DSTableCells
- test_base.py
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
- DSIdentifiable
- story_code
- make
- TestInputMask
- TestSnapshotReport
- code-standardize.yml
- _DSLoopAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- dataclasses
- DSDialogModel
- buttons/__init__.py
- DSStatusType
- DSContainer
- TestIdentifiable
- SignalRecorderMock
- test_bar_chart.py
- DSDateInput
- DSSidebar
- test_story_code.py
- test_selectable.py
- api.py
- DSAvatarProfile
- _table
- _DSSegmentButton
- DSTextCell
- TestHoverable
- make
- make_empty
- .from_pixmap
- TestTableIdentifier
- test_pages.py
- DSBarChartItem
- _DSSegmentLayout
- DSBadge
- .from_icon
- make_rows
- test_progress_bar.py
- make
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
- test_input_validator.py
- test_dialog.py
- make_avatar
- DSNavItem
- TestInputGroupSubmit
- test_sections.py
- _DSCombo
- DSInputMask
- stories/tables/table.py
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- TestComponentsRender
- TestSidebarSelection
- recheck
- .message
- mocks/__init__.py
- DSButtonBase
- tokens/__init__.py
- DSTable
- component_pages.py
- DSDigitSpec
- make_notice
- TestTableWidgetFactory
- content_bounds
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- DSImage
- .__init__
- _DSCheckboxItem
- TestSlideAnimation
- scrolling.py
- steps
- stories/buttons/button.py
- _DSWidgetSlot
- components/headers/section_header.py
- _DSSlot
- DSRoundable
- TestSegmentedIndicator
- _DSDateEdit
- snapshot.py
- TestBlinkAnimation
- component_slug
- DSDetailRow
- DSInputType
- ds_paint_bar
- foundation_pages.py
- DSBarChart
- MC Design System
- masks/types.py
- select_story_ids
- TestShimmerAnimation
- test_colors.py
- _DSTableModel
- states.py
- ds_paint_card
- make
- dialogs/types.py
- card_paint.py
- _DSInputFrame
- test_sidebar.py
- .from_accent
- HoverableHostSpy
- DSViewCell
- test_icon_size.py
- pyqt6_qtcore
- .__init__
- Components available
- .blank
- TestDSDetailListIdentifier
- release.yml
- site
- test_bar_paint.py
- DSBarChartStyle
- test_blink_animation.py
- test_slide_animation.py
- TestSidebarItems
- _DSTableView
- test_paletteable.py
- _Clock
- is_running
- TestTableLiveCell
- publish
- test_size_mode.py
- _DSShadowBackdrop
- permissions
- DSBadgeSize
- test_text_style.py
- test_image.py
- _icon_label.py
- charts/test_types.py
- environment
- test_badge.py
- dialogs/test_types.py
- env
- big_table
- pytest
- TestSegmentedRequiredSelection

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 192 edges
2. `DSTableColumn` - 88 edges
3. `DSTable` - 78 edges
4. `DSButton` - 74 edges
5. `DSImage` - 70 edges
6. `DSSelectInput` - 62 edges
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

## Communities (244 total, 106 thin omitted)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.14
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "on_modal"
Cohesion: 0.13
Nodes (7): click(), form(), TestDSDialogGrowingContent, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock, on_modal()

### Community 6 - "__main__.py"
Cohesion: 0.13
Nodes (8): without_images(), write_components(), write_foundations(), _check_fonts(), _config(), _home(), main(), site()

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

### Community 13 - "components/dialogs/dialog.py"
Cohesion: 0.06
Nodes (7): DSContainerStyle, DSImageable, ds_set_style_role(), DSStyleRole, DSIconSize, DSShadowConfig, DSShadows

### Community 14 - "test_fonts.py"
Cohesion: 0.12
Nodes (4): read_asset(), TestReadAsset, _rewarm_icon_font(), TestFontFamily

### Community 18 - "DSScrollBar"
Cohesion: 0.19
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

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
Cohesion: 0.07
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

### Community 29 - "values.py"
Cohesion: 0.11
Nodes (3): DSScrollArea, TestScrollAreaBuild, _scroll_area()

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSTableColumn"
Cohesion: 0.04
Nodes (20): DSTableColumn, DSTableRow, CellSpy, columns(), make(), build(), rows(), table() (+12 more)

### Community 33 - "make"
Cohesion: 0.07
Nodes (7): _is_light(), make(), render(), TestButton, TestButtonPainting, TestButtonTextElision, ink_bounds()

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
Cohesion: 0.11
Nodes (3): make(), build(), TestSelectInputOptions

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.18
Nodes (3): make_dialog(), TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 41 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "test_base.py"
Cohesion: 0.14
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 46 - "DSPalette"
Cohesion: 0.04
Nodes (19): _check_mode(), _calendar_qss(), _DSCompleter, _DSSearchDelegate, _make_divider(), _style_divider(), ds_scrollbar_setup(), ds_scrollbar_style() (+11 more)

### Community 47 - "DSStatCard"
Cohesion: 0.13
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (12): _check_mode(), _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput (+4 more)

### Community 50 - "make_profile"
Cohesion: 0.19
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 51 - "wiki.py"
Cohesion: 0.09
Nodes (12): call(), clone(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki() (+4 more)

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
Nodes (4): DSInputGroup, build(), TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.08
Nodes (4): _story(), logo_image(), DSStory, DSStoryState

### Community 57 - "DSNotice"
Cohesion: 0.10
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.12
Nodes (9): field_box_top(), group(), make_group(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth, TestInputGroupLayout (+1 more)

### Community 61 - "DSLabel"
Cohesion: 0.06
Nodes (7): DSAvatar, _DSBarChartGeometry, DSLabel, DSLabelStyle, TestAvatarIdentifier, TestLabelIdentifier, _label()

### Community 62 - "DSIdentifiable"
Cohesion: 0.10
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 63 - "story_code"
Cohesion: 0.27
Nodes (4): story_code(), _story(), TestStoryCode, _with_code()

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "TestSnapshotReport"
Cohesion: 0.14
Nodes (4): _png(), TestSnapshotReport, highlight_diff(), _relative()

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (3): DSStatusBar, build(), TestStatusBarIdentifier

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "dataclasses"
Cohesion: 0.05
Nodes (9): DSColorTokens, _DSPalette, DSFontFamily, DSFontFamilyToken, DSIconStyle, _token(), DSTypographyToken, DSTypographyTokens (+1 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.16
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, _confirm()

### Community 76 - "DSStatusType"
Cohesion: 0.09
Nodes (5): ds_badge_palette(), _palette(), _status_icon(), DSStatusType, _bar()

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
Cohesion: 0.17
Nodes (6): TestDSBarChartIdentifier, TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.17
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "test_story_code.py"
Cohesion: 0.09
Nodes (8): frames(), record(), _changed(), _story(), TestMotion, _draw(), TestSnapshotHover, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 87 - "_table"
Cohesion: 0.40
Nodes (5): _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 89 - "DSTextCell"
Cohesion: 0.07
Nodes (8): DSBadgeCell, DSTextCell, DSTableBadge, option(), painted(), TestBadgeCell, TestCellOption, TestTextCell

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
Nodes (4): load(), TestImagePadded, TestImageSized, TestImageSources

### Community 95 - "TestTableIdentifier"
Cohesion: 0.16
Nodes (3): TestTableIdentifier, identified_table(), table_rows()

### Community 96 - "test_pages.py"
Cohesion: 0.07
Nodes (9): slug(), parse(), TestParse, TestBuild, TestCatalog, TestComponentPages, TestFoundationPages, _items() (+1 more)

### Community 97 - "DSBarChartItem"
Cohesion: 0.29
Nodes (3): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem

### Community 100 - ".from_icon"
Cohesion: 0.19
Nodes (4): TestNoticeBackground, TestImageResolved, _button_row(), _warning()

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (8): TestDSProgressBarIdentifier, TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarShimmer, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 103 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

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
Cohesion: 0.05
Nodes (23): _DSBand, column_cell(), band_style(), cell_content_rect(), cell_text(), column_key(), column_style(), header_font() (+15 more)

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

### Community 118 - "test_dialog.py"
Cohesion: 0.15
Nodes (5): build(), form_with(), TestDSDialogActionPalette, TestDSDialogTestSupport, TestDSDialogWidth

### Community 119 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "test_sections.py"
Cohesion: 0.05
Nodes (10): HeaderSpy, make(), build(), sections(), table(), TestTableSectionCards, TestTableSectionHeader, TestTableSectionLimits (+2 more)

### Community 125 - "stories/tables/table.py"
Cohesion: 0.09
Nodes (12): _freeze(), _freeze_shimmer(), _focus_editor(), _hover_month(), _hover_last(), _actions_cell(), _hover_second_row(), _widget_cells() (+4 more)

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
Nodes (6): ReadAssetSpy, CallbackRecorderMock, FontDatabaseMock, positions(), shimmer(), target()

### Community 135 - "tokens/__init__.py"
Cohesion: 0.06
Nodes (8): _ink_center(), _measure_ink_center(), glyph(), paint_icon(), paint_drop_icon(), with_alpha(), DSIcon, DSLayoutTokens

### Community 137 - "component_pages.py"
Cohesion: 0.15
Nodes (3): ComponentDoc, with_imports(), TestWithImports

### Community 139 - "make_notice"
Cohesion: 0.15
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 141 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 144 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 151 - "scrolling.py"
Cohesion: 0.28
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 152 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 153 - "stories/buttons/button.py"
Cohesion: 0.39
Nodes (6): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of()

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "components/headers/section_header.py"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 157 - "DSRoundable"
Cohesion: 0.10
Nodes (4): DSRoundable, DSCorner, Spy, TestRoundable

### Community 161 - "snapshot.py"
Cohesion: 0.07
Nodes (17): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_configure(), pytest_runtest_makereport(), snapshot_host(), snapshot_report() (+9 more)

### Community 163 - "component_slug"
Cohesion: 0.11
Nodes (5): _run(), build(), _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 167 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 175 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 176 - "_DSTableModel"
Cohesion: 0.04
Nodes (5): _DSTableModel, DSSectionCell, _DSSectionLines, DSTableBand, DSTableSection

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "test_sidebar.py"
Cohesion: 0.13
Nodes (8): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarHeader, TestSidebarPalette, with_header()

### Community 188 - "DSViewCell"
Cohesion: 0.14
Nodes (3): _DSSectionViewPainter, _DSViewPainter, DSViewCell

### Community 190 - "pyqt6_qtcore"
Cohesion: 0.05
Nodes (3): DSPaletteable, DSShimmerAnimation, DSSlideAnimation

### Community 194 - "Components available"
Cohesion: 0.15
Nodes (11): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage (+3 more)

### Community 198 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 199 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 203 - "test_blink_animation.py"
Cohesion: 0.47
Nodes (3): alphas(), blink(), target()

### Community 205 - "test_slide_animation.py"
Cohesion: 0.47
Nodes (3): positions(), slide(), target()

### Community 207 - "_DSTableView"
Cohesion: 0.06
Nodes (5): DSCellOption, _DSLiveCell, _DSHeader, _DSRowDelegate, _DSTableView

### Community 208 - "test_paletteable.py"
Cohesion: 0.25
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

### Community 220 - "DSBadgeSize"
Cohesion: 0.11
Nodes (6): ds_badge_size(), ds_paint_badge(), _ds_text_size(), DSBadgeSize, ds_paint_box(), _paint_border()

### Community 222 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 224 - "_icon_label.py"
Cohesion: 0.12
Nodes (4): DSIconLabel, icon_font(), TestIconLabel, TestIconLabelIdentifier

### Community 229 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 232 - "test_badge.py"
Cohesion: 0.10
Nodes (6): background(), border_color(), dot_color(), rendered(), TestBadgeBorder, TestBadgeIdentifier

### Community 233 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 234 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 236 - "pytest"
Cohesion: 0.11
Nodes (3): TestCellKind, TestMaskable, TestCorner

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1632 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **106 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `tokens/__init__.py`, `DSDialog`, `make_notice`, `components/dialogs/dialog.py`, `.__init__`, `_DSCheckboxItem`, `DSOption`, `components/headers/section_header.py`, `_DSSlot`, `values.py`, `TestCheckbox`, `DSTableColumn`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSInputType`, `foundation_pages.py`, `make_dialog`, `DSStatCard`, `DSAreaInput`, `make`, `TestInputBase`, `dialogs/types.py`, `DSCircle`, `_DSInputFrame`, `.__init__`, `DSNotice`, `DSInputGroup`, `Hashable`, `.from_accent`, `DSLabel`, `pyqt6_qtcore`, `.__init__`, `Components available`, `DSStatusBar`, `DSDetailList`, `DSEmptyState`, `dataclasses`, `buttons/__init__.py`, `DSStatusType`, `DSContainer`, `_DSTableView`, `test_paletteable.py`, `DSDateInput`, `DSSidebar`, `test_story_code.py`, `_DSSegmentButton`, `DSTextCell`, `DSBadgeSize`, `make`, `DSBadge`, `test_progress_bar.py`, `make`, `test_badge.py`, `TestStatusType`, `components/tables/table.py`, `test_tabs.py`, `test_dialog.py`, `make_avatar`, `test_sections.py`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 75 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 75 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSTableColumn` connect `DSTableColumn` to `DSTable`, `big_table`, `_DSTableCells`, `components/tables/table.py`, `_DSTableModel`, `_DSTableView`, `TestTableLiveCell`, `_table`, `components/__init__.py`, `_DSTableSizing`, `test_sections.py`, `TestTableIdentifier`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `DSTableColumn` (e.g. with `_DSBand` and `_DSTableCells`) actually correct?**
  _`DSTableColumn` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSProgressBar` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._