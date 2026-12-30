# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 336 files · ~134,430 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 5873 nodes · 13439 edges · 293 communities (161 shown, 132 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 1098 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2e2f91b6`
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
- test_collapsible_card.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- DSImage
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- render
- scrolling.py
- write_wiki
- type_text
- _DSTableModel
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
- test_story_code.py
- make
- DSSelectable
- bump
- _DSPalette
- _DSLazyCells
- pyqt6_qtwidgets
- DSStatCard
- DSAreaInput
- make
- DSAvatarProfile
- components/badges/badge.py
- _show
- accept
- DSCircle
- DSInputGroup
- components/__init__.py
- DSNotice
- test_loading.py
- ink_color
- test_input_group.py
- DSLabel
- DSLoading
- SignalRecorderMock
- make
- TestInputMask
- SnapshotReport
- standardize
- make_notice
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- _DSTableView
- TestTableIdentifier
- buttons/__init__.py
- make
- test_identifiable.py
- mocks/__init__.py
- test_bar_chart.py
- DSDateInput
- .set_header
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
- .from_icon
- DSTextCell
- _DSSearchDelegate
- DSBarChart
- _DSSegmentLayout
- DSBadge
- make_rows
- view_cells.py
- TestStatusType
- DSButton
- test_package.py
- TestStyleRole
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
- .from_pixmap
- TestSidebarSelection
- recheck
- on_modal
- CallbackRecorderMock
- DSButtonBase
- ComponentPages
- DSAnimation
- DSCollapsibleCard
- DSDigitSpec
- TestSelectInputFooter
- animated_bytes
- _DSTableSizing
- DSNoticeLink
- DSInputType
- MethodSpy
- .__init__
- _DSShadowBackdrop
- inputs/test_read_only.py
- make_avatar
- TestSlideAnimation
- DSOption
- _DSLoopAnimation
- test_progress_bar.py
- test_widget_slot.py
- ink_bounds
- steps
- TestSegmentedIndicator
- ReadOnlyHostSpy
- DSShadowConfig
- text_color
- TestBlinkAnimation
- component_slug
- DSDetailRow
- DSInputValidator
- make
- DSScrollBar
- load_fonts
- DSSelectCTA
- MC Design System
- parse
- masks/types.py
- ._update_height
- TestShimmerAnimation
- ds_paint_bar
- test_build.py
- _DSTableCells
- snapshot.py
- make
- release.yml
- site
- TestCheckboxIdentifier
- test_sidebar.py
- .dark_brand
- test_notice.py
- re
- test_icon_size.py
- publish
- test_checkbox.py
- DSContainer
- test_size_mode.py
- permissions
- label_of
- TestDSDetailListIdentifier
- DSBarChartItem
- DSSlideAnimation
- TestSelectInputCTA
- _paint
- environment
- llms.py
- env
- _DSCheckboxItem
- _build
- test_badge.py
- SizedWidgetStub
- .pixmap
- TestDSBarChartStyle
- test_area_input.py
- make_profile
- ._value
- _DSMovieFrame
- DSPalette
- DSRoundable
- make
- DSBlinkAnimation
- _Writer
- test_text_color.py
- TestDSDialogActionRole
- ds_paint_card
- DSIconLabel
- _DSCompleter
- make
- TestTableLiveCell
- test_table.py
- TestMaskHandler
- with_imports
- select_story_ids
- Date
- ds_scrollbar_setup
- _DSBarChartCanvas
- TestDSBarChartIdentifier
- DSImageLabel
- _DSSearchPopup
- .from_accent
- TestDSProgressBarIdentifier
- _DSDateEdit
- foundation_pages.py
- inspect
- _DSInputFrame
- DSReadOnly
- _DSWidgetSlot
- solid
- charts/types.py
- components/containers/container.py
- fold
- _Clock
- _DSNoticeLayout
- ds_card_mask
- TestCollapsibleCardFocusRing
- Spy
- _DSAreaEdit
- TestPaletteDefaults
- .blank
- _DSSlot
- tokens/__init__.py
- TestBadgeBorder
- _border_color
- loading_animation
- HoverableHostSpy
- TestScrollAreaBuild
- TestTextStyle
- .test_hover_property_follows_enter_and_leave
- TestSelectableOnWidgets
- test_imageable.py
- TestCorner
- TestCellKind
- TestMaskable

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 220 edges
2. `DSImage` - 89 edges
3. `DSTableColumn` - 88 edges
4. `DSButton` - 79 edges
5. `DSSelectInput` - 79 edges
6. `DSTable` - 77 edges
7. `type_text()` - 77 edges
8. `DSOption` - 70 edges
9. `DSPaletteable` - 56 edges
10. `DSIdentifiable` - 56 edges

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

## Communities (293 total, 132 thin omitted)

### Community 1 - "test_search.py"
Cohesion: 0.13
Nodes (11): bold(), end_of(), make(), paint(), TestSearchDelegateCTA, TestSearchDelegateMatch, TestSearchDelegateTrailing, texts() (+3 more)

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
Nodes (10): click(), form(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "__main__.py"
Cohesion: 0.07
Nodes (18): without_images(), write_components(), write_foundations(), _build(), _check_fonts(), _config(), _home(), main() (+10 more)

### Community 7 - "make"
Cohesion: 0.14
Nodes (7): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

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
Cohesion: 0.11
Nodes (11): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _error_icon(), _filled(), _focus_editor(), _help_text() (+3 more)

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "test_collapsible_card.py"
Cohesion: 0.14
Nodes (7): _is_blue(), _is_red(), _snapshot(), TestCollapsibleCardIdentifier, TestCollapsibleCardImage, TestCollapsibleCardRequired, TestCollapsibleCardTitle

### Community 18 - "DSImage"
Cohesion: 0.04
Nodes (12): DSAvatar, _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImage, DSImageable (+4 more)

### Community 19 - "story_code.py"
Cohesion: 0.11
Nodes (11): Sequence, _explicit(), _recorded(), _Recording, _recording_call(), _recording_name(), _recording_widget(), __getattribute__() (+3 more)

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
Cohesion: 0.16
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (6): DSSelectInput, TestSelectInputIdentifier, _custom_icon(), _disabled(), _error(), _select()

### Community 25 - "render"
Cohesion: 0.15
Nodes (7): _advance(), _assert_underlined(), _enter(), render(), _strongest_color(), TestButtonText, text_button()

### Community 26 - "scrolling.py"
Cohesion: 0.32
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 27 - "write_wiki"
Cohesion: 0.16
Nodes (6): pages(), write_wiki(), root(), TestPages, TestWriteWiki, wiki()

### Community 28 - "type_text"
Cohesion: 0.08
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "_DSTableModel"
Cohesion: 0.05
Nodes (8): create(), _DSTableModel, DSSectionCell, _DSSectionLines, DSTableBadge, DSTableBand, DSTableSection, sections()

### Community 30 - "TestCheckbox"
Cohesion: 0.12
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "DSSectionHeader"
Cohesion: 0.14
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 33 - "make"
Cohesion: 0.07
Nodes (4): make(), TestButton, TestButtonPainting, build()

### Community 35 - "DSSegmented"
Cohesion: 0.09
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.09
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.23
Nodes (10): activate_first(), add_label(), drawn_icons(), emitted(), picked(), record_ctas(), requested(), search_host() (+2 more)

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 39 - "DSDialogAction"
Cohesion: 0.15
Nodes (5): DSDialogAction, build(), make_dialog(), TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "test_story_code.py"
Cohesion: 0.21
Nodes (6): story_code(), _run(), _story(), TestStoryCode, _with_code(), build()

### Community 41 - "make"
Cohesion: 0.17
Nodes (5): cursor(), key(), make(), build(), type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 46 - "pyqt6_qtwidgets"
Cohesion: 0.03
Nodes (16): _status_icon(), DSDialogActionRole, paint_drop_icon(), DSPaletteable, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments() (+8 more)

### Community 47 - "DSStatCard"
Cohesion: 0.10
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.13
Nodes (9): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error(), _error_icon(), _help_text() (+1 more)

### Community 50 - "DSAvatarProfile"
Cohesion: 0.06
Nodes (4): DSAvatarProfile, build(), TestAvatarProfileIdentifier, TestSidebarHeader

### Community 51 - "components/badges/badge.py"
Cohesion: 0.09
Nodes (7): ds_badge_palette(), ds_badge_size(), ds_paint_badge(), _ds_text_size(), _palette(), DSBadgeSize, DSTypographyToken

### Community 52 - "_show"
Cohesion: 0.29
Nodes (4): _rect(), _show(), TestNoticeIconAlignment, _text_label()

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
Nodes (15): _story(), _stories_of(), _focus_header(), _freeze(), _freeze_shimmer(), _hover_month(), _hover_last(), _hover_second_row() (+7 more)

### Community 57 - "DSNotice"
Cohesion: 0.06
Nodes (6): DSNotice, build(), TestNoticeIdentifier, _button_row(), _notice(), _warning()

### Community 58 - "test_loading.py"
Cohesion: 0.14
Nodes (5): box_of(), own_painting(), painted_area(), TestLoadingBox, PaintSpy

### Community 59 - "ink_color"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.09
Nodes (3): DSLabel, TestLabelIdentifier, _icon_label()

### Community 63 - "SignalRecorderMock"
Cohesion: 0.15
Nodes (5): _header(), show(), TestCollapsibleCardInteraction, TestCollapsibleCardState, SignalRecorderMock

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
Cohesion: 0.13
Nodes (4): make_notice(), small_text(), TestNotice, TestNoticeTrailing

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (3): DSStatusBar, build(), TestStatusBarIdentifier

### Community 71 - "DSEmptyState"
Cohesion: 0.09
Nodes (5): DSEmptyState, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "_DSTableView"
Cohesion: 0.05
Nodes (6): cell_content_rect(), DSCellOption, _DSLiveCell, _DSHeader, _DSRowDelegate, _DSTableView

### Community 74 - "TestTableIdentifier"
Cohesion: 0.16
Nodes (3): TestTableIdentifier, identified_table(), table_rows()

### Community 76 - "make"
Cohesion: 0.05
Nodes (9): HeaderSpy, make(), build(), table(), TestTableSectionCards, TestTableSectionHeader, TestTableSectionLimits, TestTableSectionLiveCell (+1 more)

### Community 78 - "test_identifiable.py"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "mocks/__init__.py"
Cohesion: 0.11
Nodes (6): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock, DrawnText

### Community 80 - "test_bar_chart.py"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "frames"
Cohesion: 0.09
Nodes (9): frames(), record(), _changed(), _story(), TestMotion, _draw(), TestSnapshotHover, TestSnapshots (+1 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 87 - "DSTable"
Cohesion: 0.05
Nodes (6): DSTable, _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 89 - "TestTableWidgetFactory"
Cohesion: 0.12
Nodes (4): columns(), build(), TestTableColumns, TestTableWidgetFactory

### Community 91 - "TestHoverable"
Cohesion: 0.15
Nodes (4): enter(), host(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_icon"
Cohesion: 0.09
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, ink()

### Community 95 - "DSTextCell"
Cohesion: 0.08
Nodes (7): DSBadgeCell, DSTextCell, option(), painted(), TestBadgeCell, TestCellOption, TestTextCell

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 103 - "view_cells.py"
Cohesion: 0.08
Nodes (7): column_cell(), column_style(), DSCell, _DSSectionViewPainter, _DSViewPainter, DSCellKind, DSViewCell

### Community 105 - "DSButton"
Cohesion: 0.07
Nodes (7): DSButton, build(), TestButtonIdentifier, _press(), _button(), _actions_cell(), _widget_cells()

### Community 106 - "test_package.py"
Cohesion: 0.15
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 107 - "TestStyleRole"
Cohesion: 0.20
Nodes (3): roles_of(), selector_lines(), TestStyleRole

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 111 - "components/tables/table.py"
Cohesion: 0.06
Nodes (19): _DSBand, band_style(), cell_text(), header_font(), header_height(), line_height(), pad_left(), paint_column_title() (+11 more)

### Community 112 - "test_segmented.py"
Cohesion: 0.13
Nodes (7): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard, TestSegmentedLayout, reference_option_rects()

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
Cohesion: 0.20
Nodes (5): advance(), make_loading(), movie_of(), TestLoadingIdentifier, TestLoadingPlayback

### Community 119 - "DSDialogModel"
Cohesion: 0.12
Nodes (7): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 120 - "DSSidebar"
Cohesion: 0.15
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "DSTableColumn"
Cohesion: 0.10
Nodes (6): DSTableColumn, CellSpy, make(), TestTableColumnStyle, TestTableCustomCell, TestTableWidgetCells

### Community 125 - "DSScrollArea"
Cohesion: 0.20
Nodes (4): DSScrollArea, _pixels(), TestScrollAreaPalette, _scroll_area()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - ".from_pixmap"
Cohesion: 0.09
Nodes (5): TestImagePadded, TestImageSized, TestImageSources, image(), snapshot_host()

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 132 - "on_modal"
Cohesion: 0.19
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.16
Nodes (7): CallbackRecorderMock, positions(), shimmer(), target(), positions(), slide(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.12
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 136 - "DSAnimation"
Cohesion: 0.15
Nodes (4): DSAnimation, from_bytes(), from_file(), parent()

### Community 137 - "DSCollapsibleCard"
Cohesion: 0.08
Nodes (5): DSCollapsibleCard, _card(), _disabled(), _fields(), _with_icon()

### Community 139 - "TestSelectInputFooter"
Cohesion: 0.16
Nodes (4): echo(), footer_of(), TestSelectInputFooter, spy()

### Community 140 - "animated_bytes"
Cohesion: 0.22
Nodes (4): color_of(), TestAnimationMovie, TestAnimationSources, animated_bytes()

### Community 142 - "DSNoticeLink"
Cohesion: 0.21
Nodes (3): DSNoticeLink, TestNoticeLink, _links()

### Community 144 - "MethodSpy"
Cohesion: 0.14
Nodes (5): TestImageable, palette_case(), make(), TestPaletteable, MethodSpy

### Community 147 - "inputs/test_read_only.py"
Cohesion: 0.13
Nodes (10): border(), clipboard(), closest(), field(), fill(), focus(), has_ring(), has_text_in() (+2 more)

### Community 148 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 151 - "DSOption"
Cohesion: 0.07
Nodes (6): DSOption, make(), build(), TestSelectInputIcon, TestSelectInputOptions, TestOption

### Community 153 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "ink_bounds"
Cohesion: 0.15
Nodes (7): _changed_bounds(), _is_light(), _show_idle(), shown(), TestButtonTextElision, InsetBevelStyleMock, ink_bounds()

### Community 156 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 159 - "ReadOnlyHostSpy"
Cohesion: 0.15
Nodes (3): ReadOnlyHostSpy, host(), TestReadOnlyMixin

### Community 161 - "text_color"
Cohesion: 0.16
Nodes (6): build(), message_of(), shown_message(), TestInputBaseHelpText, TestInputBaseStatusImage, text_color()

### Community 162 - "TestBlinkAnimation"
Cohesion: 0.12
Nodes (4): alphas(), blink(), target(), TestBlinkAnimation

### Community 163 - "component_slug"
Cohesion: 0.13
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 166 - "make"
Cohesion: 0.10
Nodes (8): bounds(), is_blue(), is_red(), make(), build(), shown(), TestLabel, TestLabelImage

### Community 167 - "DSScrollBar"
Cohesion: 0.11
Nodes (4): DSScrollBar, big_table(), TestScrollBarStyle, show()

### Community 168 - "load_fonts"
Cohesion: 0.11
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 169 - "DSSelectCTA"
Cohesion: 0.12
Nodes (6): DSSelectCTA, build(), build(), TestSelectInputManyCTAs, build(), add()

### Community 171 - "parse"
Cohesion: 0.13
Nodes (5): slug(), ComponentDoc, parse(), TestParse, TestComponentPages

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 176 - "test_build.py"
Cohesion: 0.13
Nodes (9): unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts, TestUnfinished (+1 more)

### Community 179 - "snapshot.py"
Cohesion: 0.13
Nodes (8): _icon_font_warmed(), pytest_collection_modifyitems(), pytest_runtest_makereport(), baseline_path(), main(), missing_ids(), warm_up_icon_font(), _rewarm_icon_font()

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
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarItems, TestSidebarPalette

### Community 187 - "test_notice.py"
Cohesion: 0.14
Nodes (10): _click_across(), _document(), _lines(), _link_colors(), _links_label(), TestNoticeBackground, TestNoticeHeight, TestNoticeLinkActivation (+2 more)

### Community 188 - "re"
Cohesion: 0.16
Nodes (7): describe(), _board(), _item(), _labels(), preprocess(), TestDescribe, TestPreprocess

### Community 190 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 191 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 192 - "DSContainer"
Cohesion: 0.09
Nodes (6): DSContainer, color_at(), TestContainer, TestContainerIdentifier, TestContainerShadow, _container()

### Community 194 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 195 - "label_of"
Cohesion: 0.19
Nodes (3): label_of(), TestLoadingLayout, TestLoadingText

### Community 197 - "DSBarChartItem"
Cohesion: 0.18
Nodes (3): _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem

### Community 199 - "TestSelectInputCTA"
Cohesion: 0.14
Nodes (3): row_label(), shown(), TestSelectInputCTA

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 203 - "llms.py"
Cohesion: 0.12
Nodes (11): broken(), _missing_copy(), _paths(), plugin(), _read(), _wrong_pointers(), _broken(), TestBroken (+3 more)

### Community 205 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 207 - "_build"
Cohesion: 0.50
Nodes (5): _accent_palette(), _build(), build(), _build_constrained(), build()

### Community 208 - "test_badge.py"
Cohesion: 0.14
Nodes (5): background(), border_color(), dot_color(), rendered(), TestBadgeIdentifier

### Community 209 - "SizedWidgetStub"
Cohesion: 0.15
Nodes (4): _destroyed_flag(), _flush_deletes(), TestCollapsibleCardContent, SizedWidgetStub

### Community 212 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 214 - "._value"
Cohesion: 0.20
Nodes (7): Call, _inline(), Node, _parts(), _render(), statement(), _literal()

### Community 217 - "DSPalette"
Cohesion: 0.05
Nodes (16): _calendar_qss(), _view_style(), _divider_color(), _bar_style(), _orientation_style(), ds_style_selector(), qss_color(), with_alpha() (+8 more)

### Community 219 - "make"
Cohesion: 0.20
Nodes (3): any_field(), make(), TestInputBase

### Community 221 - "_Writer"
Cohesion: 0.18
Nodes (3): _flat(), _Step, _Writer

### Community 222 - "test_text_color.py"
Cohesion: 0.20
Nodes (3): _center(), ColorLabel, TestTextColor

### Community 224 - "ds_paint_card"
Cohesion: 0.18
Nodes (3): ds_paint_card(), ds_paint_box(), _paint_border()

### Community 225 - "DSIconLabel"
Cohesion: 0.19
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 229 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 230 - "TestTableLiveCell"
Cohesion: 0.10
Nodes (3): _SpyView, TestTableDecoration, TestTableLiveCell

### Community 231 - "test_table.py"
Cohesion: 0.06
Nodes (10): DSTableRow, rows(), table(), TestTableContent, TestTableHeight, TestTableHighlight, TestTableHover, TestTablePalette (+2 more)

### Community 239 - "ds_scrollbar_setup"
Cohesion: 0.23
Nodes (3): ds_scrollbar_setup(), TestScrollBarSetup, _list()

### Community 249 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 255 - "solid"
Cohesion: 0.50
Nodes (3): flush_deleted(), solid(), TestLoadingAnimation

### Community 257 - "components/containers/container.py"
Cohesion: 0.12
Nodes (3): DSContainerStyle, _style_for(), DSShadows

### Community 258 - "fold"
Cohesion: 0.13
Nodes (4): find_match(), fold(), TestFindMatch, TestFold

### Community 269 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (8): DSColorTokens, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSTypographyTokens, TestCatalog, TestFoundationPages

### Community 273 - "loading_animation"
Cohesion: 0.33
Nodes (5): build(), _loading(), build(), _moving(), loading_animation()

### Community 281 - ".test_hover_property_follows_enter_and_leave"
Cohesion: 0.40
Nodes (3): send_enter(), send_leave(), TestScrollBarHover

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1822 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **132 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSDialog`, `test_collapsible_card.py`, `DSImage`, `DSCheckbox`, `DSSelectInput`, `render`, `TestCheckbox`, `DSSectionHeader`, `make`, `_DSNavItemButton`, `DSSegmented`, `TestDSProgressBarShimmer`, `DSDialogAction`, `pyqt6_qtwidgets`, `DSStatCard`, `make`, `components/badges/badge.py`, `DSCircle`, `DSInputGroup`, `DSNotice`, `test_loading.py`, `DSLabel`, `DSLoading`, `SignalRecorderMock`, `make_notice`, `DSStatusBar`, `DSDetailList`, `DSEmptyState`, `_DSTableView`, `buttons/__init__.py`, `make`, `DSDateInput`, `.set_header`, `frames`, `_DSSegmentButton`, `make`, `DSTextCell`, `_DSSearchDelegate`, `DSBarChart`, `Hashable`, `TestStatusType`, `components/tables/table.py`, `test_tabs.py`, `DSScrollArea`, `DSCollapsibleCard`, `DSInputType`, `MethodSpy`, `.__init__`, `make_avatar`, `test_progress_bar.py`, `.__init__`, `text_color`, `make`, `DSScrollBar`, `._update_height`, `.__init__`, `.dark_brand`, `test_notice.py`, `DSContainer`, `label_of`, `_DSCheckboxItem`, `test_badge.py`, `make`, `_DSCompleter`, `make`, `test_table.py`, `Date`, `ds_scrollbar_setup`, `.from_accent`, `foundation_pages.py`, `_DSInputFrame`, `components/containers/container.py`, `TestPaletteDefaults`, `_DSSlot`, `tokens/__init__.py`, `_border_color`?**
  _High betweenness centrality (0.101) - this node is a cross-community bridge._
- **Are the 96 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 96 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.10256410256410256 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSInputBase`, `.from_pixmap`, `DSButtonBase`, `DSDialog`, `DSCollapsibleCard`, `.blank`, `test_collapsible_card.py`, `_DSNavItemButton`, `make`, `pyqt6_qtwidgets`, `DSAvatarProfile`, `components/__init__.py`, `DSNotice`, `DSLabel`, `DSEmptyState`, `buttons/__init__.py`, `mocks/__init__.py`, `DSDateInput`, `.pixmap`, `._value`, `_DSCollapsibleHeader`, `QColor`, `.from_icon`, `_DSSearchDelegate`, `.is_icon`, `DSButton`, `DSImageLabel`, `DSSidebar`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_search.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13170731707317074 - nodes in this community are weakly interconnected._