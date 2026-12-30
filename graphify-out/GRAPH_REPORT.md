# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 311 files · ~116,200 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 5163 nodes · 11668 edges · 245 communities (142 shown, 103 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 900 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1d9daeba`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- DSIdentifiable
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
- ink_bounds
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- _Writer
- wiki-sync
- make
- LoadingHandlerSpy
- DSOption
- DSSelectInput
- render
- llms.py
- write_wiki
- TestSelectInputSearch
- dialogs/__init__.py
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
- pyqt6_qtgui
- TestMaskHandler
- DSSelectable
- bump
- with_alpha
- _DSLazyCells
- DSPalette
- DSStatCard
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- _show
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- box_of
- ink_color
- test_input_group.py
- DSLabel
- DSLoading
- SizedWidgetStub
- make
- TestInputMask
- SnapshotReport
- standardize
- make_notice
- DSStatusBar
- DSDetailList
- DSImageLabel
- DSHoverable
- read_asset
- _DSTableCells
- buttons/__init__.py
- DSLoadingHandler
- DSContainer
- TestIdentifiable
- ButtonBaseHostMock
- render
- DSDateInput
- frames
- test_selectable.py
- api.py
- _DSCollapsibleHeader
- DSTable
- _DSSegmentButton
- TestTableWidgetFactory
- TestHoverable
- make
- make_empty
- .from_pixmap
- _DSCheckboxItem
- _DSSearchDelegate
- DSBarChart
- _DSSegmentLayout
- DSBadge
- test_bar_chart.py
- dataclasses
- inspect
- TestStatusType
- DSButton
- test_package.py
- TestStyleRole
- pyqt6_qtwidgets
- DSCurrencySpec
- TestIcon
- components/tables/table.py
- test_segmented.py
- TestTabsNative
- make
- test_tabs.py
- DSMaskable
- TestInputValidator
- make_loading
- DSDialogModel
- DSSidebar
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- DSScrollArea
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- render
- TestSidebarSelection
- recheck
- on_modal
- mocks/__init__.py
- DSButtonBase
- ComponentPages
- DSAnimation
- DSCollapsibleCard
- DSDigitSpec
- make
- animated_bytes
- _DSTableModel
- DSNoticeLink
- .test_buttons_match_reference_option_rects_at_every_width
- MethodSpy
- .__init__
- _DSShadowBackdrop
- inputs/test_read_only.py
- make_avatar
- TestSlideAnimation
- _Clock
- _DSLoopAnimation
- painted_columns
- test_widget_slot.py
- test_image.py
- steps
- TestSegmentedIndicator
- ReadOnlyHostSpy
- message_of
- TestBlinkAnimation
- snapshot.py
- DSDetailRow
- DSInputType
- make
- DSReadOnly
- .from_icon
- make
- MC Design System
- story_code.py
- masks/types.py
- members
- TestShimmerAnimation
- ds_paint_bar
- test_build.py
- tables/__init__.py
- SignalRecorderMock
- test_status_bar.py
- release.yml
- site
- TestTableIdentifier
- test_api.py
- test_sidebar.py
- .dark_brand
- test_notice.py
- foundation_pages.py
- test_icon_size.py
- publish
- _DSRowDelegate
- TestContainer
- make
- permissions
- label_of
- TestDSDetailListIdentifier
- DSSlideAnimation
- TestPaletteable
- _paint
- environment
- llms_preprocess.py
- env
- TestSidebarItems
- identifiers.py
- states.py
- .__init__
- DSImage
- test_scroll_bar.py
- scrolling.py
- _DSMovieFrame
- TestSidebarHeader
- TestSegmentedRequiredSelection
- DSBlinkAnimation
- dialogs/test_types.py
- HoverableHostSpy
- _DSInputFrame
- _DSDateEdit
- InsetBevelStyleMock
- test_size_mode.py
- TestTableDecoration
- test_table.py
- _build
- _fonts.py
- test_cell_kind.py
- TestContainerIdentifier
- test_maskable.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 204 edges
2. `DSImage` - 84 edges
3. `DSButton` - 79 edges
4. `qss_color()` - 74 edges
5. `DSSelectInput` - 61 edges
6. `DSIdentifiable` - 56 edges
7. `DSTextInput` - 55 edges
8. `DSPaletteable` - 54 edges
9. `DSTableColumn` - 54 edges
10. `make()` - 54 edges

## Surprising Connections (you probably didn't know these)
- `Site de documentação` --references--> `DSMotionStory`  [INFERRED]
  CONTRIBUTING.md → tests/support/story.py
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSNotice`  [INFERRED]
  tests/components/feedback/test_notice.py → src/mc_designsystem/components/feedback/notice.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py

## Import Cycles
- None detected.

## Communities (245 total, 103 thin omitted)

### Community 1 - "DSIdentifiable"
Cohesion: 0.08
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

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
Cohesion: 0.11
Nodes (11): click(), form(), build(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog() (+3 more)

### Community 6 - "component_pages.py"
Cohesion: 0.05
Nodes (24): slug(), without_images(), write_components(), ComponentDoc, parse(), write_foundations(), _build(), _check_fonts() (+16 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (6): DSDialog, build(), TestDialogIdentifier, _form(), _form_error(), _submit()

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
Nodes (12): DSTextInput, TestTextInputIdentifier, build(), _disabled(), _error(), _error_icon(), _filled(), _focus_editor() (+4 more)

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "ink_bounds"
Cohesion: 0.11
Nodes (10): _changed_bounds(), _is_light(), TestButtonTextElision, _is_blue(), _is_red(), _snapshot(), TestCollapsibleCardImage, TestCollapsibleCardRequired (+2 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (14): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon(), DSFontFamily (+6 more)

### Community 19 - "_Writer"
Cohesion: 0.06
Nodes (21): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+13 more)

### Community 20 - "wiki-sync"
Cohesion: 0.12
Nodes (15): jobs, wiki-sync, name, on, pull_request, permissions, contents, types (+7 more)

### Community 21 - "make"
Cohesion: 0.15
Nodes (4): make(), row_height(), TestDSDetailList, title_block()

### Community 22 - "LoadingHandlerSpy"
Cohesion: 0.10
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 23 - "DSOption"
Cohesion: 0.09
Nodes (7): DSCheckbox, DSOption, TestCheckboxIdentifier, TestOption, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 25 - "render"
Cohesion: 0.13
Nodes (9): _advance(), _assert_underlined(), _enter(), render(), _show_idle(), shown(), _strongest_color(), TestButtonText (+1 more)

### Community 26 - "llms.py"
Cohesion: 0.08
Nodes (14): broken(), describe(), _missing_copy(), _paths(), plugin(), _read(), _wrong_pointers(), _broken() (+6 more)

### Community 27 - "write_wiki"
Cohesion: 0.16
Nodes (6): pages(), write_wiki(), root(), TestPages, TestWriteWiki, wiki()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSSectionHeader"
Cohesion: 0.15
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 33 - "make"
Cohesion: 0.07
Nodes (4): make(), TestButton, TestButtonPainting, build()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.09
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.08
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 38 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarIdentifier, TestDSProgressBarRepaint

### Community 39 - "DSDialogAction"
Cohesion: 0.16
Nodes (4): DSDialogAction, make_dialog(), TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "pyqt6_qtgui"
Cohesion: 0.03
Nodes (6): TestCollapsibleCardIdentifier, ButtonBaseCheckedSpy, TestColorSources, TestQssColor, TestWithAlpha, TestTextStyle

### Community 41 - "TestMaskHandler"
Cohesion: 0.17
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 44 - "with_alpha"
Cohesion: 0.08
Nodes (5): DSColorTokens, _DSPalette, with_alpha(), _token(), TestPaletteDerived

### Community 46 - "DSPalette"
Cohesion: 0.04
Nodes (21): _calendar_qss(), _DSCompleter, _make_divider(), _style_divider(), DSPaletteable, ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style() (+13 more)

### Community 47 - "DSStatCard"
Cohesion: 0.11
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (14): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, TestAreaInputIdentifier (+6 more)

### Community 49 - "make"
Cohesion: 0.07
Nodes (5): make(), TestBadge, TestBadgeBorder, TestPaletteDefaults, TestPaletteFromAccent

### Community 50 - "DSAvatarProfile"
Cohesion: 0.06
Nodes (5): DSAvatarProfile, make_profile(), build(), TestAvatarProfile, TestAvatarProfileIdentifier

### Community 52 - "_show"
Cohesion: 0.33
Nodes (4): _rect(), _show(), TestNoticeIconAlignment, _text_label()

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
Cohesion: 0.06
Nodes (17): _story(), _stories_of(), _focus_header(), _freeze(), _freeze_shimmer(), _hover_month(), _hover_last(), _actions_cell() (+9 more)

### Community 57 - "DSNotice"
Cohesion: 0.07
Nodes (5): DSNotice, TestNoticeIdentifier, _button_row(), _notice(), _warning()

### Community 58 - "box_of"
Cohesion: 0.14
Nodes (8): box_of(), flush_deleted(), own_painting(), painted_area(), solid(), TestLoadingAnimation, TestLoadingBox, PaintSpy

### Community 59 - "ink_color"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.06
Nodes (5): DSContainerStyle, DSLabel, DSLabelStyle, TestLabelIdentifier, _label()

### Community 63 - "SizedWidgetStub"
Cohesion: 0.10
Nodes (9): _destroyed_flag(), _flush_deletes(), show(), build(), TestCollapsibleCardContent, TestCollapsibleCardStyle, build(), add() (+1 more)

### Community 64 - "make"
Cohesion: 0.19
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.11
Nodes (6): pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "standardize"
Cohesion: 0.10
Nodes (19): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+11 more)

### Community 68 - "make_notice"
Cohesion: 0.13
Nodes (5): make_notice(), build(), small_text(), TestNotice, TestNoticeTrailing

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSImageLabel"
Cohesion: 0.06
Nodes (10): DSEmptyState, _style_for(), DSIconLabel, DSImageLabel, TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, TestIconLabel, TestIconLabelIdentifier (+2 more)

### Community 73 - "read_asset"
Cohesion: 0.13
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 74 - "_DSTableCells"
Cohesion: 0.14
Nodes (3): _DSTableCells, column_key(), DSTableBadge

### Community 75 - "buttons/__init__.py"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "ButtonBaseHostMock"
Cohesion: 0.15
Nodes (3): ButtonBaseAbstractHost, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "render"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "frames"
Cohesion: 0.11
Nodes (7): frames(), record(), _changed(), _story(), TestMotion, _draw(), SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.22
Nodes (11): _arguments(), _code(), _description(), _is_support_type(), parameters(), signals(), support_type(), support_types() (+3 more)

### Community 87 - "DSTable"
Cohesion: 0.05
Nodes (7): DSTable, big_table(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 91 - "TestHoverable"
Cohesion: 0.18
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_pixmap"
Cohesion: 0.08
Nodes (5): load(), TestImageBlank, TestImagePadded, TestImageSized, TestImageSources

### Community 97 - "DSBarChart"
Cohesion: 0.05
Nodes (8): _check_mode(), DSBarChart, _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, DSBarChartStyle, TestDSBarChartItem, TestDSBarChartStyle

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 102 - "dataclasses"
Cohesion: 0.04
Nodes (7): _DSBarChartGeometry, _status_icon(), _DSNoticeLayout, _DSWidgetSlot, DSShadowConfig, DSStatusType, TestPaletteRole

### Community 105 - "DSButton"
Cohesion: 0.07
Nodes (5): DSButton, build(), TestButtonIdentifier, _press(), _button()

### Community 106 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "pyqt6_qtwidgets"
Cohesion: 0.07
Nodes (4): _check_mode(), _check_mode(), DSSizeMode, DSShimmerAnimation

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "components/tables/table.py"
Cohesion: 0.04
Nodes (20): _DSBand, _DSSlot, as_badge(), band_style(), cell_text(), column_style(), header_font(), header_height() (+12 more)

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

### Community 118 - "make_loading"
Cohesion: 0.18
Nodes (6): advance(), make_loading(), build(), movie_of(), TestLoadingIdentifier, TestLoadingPlayback

### Community 119 - "DSDialogModel"
Cohesion: 0.11
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 120 - "DSSidebar"
Cohesion: 0.19
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "DSTableColumn"
Cohesion: 0.15
Nodes (5): DSTableColumn, make(), table(), TestTableColumnStyle, TestTableWidgetCells

### Community 125 - "DSScrollArea"
Cohesion: 0.13
Nodes (4): DSScrollArea, DSScrollBar, TestScrollAreaBuild, _scroll_area()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "render"
Cohesion: 0.21
Nodes (4): TestDSProgressBarPainting, TestDSProgressBarShimmer, close(), render()

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 132 - "on_modal"
Cohesion: 0.20
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (8): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target(), positions(), shimmer(), target()

### Community 136 - "DSAnimation"
Cohesion: 0.15
Nodes (4): DSAnimation, from_bytes(), from_file(), parent()

### Community 137 - "DSCollapsibleCard"
Cohesion: 0.10
Nodes (5): DSCollapsibleCard, _card(), _disabled(), _fields(), _with_icon()

### Community 139 - "make"
Cohesion: 0.20
Nodes (3): any_field(), make(), TestInputBase

### Community 140 - "animated_bytes"
Cohesion: 0.22
Nodes (4): color_of(), TestAnimationMovie, TestAnimationSources, animated_bytes()

### Community 142 - "DSNoticeLink"
Cohesion: 0.21
Nodes (3): DSNoticeLink, TestNoticeLink, _links()

### Community 144 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 147 - "inputs/test_read_only.py"
Cohesion: 0.13
Nodes (10): border(), clipboard(), closest(), field(), fill(), focus(), has_ring(), has_text_in() (+2 more)

### Community 148 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

### Community 153 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "test_image.py"
Cohesion: 0.18
Nodes (6): png_path(), search(), source(), TestImageCache, TestImageTinted, ink()

### Community 156 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 159 - "ReadOnlyHostSpy"
Cohesion: 0.15
Nodes (3): ReadOnlyHostSpy, host(), TestReadOnlyMixin

### Community 161 - "message_of"
Cohesion: 0.17
Nodes (6): foreground(), build(), message_of(), shown_message(), TestInputBaseHelpText, TestInputBaseStatusImage

### Community 163 - "snapshot.py"
Cohesion: 0.04
Nodes (20): _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), _public_widgets(), TestSnapshotCoverage (+12 more)

### Community 166 - "make"
Cohesion: 0.10
Nodes (8): bounds(), is_blue(), is_red(), make(), build(), shown(), TestLabel, TestLabelImage

### Community 168 - ".from_icon"
Cohesion: 0.17
Nodes (3): TestImageBuild, TestImageResolved, _icon_label()

### Community 171 - "story_code.py"
Cohesion: 0.10
Nodes (8): with_imports(), story_code(), TestWithImports, _run(), _story(), TestStoryCode, _with_code(), build()

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 173 - "members"
Cohesion: 0.22
Nodes (5): _lineage(), Members, members(), _signal_value(), TestMembers

### Community 176 - "test_build.py"
Cohesion: 0.13
Nodes (9): unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts, TestUnfinished (+1 more)

### Community 179 - "SignalRecorderMock"
Cohesion: 0.13
Nodes (5): _header(), TestCollapsibleCardFocusRing, TestCollapsibleCardInteraction, TestCollapsibleCardState, SignalRecorderMock

### Community 181 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 182 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 184 - "test_api.py"
Cohesion: 0.27
Nodes (3): _row(), TestParameters, TestSupportTypes

### Community 185 - "test_sidebar.py"
Cohesion: 0.22
Nodes (6): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette

### Community 187 - "test_notice.py"
Cohesion: 0.13
Nodes (10): _click_across(), _document(), _lines(), _link_colors(), _links_label(), TestNoticeBackground, TestNoticeHeight, TestNoticeLinkActivation (+2 more)

### Community 188 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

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
Cohesion: 0.17
Nodes (3): label_of(), TestLoadingLayout, TestLoadingText

### Community 199 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 203 - "llms_preprocess.py"
Cohesion: 0.43
Nodes (4): _board(), _item(), _labels(), preprocess()

### Community 205 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 207 - "identifiers.py"
Cohesion: 0.29
Nodes (4): _loading(), build(), _moving(), loading_animation()

### Community 210 - "DSImage"
Cohesion: 0.05
Nodes (5): DSAvatar, _DSIconSpec, DSImage, _DSImageConfig, TestAvatarIdentifier

### Community 211 - "test_scroll_bar.py"
Cohesion: 0.38
Nodes (3): send_enter(), send_leave(), TestScrollBarHover

### Community 212 - "scrolling.py"
Cohesion: 0.28
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 231 - "test_table.py"
Cohesion: 0.07
Nodes (9): columns(), build(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTablePalette (+1 more)

### Community 237 - "_build"
Cohesion: 0.50
Nodes (5): _accent_palette(), _build(), build(), _build_constrained(), build()

### Community 239 - "_fonts.py"
Cohesion: 0.22
Nodes (4): DSFontFamilyToken, load_fonts(), _fonts(), TestLoadFonts

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1625 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **103 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSIdentifiable`, `render`, `DSDialog`, `make`, `_DSTableModel`, `ink_bounds`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `DSOption`, `render`, `.__init__`, `TestCheckbox`, `DSSectionHeader`, `make`, `_DSNavItemButton`, `DSSegmented`, `message_of`, `DSInputType`, `make`, `DSDialogAction`, `with_alpha`, `DSStatCard`, `make`, `DSBadgeSize`, `DSCircle`, `DSInputGroup`, `.dark_brand`, `test_notice.py`, `foundation_pages.py`, `DSLabel`, `DSLoading`, `_DSRowDelegate`, `SizedWidgetStub`, `make`, `label_of`, `make_notice`, `DSDetailList`, `DSImageLabel`, `TestPaletteable`, `buttons/__init__.py`, `DSContainer`, `DSDateInput`, `DSImage`, `.__init__`, `.add_group`, `frames`, `DSTable`, `_DSSegmentButton`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `DSBarChart`, `_DSInputFrame`, `DSBadge`, `Hashable`, `dataclasses`, `test_table.py`, `TestStatusType`, `pyqt6_qtwidgets`, `components/tables/table.py`, `test_tabs.py`, `DSScrollArea`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 84 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 84 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.10052910052910052 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSInputBase`, `DSIdentifiable`, `DSButtonBase`, `DSDialog`, `DSCollapsibleCard`, `ink_bounds`, `tokens/__init__.py`, `_Writer`, `_DSNavItemButton`, `make`, `.from_icon`, `DSPalette`, `DSAvatarProfile`, `components/__init__.py`, `DSNotice`, `DSLabel`, `DSImageLabel`, `buttons/__init__.py`, `ButtonBaseHostMock`, `DSDateInput`, `_DSCollapsibleHeader`, `.from_pixmap`, `dataclasses`, `DSButton`, `DSSidebar`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSIdentifiable` be split into smaller, more focused modules?**
  _Cohesion score 0.07777777777777778 - nodes in this community are weakly interconnected._