# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 306 files · ~112,685 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 5006 nodes · 11284 edges · 246 communities (127 shown, 119 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 862 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f2750b98`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- tokens/__init__.py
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
- render
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- pyqt6_qtgui
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- TestButtonText
- re
- __main__.py
- TestSelectInputSearch
- DSImage
- TestCheckbox
- components/__init__.py
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- test_select_input.py
- TestDSProgressBar
- make_dialog
- values.py
- TestMaskHandler
- DSSelectable
- bump
- DSStatusType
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
- DSStory
- DSNotice
- test_loading.py
- ink_color
- test_input_group.py
- DSLabel
- DSLoading
- DSDialogAction
- make
- TestInputMask
- SnapshotReport
- standardize
- make_notice
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- mocks/__init__.py
- _DSTableCells
- buttons/__init__.py
- make_profile
- DSContainer
- TestIdentifiable
- test_base.py
- test_bar_chart.py
- DSDateInput
- frames
- test_selectable.py
- api.py
- DSBarChartItem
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
- make_rows
- components/containers/container.py
- inspect
- TestStatusType
- DSButton
- test_package.py
- test_style_role.py
- pyqt6_qtcore
- masks/types.py
- TestIcon
- metrics.py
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
- stories/inputs/area_input.py
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_progress_bar.py
- TestSidebarSelection
- recheck
- .message
- pytest
- DSButtonBase
- ComponentPages
- DSAnimation
- .from_accent
- DSDigitSpec
- _DSBarChartCanvas
- test_animation.py
- _DSTableModel
- DSNoticeLink
- .test_buttons_match_reference_option_rects_at_every_width
- test_paletteable.py
- .__init__
- _DSShadowBackdrop
- inputs/test_read_only.py
- make_avatar
- TestSlideAnimation
- _Clock
- DSOption
- test_dialog.py
- _DSWidgetSlot
- steps
- .initials
- TestSegmentedIndicator
- DSReadOnly
- make
- TestBlinkAnimation
- snapshot.py
- DSDetailRow
- DSInputValidator
- make
- _DSBand
- .from_icon
- make
- MC Design System
- test_story_code.py
- test_input_mask.py
- DSInputType
- TestShimmerAnimation
- test_colors.py
- test_build.py
- test_snapshot_coverage.py
- SignalRecorderMock
- test_status_bar.py
- release.yml
- site
- TestTableIdentifier
- select_story_ids
- test_sidebar.py
- .dark_brand
- test_notice.py
- stories/tables/table.py
- test_icon_size.py
- publish
- _DSRowDelegate
- TestContainer
- make
- permissions
- label_of
- TestDSDetailListIdentifier
- .__init__
- ds_paint_bar
- environment
- images.py
- env
- TestSidebarItems
- DSBarChartStyle
- states.py
- .__init__
- QPixmap
- is_running
- scrolling.py
- _DSNoticeLayout
- _DSMovieFrame
- DSSizeMode
- TestSegmentedRequiredSelection
- DSBlinkAnimation
- dialogs/test_types.py
- HoverableHostSpy
- _DSInputFrame
- _DSDateEdit
- stories/indicators/progress_bar.py
- test_palette_role.py
- TestTableDecoration
- test_table.py
- test_badge.py
- TestDSProgressBarIdentifier
- stories/buttons/button.py
- DSPaletteRole
- test_cell_kind.py
- TestDSBarChartIdentifier
- TestContainerIdentifier
- test_text_style.py
- test_maskable.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 197 edges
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
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/helpers/masks/test_mask_handler.py → src/mc_designsystem/components/inputs/text_input.py

## Import Cycles
- None detected.

## Communities (246 total, 119 thin omitted)

### Community 1 - "tokens/__init__.py"
Cohesion: 0.05
Nodes (10): _DSBarChartGeometry, DSPaletteable, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart (+2 more)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.05
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "on_modal"
Cohesion: 0.15
Nodes (7): click(), form(), TestDSDialogGrowingContent, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock, on_modal()

### Community 6 - "component_pages.py"
Cohesion: 0.06
Nodes (11): slug(), write_components(), ComponentDoc, parse(), with_imports(), TestParse, TestWithImports, TestBuild (+3 more)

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
Nodes (11): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _error_icon(), _filled(), _focus_editor(), _help_text() (+3 more)

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "render"
Cohesion: 0.13
Nodes (4): _is_light(), render(), TestButtonPainting, TestButtonTextElision

### Community 18 - "pyqt6_qtgui"
Cohesion: 0.05
Nodes (11): _ink_center(), _measure_ink_center(), DSIconLabel, glyph(), icon_font(), paint_icon(), paint_drop_icon(), _DSCompleter (+3 more)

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
Cohesion: 0.14
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 25 - "TestButtonText"
Cohesion: 0.10
Nodes (10): _advance(), _assert_underlined(), _changed_bounds(), _enter(), _show_idle(), shown(), _strongest_color(), TestButtonText (+2 more)

### Community 26 - "re"
Cohesion: 0.08
Nodes (18): broken(), describe(), _missing_copy(), _paths(), plugin(), _board(), _item(), _labels() (+10 more)

### Community 27 - "__main__.py"
Cohesion: 0.05
Nodes (23): without_images(), _colors(), _swatches(), _type_sample(), _typography(), write_foundations(), _check_fonts(), _config() (+15 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.05
Nodes (6): DSDialogActionRole, DSImage, DSImageLabel, DSImageable, DSIconSize, TestImageLabel

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "components/__init__.py"
Cohesion: 0.09
Nodes (5): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, TestSizeMode, _header()

### Community 33 - "make"
Cohesion: 0.09
Nodes (3): make(), TestButton, build()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.09
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.13
Nodes (5): labels(), make_dialog(), build(), TestDSDialogContentAndActions, TestDSDialogHeader

### Community 41 - "TestMaskHandler"
Cohesion: 0.13
Nodes (7): cursor(), key(), make(), build(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 44 - "DSStatusType"
Cohesion: 0.05
Nodes (8): _status_icon(), DSColorTokens, _DSPalette, with_alpha(), DSIconStyle, _token(), DSStatusType, TestPaletteDerived

### Community 46 - "DSPalette"
Cohesion: 0.03
Nodes (27): _calendar_qss(), _make_divider(), _style_divider(), DSScrollArea, ds_scrollbar_setup(), ds_scrollbar_style(), DSScrollBar, _orientation_style() (+19 more)

### Community 47 - "DSStatCard"
Cohesion: 0.13
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (15): _check_mode(), _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput (+7 more)

### Community 50 - "DSAvatarProfile"
Cohesion: 0.13
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "_show"
Cohesion: 0.24
Nodes (5): _rect(), _show(), TestNoticeIconAlignment, _text_label(), SizedWidgetStub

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
Cohesion: 0.07
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 58 - "test_loading.py"
Cohesion: 0.13
Nodes (9): advance(), box_of(), flush_deleted(), own_painting(), painted_area(), solid(), TestLoadingAnimation, TestLoadingBox (+1 more)

### Community 59 - "ink_color"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.12
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.10
Nodes (3): DSLabel, TestLabelIdentifier, _icon_label()

### Community 64 - "make"
Cohesion: 0.20
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.11
Nodes (7): pytest_collection_modifyitems(), pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "standardize"
Cohesion: 0.10
Nodes (19): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+11 more)

### Community 68 - "make_notice"
Cohesion: 0.14
Nodes (4): make_notice(), small_text(), TestNotice, TestNoticeTrailing

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.08
Nodes (6): DSEmptyState, _style_for(), build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "mocks/__init__.py"
Cohesion: 0.08
Nodes (9): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, FontDatabaseMock, TestReadAsset, _rewarm_icon_font(), TestFontFamily (+1 more)

### Community 75 - "buttons/__init__.py"
Cohesion: 0.09
Nodes (5): DSButtonType, DSButtonWidth, load(), _button_row(), _warning()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "test_base.py"
Cohesion: 0.14
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "test_bar_chart.py"
Cohesion: 0.22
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
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "DSBarChartItem"
Cohesion: 0.15
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.18
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_pixmap"
Cohesion: 0.08
Nodes (5): load(), TestImageBlank, TestImagePadded, TestImageSized, TestImageSources

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "components/containers/container.py"
Cohesion: 0.15
Nodes (3): DSContainerStyle, DSShadowConfig, DSShadows

### Community 105 - "DSButton"
Cohesion: 0.07
Nodes (5): DSButton, build(), TestButtonIdentifier, _press(), _button()

### Community 106 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 107 - "test_style_role.py"
Cohesion: 0.18
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "pyqt6_qtcore"
Cohesion: 0.04
Nodes (6): text_color(), DSCellKind, DSTableRow, _DSLoopAnimation, DSShimmerAnimation, DSSlideAnimation

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "metrics.py"
Cohesion: 0.08
Nodes (14): as_badge(), band_style(), cell_text(), column_style(), header_font(), header_height(), line_height(), pad_left() (+6 more)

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

### Community 118 - "make_loading"
Cohesion: 0.22
Nodes (4): make_loading(), movie_of(), TestLoadingIdentifier, TestLoadingPlayback

### Community 120 - "DSSidebar"
Cohesion: 0.18
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "DSTableColumn"
Cohesion: 0.13
Nodes (5): DSTableColumn, make(), build(), TestTableColumnStyle, TestTableWidgetCells

### Community 125 - "stories/inputs/area_input.py"
Cohesion: 0.13
Nodes (6): _hover_month(), _hover_last(), _hover_second_row(), focus(), hover(), DSPendingStory

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_progress_bar.py"
Cohesion: 0.10
Nodes (7): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarShimmer, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "pytest"
Cohesion: 0.12
Nodes (10): CallbackRecorderMock, alphas(), blink(), target(), positions(), shimmer(), target(), positions() (+2 more)

### Community 136 - "DSAnimation"
Cohesion: 0.12
Nodes (8): DSAnimation, build(), from_bytes(), from_file(), _loading(), build(), _moving(), loading_animation()

### Community 140 - "test_animation.py"
Cohesion: 0.16
Nodes (5): color_of(), parent(), TestAnimationMovie, TestAnimationSources, animated_bytes()

### Community 142 - "DSNoticeLink"
Cohesion: 0.21
Nodes (3): DSNoticeLink, TestNoticeLink, _links()

### Community 144 - "test_paletteable.py"
Cohesion: 0.11
Nodes (6): image_widget(), TestImageable, palette_case(), make(), TestPaletteable, MethodSpy

### Community 147 - "inputs/test_read_only.py"
Cohesion: 0.13
Nodes (10): border(), clipboard(), closest(), field(), fill(), focus(), has_ring(), has_text_in() (+2 more)

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 152 - "DSOption"
Cohesion: 0.12
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 153 - "test_dialog.py"
Cohesion: 0.17
Nodes (5): build(), form_with(), TestDSDialogActionPalette, TestDSDialogTestSupport, TestDSDialogWidth

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 156 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 159 - "DSReadOnly"
Cohesion: 0.09
Nodes (4): DSReadOnly, ReadOnlyHostSpy, host(), TestReadOnlyMixin

### Community 161 - "make"
Cohesion: 0.11
Nodes (9): any_field(), foreground(), make(), build(), message_of(), shown_message(), TestInputBase, TestInputBaseHelpText (+1 more)

### Community 163 - "snapshot.py"
Cohesion: 0.07
Nodes (15): build(), add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), repo() (+7 more)

### Community 166 - "make"
Cohesion: 0.10
Nodes (9): bounds(), is_blue(), is_red(), make(), build(), shown(), TestLabel, TestLabelImage (+1 more)

### Community 168 - ".from_icon"
Cohesion: 0.09
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, ink()

### Community 171 - "test_story_code.py"
Cohesion: 0.16
Nodes (7): story_code(), _run(), _story(), TestStoryCode, _with_code(), build(), component_slug()

### Community 175 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 176 - "test_build.py"
Cohesion: 0.11
Nodes (11): _build(), unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts (+3 more)

### Community 179 - "SignalRecorderMock"
Cohesion: 0.23
Nodes (3): _click_across(), TestNoticeLinkActivation, SignalRecorderMock

### Community 181 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 182 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 185 - "test_sidebar.py"
Cohesion: 0.13
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarHeader, TestSidebarPalette

### Community 187 - "test_notice.py"
Cohesion: 0.17
Nodes (8): _document(), _lines(), _link_colors(), _links_label(), TestNoticeBackground, TestNoticeHeight, TestNoticeLinks, _visible_text()

### Community 188 - "stories/tables/table.py"
Cohesion: 0.31
Nodes (7): _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table(), _widget_cells()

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

### Community 200 - "ds_paint_bar"
Cohesion: 0.16
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 205 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 212 - "scrolling.py"
Cohesion: 0.32
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 223 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 231 - "test_table.py"
Cohesion: 0.06
Nodes (10): columns(), rows(), table(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHighlight, TestTableHover (+2 more)

### Community 237 - "stories/buttons/button.py"
Cohesion: 0.39
Nodes (6): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of()

### Community 239 - "DSPaletteRole"
Cohesion: 0.07
Nodes (6): DSFontFamily, DSFontFamilyToken, DSPaletteRole, DSTextStyle, DSTypographyToken, DSTypographyTokens

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1582 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **119 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `tokens/__init__.py`, `test_progress_bar.py`, `DSDialog`, `.from_accent`, `_DSTableModel`, `render`, `test_paletteable.py`, `.__init__`, `pyqt6_qtgui`, `make_avatar`, `DSOption`, `TestButtonText`, `test_dialog.py`, `.__init__`, `__main__.py`, `DSImage`, `TestCheckbox`, `components/__init__.py`, `make`, `make`, `DSSegmented`, `make`, `values.py`, `DSStatusType`, `DSInputType`, `DSAreaInput`, `make`, `DSBadgeSize`, `DSCircle`, `DSInputGroup`, `DSNotice`, `.dark_brand`, `test_notice.py`, `DSLabel`, `DSLoading`, `_DSRowDelegate`, `TestContainer`, `DSDialogAction`, `make`, `label_of`, `make_notice`, `DSDetailList`, `.__init__`, `DSEmptyState`, `.__init__`, `buttons/__init__.py`, `DSDateInput`, `.__init__`, `frames`, `_DSSegmentButton`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `_DSInputFrame`, `DSBadge`, `Hashable`, `test_palette_role.py`, `components/containers/container.py`, `test_table.py`, `TestStatusType`, `pyqt6_qtcore`, `DSPaletteRole`, `metrics.py`, `test_tabs.py`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 79 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 79 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.10052910052910052 - nodes in this community are weakly interconnected._
- **Why does `DSTabs` connect `DSTabs` to `tokens/__init__.py`, `pyqt6_qtcore`, `.__init__`, `DSSelectorBase`, `TestTabsNative`, `.paintEvent`, `DSOption`, `.minimumSizeHint`, `stories/inputs/area_input.py`, `components/__init__.py`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `DSButton` (e.g. with `DSButtonState` and `DSButtonVisualState`) actually correct?**
  _`DSButton` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Should `tokens/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04700061842918986 - nodes in this community are weakly interconnected._