# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 303 files · ~109,972 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4920 nodes · 11001 edges · 247 communities (130 shown, 117 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 839 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `08224271`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- pyqt6_qtcore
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
- render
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
- TestButtonText
- llms.py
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
- TestDSProgressBarShimmer
- DSDialogAction
- components/__init__.py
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
- make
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
- make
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
- test_base.py
- test_bar_chart.py
- DSDateInput
- motion.py
- test_selectable.py
- api.py
- LoadingHandlerSpy
- DSTable
- _DSSegmentButton
- TestTableWidgetFactory
- TestHoverable
- make
- make_empty
- .from_file
- _DSCheckboxItem
- _DSSearchDelegate
- DSBarChartItem
- _DSSegmentLayout
- DSBadge
- make_rows
- re
- TestStatusType
- DSButton
- ds_apply_part_name
- TestStyleRole
- pyqt6_qtwidgets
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
- stories/tables/table.py
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_progress_bar.py
- TestSidebarSelection
- recheck
- on_modal
- mocks/__init__.py
- DSButtonBase
- ComponentPages
- DSAnimation
- .from_accent
- DSDigitSpec
- __main__.py
- test_animation.py
- _DSLoopAnimation
- ds_paint_bar
- .test_buttons_match_reference_option_rects_at_every_width
- TestPaletteable
- .__init__
- _DSShadowBackdrop
- inputs/test_read_only.py
- make_avatar
- TestSlideAnimation
- _Clock
- DSOption
- DSIconLabel
- test_widget_slot.py
- DSScrollArea
- steps
- .initials
- TestSegmentedIndicator
- DSReadOnly
- message_of
- TestBlinkAnimation
- snapshot.py
- DSDetailRow
- DSInputType
- make
- .from_icon
- _DSWidgetSlot
- MC Design System
- test_story_code.py
- test_input_mask.py
- with_imports
- TestShimmerAnimation
- test_colors.py
- test_build.py
- component_slug
- SignalRecorderMock
- make
- release.yml
- site
- TestTableIdentifier
- test_sidebar.py
- .dark_brand
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- TestPaletteDefaults
- test_icon_size.py
- publish
- _DSRowDelegate
- TestContainer
- make
- permissions
- label_of
- TestDSDetailListIdentifier
- .from_pixmap
- _paint
- environment
- images.py
- env
- TestSidebarItems
- stories/dialogs/dialog.py
- states.py
- .__init__
- test_size_mode.py
- _DSMovieFrame
- InsetBevelStyleMock
- TestSegmentedRequiredSelection
- DSBlinkAnimation
- DSSlideAnimation
- TestDSDialogActionRole
- HoverableHostSpy
- _DSInputFrame
- _DSDateEdit
- stories/indicators/progress_bar.py
- TestTableDecoration
- test_table.py
- _TextMarginStyle
- TestBadgeBorder
- TestDSProgressBarIdentifier
- stories/buttons/button.py
- _DSPalette
- TestCellKind
- TestDSBarChartIdentifier
- TestContainerIdentifier
- stories/feedback/notice.py
- TestTextStyle
- TestMaskable

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 195 edges
2. `DSButton` - 79 edges
3. `DSImage` - 76 edges
4. `qss_color()` - 69 edges
5. `DSSelectInput` - 61 edges
6. `DSIdentifiable` - 56 edges
7. `DSTextInput` - 54 edges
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

## Communities (247 total, 117 thin omitted)

### Community 1 - "pyqt6_qtcore"
Cohesion: 0.05
Nodes (10): DSImageable, _calendar_qss(), DSPaletteable, DSIdentifiable, DSIdentifierPart, ds_set_style_role(), ds_style_selector(), DSStyleRole (+2 more)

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
Cohesion: 0.08
Nodes (9): slug(), write_components(), ComponentDoc, parse(), TestParse, site(), TestCatalog, TestComponentPages (+1 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (3): DSDialog, build(), TestDialogIdentifier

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

### Community 14 - "render"
Cohesion: 0.11
Nodes (6): _changed_bounds(), _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (19): _ink_center(), _measure_ink_center(), _status_icon(), glyph(), paint_icon(), paint_drop_icon(), DSColorTokens, with_alpha() (+11 more)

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
Cohesion: 0.12
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 25 - "TestButtonText"
Cohesion: 0.14
Nodes (8): _advance(), _assert_underlined(), _enter(), _show_idle(), shown(), _strongest_color(), TestButtonText, text_button()

### Community 26 - "llms.py"
Cohesion: 0.11
Nodes (12): broken(), describe(), _missing_copy(), _paths(), plugin(), _read(), _wrong_pointers(), _broken() (+4 more)

### Community 27 - "wiki.py"
Cohesion: 0.09
Nodes (12): call(), clone(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki() (+4 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.07
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "DSSectionHeader"
Cohesion: 0.13
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 33 - "make"
Cohesion: 0.09
Nodes (3): make(), TestButton, build()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.09
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.16
Nodes (10): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+2 more)

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 39 - "DSDialogAction"
Cohesion: 0.17
Nodes (6): DSDialogAction, make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "components/__init__.py"
Cohesion: 0.04
Nodes (3): DSContainerStyle, DSDialogActionRole, image_widget()

### Community 41 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "_DSTableSizing"
Cohesion: 0.08
Nodes (3): _DSLazyCells, text_width(), _DSTableSizing

### Community 46 - "DSPalette"
Cohesion: 0.04
Nodes (14): _make_divider(), _style_divider(), ds_scrollbar_style(), _orientation_style(), _DSSlot, _DSHeader, _DSTableView, _view_qss() (+6 more)

### Community 47 - "DSStatCard"
Cohesion: 0.12
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (14): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, TestAreaInputIdentifier (+6 more)

### Community 50 - "DSAvatarProfile"
Cohesion: 0.13
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "make"
Cohesion: 0.20
Nodes (3): any_field(), make(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSStory"
Cohesion: 0.10
Nodes (4): _story(), DSMotionStory, DSStory, DSStoryState

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (3): DSNotice, TestNoticeIdentifier, _notice()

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
Cohesion: 0.10
Nodes (3): DSLabel, TestLabelIdentifier, _icon_label()

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.09
Nodes (9): pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff(), _relative() (+1 more)

### Community 67 - "standardize"
Cohesion: 0.10
Nodes (19): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+11 more)

### Community 68 - "make_notice"
Cohesion: 0.15
Nodes (4): make_notice(), build(), TestNotice, TestNoticeTrailing

### Community 69 - "DSStatusBar"
Cohesion: 0.11
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "test_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, _rewarm_icon_font(), TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.13
Nodes (5): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, identified_dialog()

### Community 75 - "buttons/__init__.py"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 78 - "TestIdentifiable"
Cohesion: 0.06
Nodes (11): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock (+3 more)

### Community 79 - "test_base.py"
Cohesion: 0.16
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "test_bar_chart.py"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.13
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "motion.py"
Cohesion: 0.10
Nodes (6): frames(), record(), _changed(), _story(), TestMotion, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "LoadingHandlerSpy"
Cohesion: 0.12
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 87 - "DSTable"
Cohesion: 0.06
Nodes (7): DSTable, big_table(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_file"
Cohesion: 0.13
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 97 - "DSBarChartItem"
Cohesion: 0.06
Nodes (5): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 103 - "re"
Cohesion: 0.14
Nodes (7): _board(), _item(), _labels(), preprocess(), TestPreprocess, _items(), TestComponentDocs

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (5): DSButton, build(), TestButtonIdentifier, _press(), _button()

### Community 106 - "ds_apply_part_name"
Cohesion: 0.08
Nodes (4): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments()

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "components/tables/table.py"
Cohesion: 0.03
Nodes (30): _check_mode(), DSBarChart, _DSBarChartGeometry, DSBarChartStyle, create(), _check_mode(), _DSBand, _DSTableCells (+22 more)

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
Cohesion: 0.22
Nodes (4): make_loading(), movie_of(), TestLoadingIdentifier, TestLoadingPlayback

### Community 120 - "DSSidebar"
Cohesion: 0.21
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "DSTableColumn"
Cohesion: 0.15
Nodes (5): DSTableColumn, make(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 125 - "stories/tables/table.py"
Cohesion: 0.09
Nodes (12): _hover_month(), _hover_last(), _actions_cell(), _hover_second_row(), _widget_cells(), focus(), hover(), _drag() (+4 more)

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "mocks/__init__.py"
Cohesion: 0.09
Nodes (10): TestImageable, CallbackRecorderMock, FontDatabaseMock, MethodSpy, alphas(), blink(), target(), positions() (+2 more)

### Community 136 - "DSAnimation"
Cohesion: 0.12
Nodes (8): DSAnimation, build(), from_bytes(), from_file(), _loading(), build(), _moving(), loading_animation()

### Community 139 - "__main__.py"
Cohesion: 0.08
Nodes (13): without_images(), _colors(), _swatches(), _type_sample(), _typography(), write_foundations(), _check_fonts(), _config() (+5 more)

### Community 140 - "test_animation.py"
Cohesion: 0.16
Nodes (5): color_of(), parent(), TestAnimationMovie, TestAnimationSources, animated_bytes()

### Community 144 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 147 - "inputs/test_read_only.py"
Cohesion: 0.13
Nodes (10): border(), clipboard(), closest(), field(), fill(), focus(), has_ring(), has_text_in() (+2 more)

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "DSOption"
Cohesion: 0.09
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 153 - "DSIconLabel"
Cohesion: 0.12
Nodes (4): DSIconLabel, icon_font(), TestIconLabel, TestIconLabelIdentifier

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "DSScrollArea"
Cohesion: 0.07
Nodes (10): DSScrollArea, ds_scrollbar_setup(), DSScrollBar, TestScrollAreaBuild, TestScrollAreaPalette, send_enter(), send_leave(), TestScrollBarHover (+2 more)

### Community 156 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 159 - "DSReadOnly"
Cohesion: 0.09
Nodes (4): DSReadOnly, ReadOnlyHostSpy, host(), TestReadOnlyMixin

### Community 161 - "message_of"
Cohesion: 0.17
Nodes (6): foreground(), build(), message_of(), shown_message(), TestInputBaseHelpText, TestInputBaseStatusImage

### Community 163 - "snapshot.py"
Cohesion: 0.08
Nodes (15): build(), add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), TestSelectStoryIds (+7 more)

### Community 166 - "make"
Cohesion: 0.10
Nodes (8): bounds(), is_blue(), is_red(), make(), build(), shown(), TestLabel, TestLabelImage

### Community 168 - ".from_icon"
Cohesion: 0.09
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, ink()

### Community 171 - "test_story_code.py"
Cohesion: 0.24
Nodes (5): story_code(), _draw(), _story(), TestStoryCode, _with_code()

### Community 173 - "with_imports"
Cohesion: 0.18
Nodes (4): with_imports(), TestWithImports, _run(), build()

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 175 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 176 - "test_build.py"
Cohesion: 0.12
Nodes (10): _build(), unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts (+2 more)

### Community 178 - "component_slug"
Cohesion: 0.14
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 179 - "SignalRecorderMock"
Cohesion: 0.21
Nodes (5): boxes(), emitted(), Flag, group(), SignalRecorderMock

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

### Community 207 - "stories/dialogs/dialog.py"
Cohesion: 0.29
Nodes (5): _confirm(), _form(), _form_error(), _notice(), _submit()

### Community 231 - "test_table.py"
Cohesion: 0.07
Nodes (9): columns(), rows(), table(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHighlight, TestTableHover (+1 more)

### Community 237 - "stories/buttons/button.py"
Cohesion: 0.39
Nodes (6): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1571 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **117 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `pyqt6_qtcore`, `test_progress_bar.py`, `DSDialog`, `.from_accent`, `__main__.py`, `render`, `TestPaletteable`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `DSOption`, `TestButtonText`, `DSScrollArea`, `TestCheckbox`, `DSSectionHeader`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSDetailRow`, `DSInputType`, `TestDSProgressBarShimmer`, `DSDialogAction`, `components/__init__.py`, `message_of`, `make`, `.__init__`, `DSStatCard`, `make`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `.__init__`, `DSNotice`, `.dark_brand`, `TestPaletteDefaults`, `DSLabel`, `DSLoading`, `_DSRowDelegate`, `make`, `label_of`, `make_notice`, `.__init__`, `DSEmptyState`, `buttons/__init__.py`, `DSContainer`, `DSDateInput`, `.__init__`, `motion.py`, `_DSSegmentButton`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `_DSInputFrame`, `DSBadge`, `Hashable`, `test_table.py`, `TestStatusType`, `ds_apply_part_name`, `pyqt6_qtwidgets`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 77 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 77 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.10052910052910052 - nodes in this community are weakly interconnected._
- **Why does `DSButton` connect `DSButton` to `pyqt6_qtcore`, `DSButtonBase`, `DSDialog`, `tokens/__init__.py`, `DSLoadingHandler`, `TestButtonText`, `DSImage`, `DSSectionHeader`, `components/__init__.py`, `SignalRecorderMock`, `DSInputGroup`, `.test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor`, `test_input_group.py`, `DSEmptyState`, `buttons/__init__.py`, `TestIdentifiable`, `states.py`, `make_empty`, `pyqt6_qtwidgets`, `stories/feedback/notice.py`, `TestInputGroupSubmit`, `stories/tables/table.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `DSButton` (e.g. with `DSButtonState` and `DSButtonVisualState`) actually correct?**
  _`DSButton` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Should `pyqt6_qtcore` be split into smaller, more focused modules?**
  _Cohesion score 0.05446907141822396 - nodes in this community are weakly interconnected._