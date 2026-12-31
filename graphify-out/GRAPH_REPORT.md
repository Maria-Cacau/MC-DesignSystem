# Graph Report - MC-DesignSystem  (2026-12-31)

## Corpus Check
- 290 files · ~101,414 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 4622 nodes · 10101 edges · 255 communities (129 shown, 126 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 776 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bedd388d`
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
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSOption
- DSSelectInput
- dialogs/types.py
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
- make_dialog
- with_alpha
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
- stories/inputs/text_input.py
- SignalRecorderMock
- TestInputMask
- SnapshotReport
- standardize
- test_build.py
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- _fonts.py
- DSDialogModel
- DSButtonWidth
- make_profile
- DSContainer
- TestIdentifiable
- mocks/__init__.py
- test_bar_chart.py
- DSDateInput
- DSSidebar
- frames
- test_selectable.py
- api.py
- parse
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
- make_notice
- make_rows
- DSStory
- re
- TestStatusType
- DSButton
- MethodSpy
- test_style_role.py
- _DSLazyCells
- masks/types.py
- TestIcon
- components/tables/table.py
- test_segmented.py
- TestTabsNative
- make
- test_tabs.py
- DSMaskable
- TestInputValidator
- ComponentPages
- test_story_code.py
- DSNavItem
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- _DSTableCells
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- motion.py
- TestSidebarSelection
- recheck
- .message
- CallbackRecorderMock
- DSButtonBase
- DSIdentifiable
- test_progress_bar.py
- with_imports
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
- QPixmap
- test_widget_slot.py
- test_scroll_bar.py
- with
- DSBarChartItem
- TestSegmentedIndicator
- _DSBand
- DSShadowConfig
- content_bounds
- TestBlinkAnimation
- conftest.py
- DSDetailRow
- DSInputType
- make
- TestSidebarHeader
- .from_icon
- make
- MC Design System
- snapshot.py
- test_input_mask.py
- _DSTableModel
- TestShimmerAnimation
- _DSBarChartCanvas
- DSBlinkAnimation
- scrolling.py
- make
- test_status_bar.py
- release.yml
- site
- test_sidebar.py
- charts/types.py
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- .from_accent
- test_icon_size.py
- publish
- _DSRowDelegate
- TestContainer
- select_story_ids
- permissions
- TestDSDetailListIdentifier
- test_stat_card.py
- _paint
- environment
- ref
- steps
- TestSidebarItems
- DSButtonVisualState
- site
- _DSWidgetSlot
- stories/tables/table.py
- stories/avatars/avatar.py
- pull_request_template.md
- TestContainerIdentifier
- TestSegmentedRequiredSelection
- stories/buttons/button.py
- stories/feedback/notice.py
- with
- ds_paint_bar
- HoverableHostSpy
- dialogs/test_types.py
- test_table.py
- .dark_brand
- _DSDateEdit
- _DSInputFrame
- .__init__
- test_blink_animation.py
- permissions
- test_cell_kind.py
- test_maskable.py
- TestSelectableOnWidgets
- site-publish.yml
- tag
- TestDSBarChartIdentifier
- TestDSProgressBarIdentifier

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
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `_file()` --uses--> `DSMotionStory`  [INFERRED]
  docs_site/component_pages.py → tests/support/story.py

## Import Cycles
- None detected.

## Communities (255 total, 126 thin omitted)

### Community 1 - "pyqt6_qtcore"
Cohesion: 0.05
Nodes (4): _DSCompleter, DSPaletteable, DSShimmerAnimation, DSSlideAnimation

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
Cohesion: 0.13
Nodes (7): click(), form(), TestDSDialogGrowingContent, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock, on_modal()

### Community 6 - "component_pages.py"
Cohesion: 0.07
Nodes (15): without_images(), write_components(), _colors(), _swatches(), _type_sample(), _typography(), write_foundations(), _check_fonts() (+7 more)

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
Cohesion: 0.07
Nodes (31): if, permissions, uses, concurrency, cancel-in-progress, group, jobs, actions-flow-diff (+23 more)

### Community 11 - "Como contribuir"
Cohesion: 0.22
Nodes (9): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Site de documentação, Snapshots no PR, Testes locais (+1 more)

### Community 12 - "DSTextInput"
Cohesion: 0.07
Nodes (8): DSTextInput, TestTextInputIdentifier, build(), _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "test_button.py"
Cohesion: 0.14
Nodes (5): _is_light(), render(), TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (13): DSColorTokens, _DSPalette, DSFontFamily, DSIconStyle, DSLayoutTokens, DSShadows, DSStatusType, DSLabelStyle (+5 more)

### Community 19 - "story_code.py"
Cohesion: 0.06
Nodes (22): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+14 more)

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
Cohesion: 0.08
Nodes (7): DSCheckbox, DSOption, TestCheckboxIdentifier, TestOption, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "llms.py"
Cohesion: 0.10
Nodes (13): broken(), describe(), _missing_copy(), _paths(), plugin(), _read(), _wrong_pointers(), _broken() (+5 more)

### Community 27 - "wiki.py"
Cohesion: 0.10
Nodes (11): clone(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki(), root() (+3 more)

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.05
Nodes (8): DSAvatar, DSButtonType, DSImage, DSImageLabel, DSImageable, DSIconSize, TestAvatarIdentifier, TestImageLabel

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.09
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.09
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 39 - "make_dialog"
Cohesion: 0.18
Nodes (3): make_dialog(), TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 40 - "with_alpha"
Cohesion: 0.12
Nodes (4): with_alpha(), _token(), TestWithAlpha, TestPaletteDerived

### Community 41 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 46 - "DSPalette"
Cohesion: 0.04
Nodes (23): _DSSearchDelegate, _make_divider(), _style_divider(), DSScrollArea, ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), _DSHeader (+15 more)

### Community 48 - "DSAreaInput"
Cohesion: 0.05
Nodes (14): _check_mode(), _DSAreaEdit, DSAreaInput, _check_mode(), DSSizeMode, field_height(), host(), make() (+6 more)

### Community 49 - "make"
Cohesion: 0.12
Nodes (3): make(), TestBadge, TestBadgeBorder

### Community 50 - "DSAvatarProfile"
Cohesion: 0.10
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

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
Cohesion: 0.08
Nodes (4): DSInputGroup, build(), TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.09
Nodes (5): _story(), _freeze(), _freeze_shimmer(), DSMotionStory, DSStoryState

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (3): DSNotice, build(), TestNoticeIdentifier

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.12
Nodes (9): field_box_top(), group(), make_group(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth, TestInputGroupLayout (+1 more)

### Community 61 - "DSLabel"
Cohesion: 0.12
Nodes (5): DSLabel, build(), TestLabelIdentifier, _container(), _label()

### Community 62 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 63 - "stories/inputs/text_input.py"
Cohesion: 0.12
Nodes (7): _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover(), DSPendingStory

### Community 64 - "SignalRecorderMock"
Cohesion: 0.17
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "standardize"
Cohesion: 0.10
Nodes (19): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+11 more)

### Community 68 - "test_build.py"
Cohesion: 0.10
Nodes (12): _build(), unfinished(), _wiki(), builds(), use(), folders(), TestBuild, empty_page() (+4 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.06
Nodes (7): DSContainerStyle, DSEmptyState, _style_for(), build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), DSFontFamilyToken, load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.16
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, _confirm()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "mocks/__init__.py"
Cohesion: 0.12
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 80 - "test_bar_chart.py"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "frames"
Cohesion: 0.14
Nodes (5): frames(), record(), _story(), TestMotion, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "parse"
Cohesion: 0.11
Nodes (6): slug(), ComponentDoc, parse(), TestParse, TestComponentPages, component_slug()

### Community 87 - "DSTable"
Cohesion: 0.05
Nodes (3): DSTable, TestTableIdentifier, identified_table()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 99 - "DSBadge"
Cohesion: 0.12
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "make_notice"
Cohesion: 0.15
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "DSStory"
Cohesion: 0.16
Nodes (3): _public_widgets(), TestSnapshotCoverage, DSStory

### Community 103 - "re"
Cohesion: 0.13
Nodes (7): _board(), _item(), _labels(), preprocess(), TestPreprocess, _items(), TestComponentDocs

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (4): DSButton, build(), TestButtonIdentifier, _button()

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "test_style_role.py"
Cohesion: 0.16
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "components/tables/table.py"
Cohesion: 0.07
Nodes (15): as_badge(), band_style(), cell_text(), column_style(), header_font(), header_height(), line_height(), pad_left() (+7 more)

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
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 119 - "test_story_code.py"
Cohesion: 0.21
Nodes (7): story_code(), _draw(), _run(), _story(), TestStoryCode, _with_code(), build()

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.14
Nodes (6): DSTableColumn, big_table(), make(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.16
Nodes (7): CallbackRecorderMock, positions(), shimmer(), target(), positions(), slide(), target()

### Community 135 - "DSIdentifiable"
Cohesion: 0.09
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 136 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 139 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 140 - "test_dialog.py"
Cohesion: 0.15
Nodes (5): build(), form_with(), TestDSDialogActionPalette, TestDSDialogTestSupport, TestDSDialogWidth

### Community 144 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 148 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 152 - "buttons/base.py"
Cohesion: 0.06
Nodes (12): _ink_center(), _measure_ink_center(), _status_icon(), DSIconLabel, glyph(), icon_font(), paint_icon(), _calendar_qss() (+4 more)

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "test_scroll_bar.py"
Cohesion: 0.19
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 156 - "with"
Cohesion: 0.20
Nodes (10): steps, id, uses, with, name, path, pinned-versions, skip-existing (+2 more)

### Community 157 - "DSBarChartItem"
Cohesion: 0.15
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 159 - "_DSBand"
Cohesion: 0.09
Nodes (4): _DSBand, _DSSlot, DSPaletteRole, DSTextStyle

### Community 161 - "content_bounds"
Cohesion: 0.29
Nodes (3): content_bounds(), render(), TestDSButtonBaseContent

### Community 163 - "conftest.py"
Cohesion: 0.12
Nodes (10): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), repo(), report() (+2 more)

### Community 168 - ".from_icon"
Cohesion: 0.09
Nodes (9): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, _notice() (+1 more)

### Community 171 - "snapshot.py"
Cohesion: 0.19
Nodes (5): TestSnapshots, baseline_path(), font_report(), main(), missing_ids()

### Community 173 - "_DSTableModel"
Cohesion: 0.10
Nodes (3): _DSTableModel, DSTableRow, TestTableHighlight

### Community 178 - "scrolling.py"
Cohesion: 0.32
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 179 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 181 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 182 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 190 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 193 - "select_story_ids"
Cohesion: 0.23
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 194 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 203 - "ref"
Cohesion: 0.18
Nodes (11): ref, wiki-date, on, workflow_dispatch, default, description, type, default (+3 more)

### Community 205 - "steps"
Cohesion: 0.29
Nodes (7): PACKAGE_URL, VERSION, steps, env, name, run, shell

### Community 208 - "site"
Cohesion: 0.20
Nodes (10): cancel-in-progress, group, name, url, jobs, site, concurrency, environment (+2 more)

### Community 212 - "stories/tables/table.py"
Cohesion: 0.31
Nodes (7): _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table(), _widget_cells()

### Community 215 - "pull_request_template.md"
Cohesion: 0.22
Nodes (8): Ajustes feitos, Bugs found, Como funciona, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 218 - "stories/buttons/button.py"
Cohesion: 0.39
Nodes (6): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of()

### Community 220 - "with"
Cohesion: 0.22
Nodes (9): steps, id, uses, with, pinned-versions, ref, tag, versions (+1 more)

### Community 230 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 231 - "test_table.py"
Cohesion: 0.07
Nodes (10): columns(), rows(), table(), TestTableColumns, TestTableContent, TestTableDecoration, TestTableHeight, TestTableHover (+2 more)

### Community 242 - "test_blink_animation.py"
Cohesion: 0.47
Nodes (3): alphas(), blink(), target()

### Community 243 - "permissions"
Cohesion: 0.40
Nodes (5): contents, id-token, pages, pull-requests, permissions

### Community 249 - "tag"
Cohesion: 0.50
Nodes (4): tag, default, description, type

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1533 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **126 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `pyqt6_qtcore`, `component_pages.py`, `DSIdentifiable`, `DSDialog`, `test_progress_bar.py`, `test_dialog.py`, `TestPaletteable`, `.__init__`, `tokens/__init__.py`, `._derived_palette`, `make_avatar`, `DSOption`, `buttons/base.py`, `dialogs/types.py`, `DSImage`, `TestCheckbox`, `DSSectionHeader`, `_DSBand`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSInputType`, `TestDSProgressBarShimmer`, `make_dialog`, `with_alpha`, `.__init__`, `_DSTableModel`, `DSStatCard`, `DSAreaInput`, `make`, `DSBadgeSize`, `make`, `TestInputBase`, `DSCircle`, `DSInputGroup`, `DSNotice`, `Hashable`, `.from_accent`, `DSLabel`, `_DSRowDelegate`, `DSDetailList`, `DSEmptyState`, `DSContainer`, `DSDateInput`, `DSSidebar`, `frames`, `_DSSegmentButton`, `make`, `_DSCheckboxItem`, `DSBarChart`, `make_notice`, `test_table.py`, `.dark_brand`, `DSButton`, `TestStatusType`, `_DSInputFrame`, `.__init__`, `components/tables/table.py`, `test_tabs.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 64 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 64 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `_DSLazyCells` connect `_DSLazyCells` to `_DSBand`, `components/tables/table.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 29 inferred relationships involving `DSButton` (e.g. with `DSButtonState` and `DSButtonVisualState`) actually correct?**
  _`DSButton` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Should `pyqt6_qtcore` be split into smaller, more focused modules?**
  _Cohesion score 0.045103324348607365 - nodes in this community are weakly interconnected._