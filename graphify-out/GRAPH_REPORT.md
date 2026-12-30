# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 295 files · ~104,124 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4722 nodes · 10441 edges · 248 communities (130 shown, 118 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 792 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c8dcdbbd`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- helpers/__init__.py
- release-type
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- snapshot.py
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
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- dialogs/__init__.py
- llms.py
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
- TestDSProgressBar
- DSDialogAction
- with_alpha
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
- DSScrollArea
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- test_loading.py
- render
- test_input_group.py
- DSLabel
- DSLoading
- .from_icon
- make
- TestInputMask
- SnapshotReport
- standardize
- test_build.py
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- load_fonts
- DSDialogModel
- buttons/__init__.py
- make_profile
- DSContainer
- TestIdentifiable
- ButtonBaseHostMock
- test_bar_chart.py
- DSDateInput
- test_story_code.py
- test_selectable.py
- api.py
- LoadingHandlerSpy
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
- _fonts.py
- make_rows
- component_slug
- inspect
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
- test_progress_bar.py
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- SignalRecorderMock
- TestSidebarSelection
- recheck
- on_modal
- mocks/__init__.py
- DSButtonBase
- DSStory
- DSAnimation
- component_pages.py
- DSDigitSpec
- test_package.py
- test_animation.py
- _DSLoopAnimation
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- TestPaletteable
- .__init__
- _DSShadowBackdrop
- DSSizeMode
- make_avatar
- TestSlideAnimation
- _Clock
- pyqt6_qtwidgets
- DSIconLabel
- _DSWidgetSlot
- DSScrollBar
- steps
- .initials
- TestSegmentedIndicator
- charts/types.py
- _DSTableCells
- TestBlinkAnimation
- conftest.py
- DSDetailRow
- DSInputType
- make
- TestSidebarHeader
- test_image.py
- make
- MC Design System
- _DSBarChartCanvas
- masks/types.py
- DSTableRow
- TestShimmerAnimation
- .test_qss_color
- __main__.py
- stories/inputs/text_input.py
- DSBarChartItem
- test_status_bar.py
- release.yml
- site
- test_sidebar.py
- _DSTableModel
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- test_area_input.py
- test_icon_size.py
- publish
- _DSRowDelegate
- TestContainer
- test_date_input.py
- permissions
- label_of
- TestDSDetailListIdentifier
- story_code
- ds_paint_bar
- environment
- llms_preprocess.py
- env
- TestSidebarItems
- parse
- .__init__
- components/cards/stat_card.py
- .dark_brand
- TestTableDecoration
- test_size_mode.py
- is_running
- TestTableColumns
- TestSegmentedRequiredSelection
- stories/buttons/button.py
- stories/tables/table.py
- DSBlinkAnimation
- DSSlideAnimation
- dialogs/test_types.py
- HoverableHostSpy
- _DSInputFrame
- _DSDateEdit
- _DSAreaEdit
- test_table.py
- .test_typing_past_maximum_is_locked
- test_maskable.py
- _DSPalette
- TestDSBarChartIdentifier
- TestDSProgressBarIdentifier
- TestCellKind
- TestTextStyle
- _DSCompleter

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
- `build()` --calls--> `DSAvatarProfile`  [INFERRED]
  tests/components/avatars/test_avatar_profile.py → src/mc_designsystem/components/avatars/avatar_profile.py
- `build()` --calls--> `DSNotice`  [INFERRED]
  tests/components/feedback/test_notice.py → src/mc_designsystem/components/feedback/notice.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py

## Import Cycles
- None detected.

## Communities (248 total, 118 thin omitted)

### Community 1 - "helpers/__init__.py"
Cohesion: 0.05
Nodes (12): DSImageable, DSPaletteable, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart (+4 more)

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
Cohesion: 0.12
Nodes (10): click(), form(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "snapshot.py"
Cohesion: 0.08
Nodes (11): slug(), write_components(), TestBuild, TestCatalog, TestComponentPages, TestFoundationPages, TestSnapshots, baseline_path() (+3 more)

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
Cohesion: 0.07
Nodes (31): if, permissions, uses, concurrency, cancel-in-progress, group, jobs, actions-flow-diff (+23 more)

### Community 11 - "Como contribuir"
Cohesion: 0.11
Nodes (17): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Site de documentação, Snapshots no PR, Testes locais (+9 more)

### Community 12 - "DSTextInput"
Cohesion: 0.09
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "test_button.py"
Cohesion: 0.14
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (13): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSColorTokens, DSIcon (+5 more)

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
Cohesion: 0.11
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.05
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "llms.py"
Cohesion: 0.10
Nodes (13): broken(), describe(), _missing_copy(), _paths(), plugin(), _read(), _wrong_pointers(), _broken() (+5 more)

### Community 27 - "write_wiki"
Cohesion: 0.16
Nodes (6): pages(), write_wiki(), root(), TestPages, TestWriteWiki, wiki()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSSectionHeader"
Cohesion: 0.12
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "DSOption"
Cohesion: 0.08
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "DSDialogAction"
Cohesion: 0.17
Nodes (4): DSDialogAction, build(), make_dialog(), TestDSDialogContentAndActions

### Community 40 - "with_alpha"
Cohesion: 0.10
Nodes (4): with_alpha(), _token(), TestWithAlpha, TestPaletteDerived

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 46 - "DSPalette"
Cohesion: 0.04
Nodes (18): _calendar_qss(), _make_divider(), _style_divider(), ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), _DSSlot, _DSHeader (+10 more)

### Community 47 - "DSStatCard"
Cohesion: 0.18
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.11
Nodes (6): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error()

### Community 49 - "make"
Cohesion: 0.06
Nodes (8): make(), TestBadge, TestBadgeBorder, make_notice(), build(), TestNotice, TestNoticeTrailing, TestPaletteFromAccent

### Community 52 - "DSScrollArea"
Cohesion: 0.09
Nodes (7): DSScrollArea, foreground(), make(), build(), TestInputBase, TestScrollAreaBuild, _scroll_area()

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
Cohesion: 0.08
Nodes (6): _story(), _freeze(), _freeze_shimmer(), logo_image(), DSMotionStory, DSStoryState

### Community 58 - "test_loading.py"
Cohesion: 0.14
Nodes (9): advance(), box_of(), flush_deleted(), own_painting(), painted_area(), solid(), TestLoadingAnimation, TestLoadingBox (+1 more)

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.12
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 63 - ".from_icon"
Cohesion: 0.16
Nodes (4): DSImageLabel, TestImageLabel, TestImageResolved, _notice()

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.09
Nodes (9): pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff(), _relative() (+1 more)

### Community 67 - "standardize"
Cohesion: 0.10
Nodes (19): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+11 more)

### Community 68 - "test_build.py"
Cohesion: 0.11
Nodes (11): _build(), unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts (+3 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (6): DSEmptyState, _style_for(), build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "load_fonts"
Cohesion: 0.11
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.13
Nodes (6): DSDialogModel, labels(), TestDSDialogHeader, _confirm(), _notice(), identified_dialog()

### Community 75 - "buttons/__init__.py"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 77 - "DSContainer"
Cohesion: 0.15
Nodes (3): DSContainer, TestContainerIdentifier, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "ButtonBaseHostMock"
Cohesion: 0.12
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "test_bar_chart.py"
Cohesion: 0.22
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.13
Nodes (6): DSDateInput, build(), TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "test_story_code.py"
Cohesion: 0.10
Nodes (7): frames(), record(), _changed(), _story(), TestMotion, _draw(), SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "LoadingHandlerSpy"
Cohesion: 0.11
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.18
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_pixmap"
Cohesion: 0.11
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 99 - "DSBadge"
Cohesion: 0.11
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "_fonts.py"
Cohesion: 0.11
Nodes (4): DSFontFamily, DSFontFamilyToken, DSTypographyToken, DSTypographyTokens

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "component_slug"
Cohesion: 0.12
Nodes (5): _run(), build(), _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 105 - "DSButton"
Cohesion: 0.09
Nodes (6): DSButton, build(), TestButtonIdentifier, _button(), _button_row(), _warning()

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
Nodes (19): _DSBand, as_badge(), band_style(), cell_text(), column_style(), header_font(), header_height(), line_height() (+11 more)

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
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 118 - "make_loading"
Cohesion: 0.19
Nodes (4): make_loading(), movie_of(), TestLoadingIdentifier, TestLoadingPlayback

### Community 119 - "DSAvatar"
Cohesion: 0.11
Nodes (3): DSAvatar, build(), TestAvatarIdentifier

### Community 120 - "DSSidebar"
Cohesion: 0.19
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "DSTableColumn"
Cohesion: 0.13
Nodes (6): DSTableColumn, make(), table(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 125 - "test_progress_bar.py"
Cohesion: 0.10
Nodes (7): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarShimmer, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 132 - "on_modal"
Cohesion: 0.19
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (8): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target(), positions(), shimmer(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "DSStory"
Cohesion: 0.17
Nodes (3): ComponentPages, _file(), DSStory

### Community 136 - "DSAnimation"
Cohesion: 0.12
Nodes (8): DSAnimation, build(), from_file(), parent(), _loading(), build(), _moving(), loading_animation()

### Community 139 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 140 - "test_animation.py"
Cohesion: 0.18
Nodes (5): color_of(), from_bytes(), TestAnimationMovie, TestAnimationSources, animated_bytes()

### Community 144 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 147 - "DSSizeMode"
Cohesion: 0.13
Nodes (4): _check_mode(), _check_mode(), _check_mode(), DSSizeMode

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

### Community 153 - "DSIconLabel"
Cohesion: 0.16
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "DSScrollBar"
Cohesion: 0.20
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 156 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 163 - "conftest.py"
Cohesion: 0.09
Nodes (10): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), TestSelectStoryIds, select_story_ids() (+2 more)

### Community 166 - "make"
Cohesion: 0.26
Nodes (3): make(), build(), TestLabel

### Community 168 - "test_image.py"
Cohesion: 0.09
Nodes (9): load(), png_path(), search(), source(), TestImageBlank, TestImageBuild, TestImageCache, TestImageTinted (+1 more)

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 176 - "__main__.py"
Cohesion: 0.07
Nodes (17): without_images(), _colors(), _swatches(), _type_sample(), _typography(), write_foundations(), _check_fonts(), _config() (+9 more)

### Community 178 - "stories/inputs/text_input.py"
Cohesion: 0.09
Nodes (11): _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover(), _drag(), _point_at() (+3 more)

### Community 179 - "DSBarChartItem"
Cohesion: 0.13
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 181 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 182 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 185 - "test_sidebar.py"
Cohesion: 0.22
Nodes (6): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette

### Community 188 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 190 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 194 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 195 - "label_of"
Cohesion: 0.18
Nodes (3): label_of(), TestLoadingLayout, TestLoadingText

### Community 199 - "story_code"
Cohesion: 0.27
Nodes (4): story_code(), _story(), TestStoryCode, _with_code()

### Community 200 - "ds_paint_bar"
Cohesion: 0.16
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 203 - "llms_preprocess.py"
Cohesion: 0.24
Nodes (5): _board(), _item(), _labels(), preprocess(), TestPreprocess

### Community 205 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 208 - "parse"
Cohesion: 0.23
Nodes (3): ComponentDoc, parse(), TestParse

### Community 216 - "TestTableColumns"
Cohesion: 0.20
Nodes (3): columns(), build(), TestTableColumns

### Community 218 - "stories/buttons/button.py"
Cohesion: 0.39
Nodes (6): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of()

### Community 219 - "stories/tables/table.py"
Cohesion: 0.31
Nodes (7): _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table(), _widget_cells()

### Community 223 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 231 - "test_table.py"
Cohesion: 0.07
Nodes (8): rows(), TestTableContent, TestTableHeight, TestTableHover, TestTableIdentifier, TestTablePalette, _TextMarginStyle, identified_table()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1538 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **118 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `helpers/__init__.py`, `DSDialog`, `test_button.py`, `TestPaletteable`, `.__init__`, `tokens/__init__.py`, `DSSizeMode`, `make_avatar`, `pyqt6_qtwidgets`, `DSSelectInput`, `TestCheckbox`, `DSSectionHeader`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSOption`, `DSInputType`, `DSDialogAction`, `with_alpha`, `DSStatusType`, `__main__.py`, `make`, `DSAvatarProfile`, `DSBadgeSize`, `DSScrollArea`, `DSCircle`, `DSInputGroup`, `.__init__`, `DSNotice`, `_DSTableModel`, `DSLabel`, `DSLoading`, `_DSRowDelegate`, `test_date_input.py`, `label_of`, `DSDetailList`, `DSEmptyState`, `buttons/__init__.py`, `.__init__`, `DSDateInput`, `components/cards/stat_card.py`, `.__init__`, `.dark_brand`, `.add_group`, `test_story_code.py`, `DSTable`, `_DSSegmentButton`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `_DSInputFrame`, `_fonts.py`, `test_table.py`, `TestStatusType`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`, `test_progress_bar.py`?**
  _High betweenness centrality (0.098) - this node is a cross-community bridge._
- **Are the 67 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 67 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `DSButton` connect `DSButton` to `helpers/__init__.py`, `DSButtonBase`, `DSDialog`, `test_package.py`, `tokens/__init__.py`, `DSLoadingHandler`, `pyqt6_qtwidgets`, `DSImage`, `DSSectionHeader`, `DSInputGroup`, `components/__init__.py`, `.test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor`, `test_input_group.py`, `DSEmptyState`, `buttons/__init__.py`, `stories/buttons/button.py`, `stories/tables/table.py`, `make_empty`, `TestInputGroupSubmit`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Should `helpers/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04907161803713528 - nodes in this community are weakly interconnected._
- **Why does `DSSelectable` connect `DSSelectable` to `helpers/__init__.py`, `DSSegmented`, `test_selectable.py`, `DSCheckbox`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._