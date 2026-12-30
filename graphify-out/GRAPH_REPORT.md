# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 314 files · ~122,172 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 5346 nodes · 12222 edges · 286 communities (140 shown, 146 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 970 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `66e0904a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- test_search.py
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
- MC-DesignSystem
- _snapshot
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- _Writer
- wiki-sync
- make
- LoadingHandlerSpy
- DSCheckbox
- DSSelectInput
- render
- llms.py
- wiki.py
- type_text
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
- TestMaskHandler
- DSSelectable
- bump
- _DSPalette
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
- test_loading.py
- test_detail_list.py
- test_input_group.py
- DSLabel
- DSLoading
- test_collapsible_card.py
- make
- TestInputMask
- SnapshotReport
- standardize
- make_notice
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- read_asset
- _DSTableCells
- DSButtonType
- DSLoadingHandler
- DSContainer
- TestIdentifiable
- mocks/__init__.py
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
- TestComponentDocs
- TestStatusType
- DSButton
- TestComponentsRender
- TestStyleRole
- ds_apply_part_name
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
- CallbackRecorderMock
- DSButtonBase
- ComponentPages
- DSAnimation
- DSCollapsibleCard
- DSDigitSpec
- TestSelectInputCTA
- animated_bytes
- _DSTableModel
- DSNoticeLink
- .test_buttons_match_reference_option_rects_at_every_width
- MethodSpy
- .__init__
- _DSShadowBackdrop
- TestReadOnly
- make_avatar
- TestSlideAnimation
- DSOption
- _DSLoopAnimation
- painted_columns
- test_widget_slot.py
- .from_icon
- steps
- TestSegmentedIndicator
- DSReadOnly
- DSShadowConfig
- make
- TestBlinkAnimation
- pytest
- DSDetailRow
- DSInputValidator
- make
- TestSelectInputFooter
- conftest.py
- DSSelectCTA
- MC Design System
- with_imports
- masks/types.py
- DSSizeMode
- TestShimmerAnimation
- ds_paint_bar
- test_build.py
- TestTableHighlight
- SignalRecorderMock
- make
- release.yml
- site
- ink_bounds
- parameters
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
- _DSBarChartCanvas
- DSSlideAnimation
- TestPaletteable
- _paint
- environment
- test_llms.py
- env
- TestSidebarItems
- loading_animation
- _DSTableSizing
- .__init__
- DSImage
- DSBarChartItem
- test_area_input.py
- make_profile
- DSAvatar
- _DSMovieFrame
- TestSidebarHeader
- _DSBand
- DSBlinkAnimation
- TestSnapshotReport
- TestDSDialogActionRole
- HoverableHostSpy
- _DSInputFrame
- _DSDateEdit
- InsetBevelStyleMock
- test_size_mode.py
- TestTableDecoration
- test_table.py
- DSImageLabel
- select_story_ids
- load_fonts
- TestCellKind
- DSIconLabel
- TestContainerIdentifier
- _DSSearchPopup
- TestMaskable
- slug
- parse
- TestCollapsibleCardFocusRing
- solid
- parametrize
- _DSWidgetSlot
- is_running
- DSBarChartStyle
- containers/__init__.py
- _DSNoticeLayout
- .initials
- _DSAreaEdit
- charts/types.py
- TestSelectableOnWidgets
- PainterSpy
- test_palette_role.py
- TestCollapsibleCardStyle
- _TextMarginStyle
- highlight_diff
- TestTextStyle

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 205 edges
2. `DSImage` - 89 edges
3. `DSButton` - 79 edges
4. `DSSelectInput` - 76 edges
5. `qss_color()` - 76 edges
6. `type_text()` - 68 edges
7. `DSOption` - 65 edges
8. `DSIdentifiable` - 56 edges
9. `DSTextInput` - 55 edges
10. `DSPaletteable` - 54 edges

## Surprising Connections (you probably didn't know these)
- `Site de documentação` --references--> `DSMotionStory`  [INFERRED]
  CONTRIBUTING.md → tests/support/story.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/helpers/masks/test_mask_handler.py → src/mc_designsystem/components/inputs/text_input.py
- `_file()` --uses--> `DSMotionStory`  [INFERRED]
  docs_site/component_pages.py → tests/support/story.py

## Import Cycles
- None detected.

## Communities (286 total, 146 thin omitted)

### Community 1 - "test_search.py"
Cohesion: 0.16
Nodes (10): bold(), end_of(), make(), build(), paint(), TestSearchDelegateCTA, TestSearchDelegateMatch, TestSearchDelegateTrailing (+2 more)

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

### Community 6 - "__main__.py"
Cohesion: 0.13
Nodes (9): without_images(), write_components(), _check_fonts(), _config(), _home(), main(), _wiki(), TestBuild (+1 more)

### Community 7 - "make"
Cohesion: 0.14
Nodes (7): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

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
Cohesion: 0.11
Nodes (11): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _error_icon(), _filled(), _focus_editor(), _help_text() (+3 more)

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "_snapshot"
Cohesion: 0.15
Nodes (6): _is_blue(), _is_red(), _snapshot(), TestCollapsibleCardImage, TestCollapsibleCardRequired, TestCollapsibleCardTitle

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (20): _ink_center(), _measure_ink_center(), _status_icon(), glyph(), icon_font(), paint_icon(), DSImageable, paint_drop_icon() (+12 more)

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
Cohesion: 0.12
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 23 - "DSCheckbox"
Cohesion: 0.11
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.09
Nodes (6): DSSelectInput, TestSelectInputIdentifier, _custom_icon(), _disabled(), _error(), _select()

### Community 25 - "render"
Cohesion: 0.11
Nodes (7): _advance(), _assert_underlined(), _enter(), render(), TestButtonPainting, TestButtonText, text_button()

### Community 26 - "llms.py"
Cohesion: 0.13
Nodes (9): broken(), describe(), _missing_copy(), _paths(), plugin(), _read(), _wrong_pointers(), TestDescribe (+1 more)

### Community 27 - "wiki.py"
Cohesion: 0.10
Nodes (12): call(), clone(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki() (+4 more)

### Community 28 - "type_text"
Cohesion: 0.09
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 33 - "make"
Cohesion: 0.09
Nodes (3): make(), TestButton, build()

### Community 35 - "DSSegmented"
Cohesion: 0.09
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.11
Nodes (14): activate_first(), add_label(), drawn_icons(), emitted(), make(), build(), picked(), record_ctas() (+6 more)

### Community 38 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarIdentifier, TestDSProgressBarRepaint

### Community 39 - "DSDialogAction"
Cohesion: 0.16
Nodes (4): DSDialogAction, make_dialog(), TestDSDialogContentAndActions, TestDSDialogAction

### Community 41 - "TestMaskHandler"
Cohesion: 0.12
Nodes (7): cursor(), key(), make(), build(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 46 - "DSPalette"
Cohesion: 0.03
Nodes (22): _calendar_qss(), DSInputType, _make_divider(), _style_divider(), DSPaletteable, ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style() (+14 more)

### Community 47 - "DSStatCard"
Cohesion: 0.10
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.10
Nodes (9): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error(), _error_icon(), _help_text() (+1 more)

### Community 49 - "make"
Cohesion: 0.06
Nodes (10): make(), TestBadge, TestBadgeBorder, _accent_palette(), _build(), build(), _build_constrained(), build() (+2 more)

### Community 50 - "DSAvatarProfile"
Cohesion: 0.13
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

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
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.04
Nodes (21): _story(), _stories_of(), _focus_header(), _freeze(), _freeze_shimmer(), _label(), _hover_month(), _hover_last() (+13 more)

### Community 57 - "DSNotice"
Cohesion: 0.06
Nodes (6): DSNotice, build(), TestNoticeIdentifier, _button_row(), _notice(), _warning()

### Community 58 - "test_loading.py"
Cohesion: 0.14
Nodes (5): box_of(), own_painting(), painted_area(), TestLoadingBox, PaintSpy

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.12
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.10
Nodes (3): DSLabel, TestLabelIdentifier, _icon_label()

### Community 63 - "test_collapsible_card.py"
Cohesion: 0.15
Nodes (6): _destroyed_flag(), _flush_deletes(), show(), TestCollapsibleCardContent, TestCollapsibleCardIdentifier, SizedWidgetStub

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 67 - "standardize"
Cohesion: 0.10
Nodes (19): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+11 more)

### Community 68 - "make_notice"
Cohesion: 0.13
Nodes (4): make_notice(), small_text(), TestNotice, TestNoticeTrailing

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (3): DSStatusBar, build(), TestStatusBarIdentifier

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (6): DSEmptyState, _style_for(), build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "read_asset"
Cohesion: 0.14
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 78 - "TestIdentifiable"
Cohesion: 0.09
Nodes (7): build(), make(), build(), named(), TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "mocks/__init__.py"
Cohesion: 0.11
Nodes (6): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock, DrawnText

### Community 80 - "render"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.13
Nodes (6): DSDateInput, build(), TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "frames"
Cohesion: 0.06
Nodes (14): _Clock, frames(), record(), story_code(), _changed(), _story(), TestMotion, _draw() (+6 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.12
Nodes (16): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), _signal_value() (+8 more)

### Community 87 - "DSTable"
Cohesion: 0.05
Nodes (9): DSTable, big_table(), _actions_cell(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table() (+1 more)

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
Cohesion: 0.08
Nodes (5): load(), TestImageBlank, TestImagePadded, TestImageSized, TestImageSources

### Community 99 - "DSBadge"
Cohesion: 0.09
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 101 - "test_bar_chart.py"
Cohesion: 0.17
Nodes (6): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight, TestDSBarChartIdentifier

### Community 105 - "DSButton"
Cohesion: 0.07
Nodes (5): DSButton, build(), TestButtonIdentifier, _press(), _button()

### Community 106 - "TestComponentsRender"
Cohesion: 0.22
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "ds_apply_part_name"
Cohesion: 0.05
Nodes (5): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSShimmerAnimation

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "components/tables/table.py"
Cohesion: 0.05
Nodes (20): as_badge(), band_style(), cell_text(), column_style(), header_font(), header_height(), line_height(), pad_left() (+12 more)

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

### Community 118 - "make_loading"
Cohesion: 0.20
Nodes (5): advance(), make_loading(), movie_of(), TestLoadingIdentifier, TestLoadingPlayback

### Community 119 - "DSDialogModel"
Cohesion: 0.11
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 120 - "DSSidebar"
Cohesion: 0.21
Nodes (7): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups(), _selected(), _sidebar()

### Community 122 - "DSTableColumn"
Cohesion: 0.15
Nodes (5): DSTableColumn, make(), table(), TestTableColumnStyle, TestTableWidgetCells

### Community 125 - "DSScrollArea"
Cohesion: 0.09
Nodes (8): DSScrollArea, DSScrollBar, TestScrollAreaBuild, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup, _scroll_area()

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

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.13
Nodes (10): CallbackRecorderMock, alphas(), blink(), target(), positions(), shimmer(), target(), positions() (+2 more)

### Community 134 - "DSButtonBase"
Cohesion: 0.12
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 136 - "DSAnimation"
Cohesion: 0.15
Nodes (4): DSAnimation, from_bytes(), from_file(), parent()

### Community 137 - "DSCollapsibleCard"
Cohesion: 0.08
Nodes (5): DSCollapsibleCard, _card(), _disabled(), _fields(), _with_icon()

### Community 139 - "TestSelectInputCTA"
Cohesion: 0.12
Nodes (4): row_label(), shown(), TestSelectInputCTA, spy()

### Community 140 - "animated_bytes"
Cohesion: 0.22
Nodes (4): color_of(), TestAnimationMovie, TestAnimationSources, animated_bytes()

### Community 142 - "DSNoticeLink"
Cohesion: 0.21
Nodes (3): DSNoticeLink, TestNoticeLink, _links()

### Community 147 - "TestReadOnly"
Cohesion: 0.15
Nodes (8): border(), closest(), fill(), focus(), has_ring(), has_text_in(), pixel(), TestReadOnly

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 151 - "DSOption"
Cohesion: 0.10
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 153 - "painted_columns"
Cohesion: 0.15
Nodes (3): TestDSProgressBarLoading, TestDSProgressBarSpeed, painted_columns()

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - ".from_icon"
Cohesion: 0.09
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, ink()

### Community 156 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 159 - "DSReadOnly"
Cohesion: 0.09
Nodes (4): DSReadOnly, ReadOnlyHostSpy, host(), TestReadOnlyMixin

### Community 161 - "make"
Cohesion: 0.11
Nodes (9): any_field(), foreground(), make(), build(), message_of(), shown_message(), TestInputBase, TestInputBaseHelpText (+1 more)

### Community 163 - "pytest"
Cohesion: 0.02
Nodes (19): ComponentDoc, _token(), image_widget(), clipboard(), field(), TestCatalog, TestFoundationPages, _run() (+11 more)

### Community 166 - "make"
Cohesion: 0.10
Nodes (8): bounds(), is_blue(), is_red(), make(), build(), shown(), TestLabel, TestLabelImage

### Community 167 - "TestSelectInputFooter"
Cohesion: 0.20
Nodes (3): echo(), footer_of(), TestSelectInputFooter

### Community 168 - "conftest.py"
Cohesion: 0.11
Nodes (12): build(), build(), add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), snapshot_report() (+4 more)

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 173 - "DSSizeMode"
Cohesion: 0.13
Nodes (4): _check_mode(), _check_mode(), _check_mode(), DSSizeMode

### Community 176 - "test_build.py"
Cohesion: 0.12
Nodes (10): _build(), unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts (+2 more)

### Community 179 - "SignalRecorderMock"
Cohesion: 0.14
Nodes (4): _header(), TestCollapsibleCardInteraction, TestCollapsibleCardState, SignalRecorderMock

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 181 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 182 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 183 - "ink_bounds"
Cohesion: 0.19
Nodes (7): _changed_bounds(), _is_light(), _show_idle(), shown(), _strongest_color(), TestButtonTextElision, ink_bounds()

### Community 184 - "parameters"
Cohesion: 0.36
Nodes (3): parameters(), _row(), TestParameters

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 187 - "test_notice.py"
Cohesion: 0.19
Nodes (8): _click_across(), _document(), _lines(), _link_colors(), _links_label(), TestNoticeLinkActivation, TestNoticeLinks, _visible_text()

### Community 188 - "foundation_pages.py"
Cohesion: 0.16
Nodes (6): _colors(), _swatches(), _type_sample(), _typography(), write_foundations(), site()

### Community 190 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 194 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 195 - "label_of"
Cohesion: 0.19
Nodes (3): label_of(), TestLoadingLayout, TestLoadingText

### Community 199 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 203 - "test_llms.py"
Cohesion: 0.14
Nodes (9): _board(), _item(), _labels(), preprocess(), _broken(), TestBroken, TestMain, TestPreprocess (+1 more)

### Community 205 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 207 - "loading_animation"
Cohesion: 0.33
Nodes (5): build(), _loading(), build(), _moving(), loading_animation()

### Community 210 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 211 - "DSBarChartItem"
Cohesion: 0.15
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 212 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 221 - "TestSnapshotReport"
Cohesion: 0.30
Nodes (3): _png(), TestSnapshotReport, _relative()

### Community 231 - "test_table.py"
Cohesion: 0.08
Nodes (9): columns(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTableIdentifier, TestTablePalette (+1 more)

### Community 237 - "select_story_ids"
Cohesion: 0.23
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 239 - "load_fonts"
Cohesion: 0.48
Nodes (3): load_fonts(), _fonts(), TestLoadFonts

### Community 241 - "DSIconLabel"
Cohesion: 0.25
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 251 - "solid"
Cohesion: 0.50
Nodes (3): flush_deleted(), solid(), TestLoadingAnimation

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1655 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **146 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `render`, `DSDialog`, `DSCollapsibleCard`, `_DSTableModel`, `_snapshot`, `test_palette_role.py`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `DSCheckbox`, `render`, `.__init__`, `TestCheckbox`, `DSSectionHeader`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSDetailRow`, `DSInputValidator`, `make`, `DSDialogAction`, `make`, `DSSizeMode`, `DSStatCard`, `make`, `DSBadgeSize`, `DSCircle`, `DSInputGroup`, `DSNotice`, `.dark_brand`, `test_loading.py`, `foundation_pages.py`, `DSLabel`, `DSLoading`, `_DSRowDelegate`, `test_notice.py`, `make`, `label_of`, `make_notice`, `DSStatusBar`, `DSEmptyState`, `TestPaletteable`, `DSButtonType`, `DSContainer`, `DSDateInput`, `.__init__`, `.add_group`, `frames`, `DSAvatar`, `_DSSegmentButton`, `_DSBand`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `_DSInputFrame`, `DSBadge`, `Hashable`, `._status_circle`, `test_table.py`, `TestStatusType`, `ds_apply_part_name`, `components/tables/table.py`, `test_tabs.py`, `TestCollapsibleCardFocusRing`, `DSScrollArea`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 84 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 84 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.10052910052910052 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSInputBase`, `DSButtonBase`, `DSDialog`, `DSCollapsibleCard`, `_snapshot`, `tokens/__init__.py`, `_Writer`, `.set_image`, `.from_icon`, `_DSNavItemButton`, `make`, `DSPalette`, `DSAvatarProfile`, `components/__init__.py`, `DSNotice`, `DSLabel`, `DSEmptyState`, `DSButtonType`, `DSDateInput`, `DSAvatar`, `_DSCollapsibleHeader`, `.from_pixmap`, `_DSSearchDelegate`, `DSImageLabel`, `DSButton`, `DSSidebar`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSProgressBar` be split into smaller, more focused modules?**
  _Cohesion score 0.07692307692307693 - nodes in this community are weakly interconnected._