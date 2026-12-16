# Graph Report - MC-DesignSystem  (2026-12-16)

## Corpus Check
- 288 files · ~99,674 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 10 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4555 nodes · 10037 edges · 249 communities (126 shown, 123 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 816 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fb53a959`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- components/charts/bar_chart.py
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
- TestButtonPainting
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- _Recording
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
- DSDialogAction
- TestSelectable
- make
- with_alpha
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
- DSSectionHeader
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
- DSImageLabel
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- components/dialogs/dialog.py
- DSDetailList
- DSEmptyState
- DSHoverable
- mocks/__init__.py
- DSDialogModel
- components/buttons/button.py
- make_profile
- DSContainer
- TestIdentifiable
- SignalRecorderMock
- render
- DSDateInput
- DSSidebar
- test_story_code.py
- test_selectable.py
- api.py
- DSScrollArea
- DSTable
- _DSSegmentButton
- story_code
- TestHoverable
- make
- make_empty
- .from_pixmap
- _DSCheckboxItem
- _DSSearchDelegate
- DSBarChartItem
- _DSSegmentLayout
- DSBadge
- _DSShadowBackdrop
- test_bar_chart.py
- render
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
- _Writer
- DSAvatar
- DSNavItem
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- test_dialog.py
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_package.py
- TestSidebarSelection
- recheck
- on_modal
- CallbackRecorderMock
- DSButtonBase
- DSPaletteable
- painted_columns
- with_imports
- DSDigitSpec
- DSIdentifiable
- TestTableWidgetFactory
- TestContainer
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- TestPaletteable
- .__init__
- parse
- make_avatar
- TestSlideAnimation
- _Clock
- steps
- DSIconLabel
- test_widget_slot.py
- Components available
- make
- QPixmap
- TestSegmentedIndicator
- .from_file
- code_format.py
- TestBlinkAnimation
- conftest.py
- DSDetailRow
- DSInputType
- make
- TestSidebarHeader
- TestImageBuild
- foundation_pages.py
- MC Design System
- select_story_ids
- masks/types.py
- TestTableHighlight
- TestShimmerAnimation
- .test_qss_color
- _DSTableModel
- dialogs/test_types.py
- test_cell_kind.py
- make
- test_maskable.py
- TestContainerShadow
- items
- _DSPalette
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- .__init__
- test_icon_size.py
- ds_apply_part_name
- members
- _RecordingCall
- TestTextStyle
- _DSDateEdit
- TestDSDetailListIdentifier
- release.yml
- site
- charts.py
- components/feedback/empty_state.py
- _DSInputFrame
- ds_card_mask
- TestSidebarItems
- DSPaletteRole
- helpers/__init__.py
- _recording_call
- TestTableDecoration
- publish
- test_size_mode.py
- is_running
- ds_paint_card
- _build
- permissions
- DSTypographyToken
- ds_paint_bar
- test_image.py
- HoverableHostSpy
- test_blink_animation.py
- test_slide_animation.py
- environment
- rows
- TestImageCache
- _flat
- env
- TestSegmentedRequiredSelection

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 183 edges
2. `DSButton` - 74 edges
3. `DSImage` - 70 edges
4. `qss_color()` - 66 edges
5. `DSSelectInput` - 62 edges
6. `DSTableColumn` - 54 edges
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

## Communities (249 total, 123 thin omitted)

### Community 1 - "components/charts/bar_chart.py"
Cohesion: 0.04
Nodes (9): _check_mode(), DSBarChart, _DSBarChartGeometry, DSBarChartStyle, _check_mode(), DSSizeMode, _DSLoopAnimation, DSShimmerAnimation (+1 more)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.17
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "form"
Cohesion: 0.15
Nodes (7): click(), form(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock

### Community 6 - "component_pages.py"
Cohesion: 0.04
Nodes (25): slug(), without_images(), write_components(), ComponentDoc, write_foundations(), _check_fonts(), _config(), _home() (+17 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.10
Nodes (5): DSDialog, build(), _form(), _form_error(), _submit()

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
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "MC-DesignSystem"
Cohesion: 0.25
Nodes (7): Colors, Coming from 1.x, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 14 - "TestButtonPainting"
Cohesion: 0.13
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (11): DSColorTokens, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSShadowConfig, DSShadows, DSTypographyTokens (+3 more)

### Community 19 - "_Recording"
Cohesion: 0.16
Nodes (6): _recorded(), _Recording, _recording_name(), _recording_widget(), __init__(), _Step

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
Nodes (6): _DSCompleter, DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 25 - "_DSTableSizing"
Cohesion: 0.13
Nodes (3): text_width(), wrapped_height(), _DSTableSizing

### Community 27 - "write_wiki"
Cohesion: 0.05
Nodes (22): _build(), unfinished(), _wiki(), call(), clone(), _convert(), target(), pages() (+14 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSDialogAction"
Cohesion: 0.13
Nodes (4): DSDialogAction, TestDialogIdentifier, TestDSDialogConfirm, TestDSDialogAction

### Community 34 - "with_alpha"
Cohesion: 0.08
Nodes (4): _DSNavItemButton, with_alpha(), _token(), TestWithAlpha

### Community 35 - "DSSegmented"
Cohesion: 0.09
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
Cohesion: 0.16
Nodes (6): build(), form_with(), make_dialog(), TestDSDialogActionPalette, TestDSDialogContentAndActions, TestDSDialogWidth

### Community 40 - ".from_icon"
Cohesion: 0.13
Nodes (3): TestNoticeIdentifier, TestImageResolved, _notice()

### Community 41 - "TestMaskHandler"
Cohesion: 0.13
Nodes (7): cursor(), key(), make(), build(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSPalette"
Cohesion: 0.05
Nodes (12): ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), DSPalette, TestScrollBarInComponents, TestScrollBarSetup, TestScrollBarStyle, TestTablePalette (+4 more)

### Community 47 - "DSStatCard"
Cohesion: 0.11
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (11): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, TestAreaInputIdentifier (+3 more)

### Community 49 - "make"
Cohesion: 0.06
Nodes (8): make(), TestBadge, TestBadgeBorder, make_notice(), build(), TestNotice, TestNoticeTrailing, TestPaletteFromAccent

### Community 52 - "TestInputBase"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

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
Cohesion: 0.06
Nodes (15): _story(), _stories_of(), _freeze(), _freeze_shimmer(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row() (+7 more)

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.12
Nodes (3): DSLabel, TestLabelIdentifier, _container()

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.11
Nodes (6): pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "components/dialogs/dialog.py"
Cohesion: 0.05
Nodes (7): _status_icon(), DSDialogActionRole, DSStatusBar, DSStatusType, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "mocks/__init__.py"
Cohesion: 0.05
Nodes (13): read_asset(), load_fonts(), image_widget(), _fonts(), ReadAssetSpy, ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock (+5 more)

### Community 74 - "DSDialogModel"
Cohesion: 0.12
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 75 - "components/buttons/button.py"
Cohesion: 0.09
Nodes (4): DSButtonState, DSButtonType, DSButtonWidth, load()

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 78 - "TestIdentifiable"
Cohesion: 0.15
Nodes (4): build(), make(), named(), TestIdentifiable

### Community 79 - "SignalRecorderMock"
Cohesion: 0.16
Nodes (12): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+4 more)

### Community 80 - "render"
Cohesion: 0.22
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.17
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "test_story_code.py"
Cohesion: 0.08
Nodes (7): frames(), record(), _changed(), _story(), TestMotion, _draw(), SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.15
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.13
Nodes (13): _code(), _description(), _is_support_type(), parameters(), signals(), support_type(), support_types(), _table() (+5 more)

### Community 86 - "DSScrollArea"
Cohesion: 0.17
Nodes (4): DSScrollArea, TestScrollAreaBuild, TestScrollAreaPalette, _scroll_area()

### Community 87 - "DSTable"
Cohesion: 0.04
Nodes (12): _check_mode(), DSTable, big_table(), TestTableIdentifier, _actions_cell(), _column_highlight(), _column_style(), _columns() (+4 more)

### Community 89 - "story_code"
Cohesion: 0.24
Nodes (5): story_code(), _story(), TestStoryCode, _with_code(), build()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 97 - "DSBarChartItem"
Cohesion: 0.06
Nodes (5): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 99 - "DSBadge"
Cohesion: 0.10
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 102 - "render"
Cohesion: 0.21
Nodes (4): TestDSProgressBarPainting, TestDSProgressBarShimmer, close(), render()

### Community 103 - "story_code.py"
Cohesion: 0.14
Nodes (3): Page, _items(), TestComponentDocs

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (6): DSButton, build(), TestButtonIdentifier, _button(), _button_row(), _warning()

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "_DSLazyCells"
Cohesion: 0.07
Nodes (4): _DSBand, _DSSlot, _DSLazyCells, _DSTableView

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "components/tables/table.py"
Cohesion: 0.09
Nodes (12): as_badge(), band_style(), cell_text(), column_style(), header_font(), header_height(), pad_left(), text_color() (+4 more)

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

### Community 118 - "_Writer"
Cohesion: 0.23
Nodes (4): Call, Sequence, _literal(), _Writer

### Community 119 - "DSAvatar"
Cohesion: 0.09
Nodes (5): DSAvatar, initials_from_name(), build(), TestAvatarIdentifier, TestInitialsFromName

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.11
Nodes (6): DSTableColumn, make(), TestTableColumnStyle, TestTableWidgetCells, _TextMarginStyle, SizedWidgetStub

### Community 125 - "test_dialog.py"
Cohesion: 0.16
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.23
Nodes (4): CallbackRecorderMock, positions(), shimmer(), target()

### Community 135 - "DSPaletteable"
Cohesion: 0.06
Nodes (11): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSPaletteable (+3 more)

### Community 136 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 144 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 146 - "parse"
Cohesion: 0.23
Nodes (4): _arguments(), _lineage(), parse(), TestParse

### Community 152 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 153 - "DSIconLabel"
Cohesion: 0.16
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "Components available"
Cohesion: 0.18
Nodes (5): Components available, DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 156 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 161 - "code_format.py"
Cohesion: 0.44
Nodes (5): _inline(), Node, _parts(), _render(), statement()

### Community 163 - "conftest.py"
Cohesion: 0.12
Nodes (10): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), repo(), report() (+2 more)

### Community 166 - "make"
Cohesion: 0.13
Nodes (5): make(), build(), TestLabel, _label(), TestPaletteDarkBrand

### Community 168 - "TestImageBuild"
Cohesion: 0.18
Nodes (3): TestImageBuild, TestImageTinted, ink()

### Community 169 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 180 - "make"
Cohesion: 0.19
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 185 - "items"
Cohesion: 0.33
Nodes (4): items(), sidebar(), TestSidebarGroups, with_header()

### Community 190 - "ds_apply_part_name"
Cohesion: 0.08
Nodes (8): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifierPart, build(), TestIdentifierKeySegment, IdentifiableHostMock

### Community 191 - "members"
Cohesion: 0.32
Nodes (4): Members, members(), _signal_value(), TestMembers

### Community 198 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 199 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 207 - "DSPaletteRole"
Cohesion: 0.08
Nodes (5): line_height(), row_height(), _DSRowDelegate, DSPaletteRole, DSTextStyle

### Community 209 - "helpers/__init__.py"
Cohesion: 0.06
Nodes (10): _calendar_qss(), _make_divider(), _style_divider(), _DSHeader, _view_qss(), _DSWidgetSlot, ds_set_style_role(), ds_style_selector() (+2 more)

### Community 211 - "_recording_call"
Cohesion: 0.33
Nodes (3): _recording_call(), __getattribute__(), _RecordingPart

### Community 213 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 218 - "_build"
Cohesion: 0.50
Nodes (5): _accent_palette(), _build(), build(), _build_constrained(), build()

### Community 219 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 222 - "test_image.py"
Cohesion: 0.47
Nodes (3): png_path(), search(), source()

### Community 225 - "test_blink_animation.py"
Cohesion: 0.47
Nodes (3): alphas(), blink(), target()

### Community 226 - "test_slide_animation.py"
Cohesion: 0.47
Nodes (3): positions(), slide(), target()

### Community 229 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 231 - "rows"
Cohesion: 0.09
Nodes (7): columns(), build(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover

### Community 234 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1500 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **123 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `components/charts/bar_chart.py`, `DSPaletteable`, `DSDialog`, `DSIdentifiable`, `MC-DesignSystem`, `TestButtonPainting`, `TestContainer`, `TestPaletteable`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `make`, `TestCheckbox`, `DSDialogAction`, `make`, `with_alpha`, `DSSegmented`, `DSOption`, `DSInputType`, `make`, `make_dialog`, `foundation_pages.py`, `DSStatCard`, `_DSTableModel`, `make`, `DSAvatarProfile`, `DSBadgeSize`, `TestInputBase`, `DSCircle`, `DSInputGroup`, `DSNotice`, `Hashable`, `.__init__`, `DSLabel`, `components/dialogs/dialog.py`, `DSDetailList`, `components/feedback/empty_state.py`, `components/buttons/button.py`, `_DSInputFrame`, `DSContainer`, `DSPaletteRole`, `helpers/__init__.py`, `DSDateInput`, `DSSidebar`, `test_story_code.py`, `DSScrollArea`, `_DSSegmentButton`, `DSTypographyToken`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `DSBadge`, `render`, `TestStatusType`, `_DSLazyCells`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 67 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 67 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `DSOption`, `DSPalette`, `SignalRecorderMock`, `helpers/__init__.py`, `components/__init__.py`, `Hashable`, `Components available`, `ds_apply_part_name`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `components/charts/bar_chart.py` be split into smaller, more focused modules?**
  _Cohesion score 0.03845193508114857 - nodes in this community are weakly interconnected._