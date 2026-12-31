# Graph Report - MC-DesignSystem  (2026-12-31)

## Corpus Check
- 336 files · ~134,537 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 5875 nodes · 13444 edges · 270 communities (150 shown, 120 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 1099 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cb961f48`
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
- DSIcon
- story_code.py
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- render
- scrolling.py
- parametrize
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
- TestDSProgressBar
- make_dialog
- test_story_code.py
- TestMaskHandler
- DSSelectable
- bump
- _DSPalette
- _DSLazyCells
- pyqt6_qtcore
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
- test_detail_list.py
- test_input_group.py
- DSLabel
- DSLoading
- SignalRecorderMock
- make
- TestInputMask
- SnapshotReport
- standardize
- make_notice
- DSIdentifiable
- DSDetailList
- DSEmptyState
- DSHoverable
- _DSTableView
- TestTableIdentifier
- DSButtonType
- DSTableSection
- TestIdentifiable
- mocks/__init__.py
- test_bar_chart.py
- DSDateInput
- .set_header
- motion.py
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
- DSViewCell
- TestStatusType
- DSButton
- TestComponentsRender
- test_style_role.py
- DSAvatar
- masks/types.py
- TestIcon
- components/tables/table.py
- TestSegmentedKeyboard
- TestTabsNative
- make
- make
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
- DSCollapsibleCard
- DSDigitSpec
- TestSelectInputFooter
- test_animation.py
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
- render
- test_widget_slot.py
- ink_bounds
- steps
- dialogs/types.py
- test_segmented.py
- ReadOnlyHostSpy
- DSShadowConfig
- make
- TestBlinkAnimation
- component_slug
- DSDetailRow
- DSInputValidator
- make
- DSScrollBar
- _fonts.py
- DSSelectCTA
- MC Design System
- component_pages.py
- test_input_mask.py
- DSSizeMode
- TestShimmerAnimation
- DSTextColorable
- test_build.py
- _DSTableCells
- snapshot.py
- make
- release.yml
- site
- TestSidebarItems
- .dark_brand
- test_notice.py
- TestSidebarHeader
- test_icon_size.py
- publish
- test_checkbox.py
- DSContainer
- test_size_mode.py
- permissions
- label_of
- TestDSDetailListIdentifier
- DSBarChartItem
- stories/inputs/select_input.py
- TestSelectInputCTA
- ds_paint_bar
- environment
- re
- env
- _DSCheckboxItem
- test_badge.py
- SizedWidgetStub
- .pixmap
- TestDSBarChartStyle
- test_area_input.py
- make_profile
- TestTableColumns
- _DSMovieFrame
- DSPalette
- DSRoundable
- _card
- .test_qss_color
- TestImageCache
- TestTextColor
- TestDSDialogActionRole
- ds_paint_box
- _DSCompleter
- TestTableLiveCell
- ds_scrollbar_setup
- TestDSBarChartIdentifier
- _DSSearchPopup
- .from_accent
- TestDSProgressBarIdentifier
- inspect
- ds_paint_card
- DSReadOnly
- _DSWidgetSlot
- charts/types.py
- components/containers/container.py
- fold
- _DSNoticeLayout
- _DSRowDelegate
- TestCollapsibleCardFocusRing
- _DSSlot
- components/__init__.py
- _border_color
- loading_animation
- HoverableHostSpy
- TestScrollAreaBuild
- TestTextStyle
- TestSelectableOnWidgets
- test_corner.py
- TestCellKind
- TestMaskable

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 221 edges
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
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `_file()` --uses--> `DSMotionStory`  [INFERRED]
  docs_site/component_pages.py → tests/support/story.py

## Import Cycles
- None detected.

## Communities (270 total, 120 thin omitted)

### Community 1 - "test_search.py"
Cohesion: 0.12
Nodes (12): bold(), end_of(), make(), build(), paint(), TestSearchDelegateCTA, TestSearchDelegateMatch, TestSearchDelegateTrailing (+4 more)

### Community 2 - "release-type"
Cohesion: 0.20
Nodes (10): release-type, on, push, workflow_dispatch, branches, default, description, options (+2 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.05
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.12
Nodes (10): click(), form(), build(), form_with(), build(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog() (+2 more)

### Community 6 - "__main__.py"
Cohesion: 0.06
Nodes (19): without_images(), write_foundations(), _check_fonts(), _config(), _home(), main(), _wiki(), call() (+11 more)

### Community 7 - "make"
Cohesion: 0.14
Nodes (7): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (10): DSDialog, DSDialogAction, TestDialogIdentifier, TestDSDialogAction, _confirm(), _form(), _form_error(), _notice() (+2 more)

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

### Community 14 - "test_collapsible_card.py"
Cohesion: 0.13
Nodes (7): _is_blue(), _is_red(), _snapshot(), TestCollapsibleCardIdentifier, TestCollapsibleCardImage, TestCollapsibleCardRequired, TestCollapsibleCardTitle

### Community 18 - "DSIcon"
Cohesion: 0.06
Nodes (11): _ink_center(), _measure_ink_center(), DSIconLabel, glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon (+3 more)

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
Cohesion: 0.13
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 25 - "render"
Cohesion: 0.08
Nodes (13): _advance(), _assert_underlined(), _changed_bounds(), _enter(), render(), _show_idle(), shown(), _strongest_color() (+5 more)

### Community 26 - "scrolling.py"
Cohesion: 0.28
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 27 - "parametrize"
Cohesion: 0.19
Nodes (4): _click_across(), TestNoticeBackground, TestNoticeHeight, TestNoticeLinkActivation

### Community 28 - "type_text"
Cohesion: 0.08
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "_DSTableModel"
Cohesion: 0.05
Nodes (3): create(), _DSTableModel, _DSSectionLines

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "DSSectionHeader"
Cohesion: 0.15
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 35 - "DSSegmented"
Cohesion: 0.09
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.09
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.23
Nodes (10): activate_first(), add_label(), drawn_icons(), emitted(), picked(), record_ctas(), requested(), search_host() (+2 more)

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.19
Nodes (4): make_dialog(), TestDSDialogActionPalette, TestDSDialogContentAndActions, TestDSDialogWidth

### Community 40 - "test_story_code.py"
Cohesion: 0.21
Nodes (6): story_code(), _run(), _story(), TestStoryCode, _with_code(), build()

### Community 41 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 46 - "pyqt6_qtcore"
Cohesion: 0.04
Nodes (9): DSImage, DSImageable, DSIdentifierPart, ds_set_style_role(), ds_style_selector(), DSStyleRole, DSColoredLabel, DSIconSize (+1 more)

### Community 47 - "DSStatCard"
Cohesion: 0.10
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.10
Nodes (9): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error(), _error_icon(), _help_text() (+1 more)

### Community 50 - "DSAvatarProfile"
Cohesion: 0.08
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 51 - "DSBadgeSize"
Cohesion: 0.16
Nodes (4): ds_badge_size(), ds_paint_badge(), _ds_text_size(), DSBadgeSize

### Community 52 - "_show"
Cohesion: 0.31
Nodes (4): _rect(), _show(), TestNoticeIconAlignment, _text_label()

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.06
Nodes (7): DSCircle, DSBlinkAnimation, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSStory"
Cohesion: 0.05
Nodes (23): _story(), _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of(), _focus_header() (+15 more)

### Community 57 - "DSNotice"
Cohesion: 0.08
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 58 - "test_loading.py"
Cohesion: 0.14
Nodes (8): box_of(), flush_deleted(), own_painting(), painted_area(), solid(), TestLoadingAnimation, TestLoadingBox, PaintSpy

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.09
Nodes (3): DSLabel, TestLabelIdentifier, _icon_label()

### Community 63 - "SignalRecorderMock"
Cohesion: 0.15
Nodes (5): _header(), TestCollapsibleCardInteraction, TestCollapsibleCardState, selected(), SignalRecorderMock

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
Nodes (4): make_notice(), small_text(), TestNotice, TestNoticeTrailing

### Community 69 - "DSIdentifiable"
Cohesion: 0.06
Nodes (9): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, build(), Page, TestIdentifierKeySegment (+1 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.11
Nodes (4): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier

### Community 73 - "_DSTableView"
Cohesion: 0.07
Nodes (3): _DSLiveCell, _DSHeader, _DSTableView

### Community 74 - "TestTableIdentifier"
Cohesion: 0.16
Nodes (3): TestTableIdentifier, identified_table(), table_rows()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (4): DSButtonType, DSButtonWidth, _button_row(), _warning()

### Community 76 - "DSTableSection"
Cohesion: 0.05
Nodes (12): DSSectionCell, DSTableRow, DSTableSection, make(), build(), sections(), table(), TestTableSectionCards (+4 more)

### Community 78 - "TestIdentifiable"
Cohesion: 0.15
Nodes (4): build(), make(), named(), TestIdentifiable

### Community 79 - "mocks/__init__.py"
Cohesion: 0.07
Nodes (7): image_widget(), ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock, DrawnText

### Community 80 - "test_bar_chart.py"
Cohesion: 0.19
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.05
Nodes (10): _DSDateEdit, DSDateInput, _to_qdate(), make(), build(), TestDateInput, TestDateInputIdentifier, _date_input() (+2 more)

### Community 83 - "motion.py"
Cohesion: 0.08
Nodes (9): _Clock, frames(), record(), _changed(), _story(), TestMotion, _draw(), TestSnapshotHover (+1 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.24
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.08
Nodes (23): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+15 more)

### Community 87 - "DSTable"
Cohesion: 0.05
Nodes (7): _check_mode(), DSTable, _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_icon"
Cohesion: 0.14
Nodes (4): DSImageLabel, TestImageLabel, TestImageBuild, TestImageResolved

### Community 95 - "DSTextCell"
Cohesion: 0.07
Nodes (8): DSBadgeCell, DSCellOption, DSTextCell, option(), painted(), TestBadgeCell, TestCellOption, TestTextCell

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 103 - "DSViewCell"
Cohesion: 0.08
Nodes (5): _DSSectionViewPainter, _DSViewPainter, DSViewCell, HeaderSpy, TestTableSectionHeader

### Community 105 - "DSButton"
Cohesion: 0.07
Nodes (5): DSButton, build(), TestButtonIdentifier, _press(), _button()

### Community 106 - "TestComponentsRender"
Cohesion: 0.22
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 107 - "test_style_role.py"
Cohesion: 0.11
Nodes (3): roles_of(), selector_lines(), TestStyleRole

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "components/tables/table.py"
Cohesion: 0.05
Nodes (23): _DSBand, column_cell(), band_style(), cell_content_rect(), cell_text(), column_key(), column_style(), header_font() (+15 more)

### Community 112 - "TestSegmentedKeyboard"
Cohesion: 0.25
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "make"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 115 - "make"
Cohesion: 0.16
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 118 - "make_loading"
Cohesion: 0.20
Nodes (5): advance(), make_loading(), movie_of(), TestLoadingIdentifier, TestLoadingPlayback

### Community 119 - "DSDialogModel"
Cohesion: 0.15
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel

### Community 120 - "DSSidebar"
Cohesion: 0.13
Nodes (11): DSSidebar, DSNavGroup, DSNavItem, items(), sidebar(), TestSidebarGroups, TestSidebarIdentifier, with_header() (+3 more)

### Community 122 - "DSTableColumn"
Cohesion: 0.06
Nodes (15): DSTableColumn, CellSpy, columns(), make(), build(), rows(), table(), TestTableColumnStyle (+7 more)

### Community 125 - "DSScrollArea"
Cohesion: 0.18
Nodes (4): DSScrollArea, _pixels(), TestScrollAreaPalette, _scroll_area()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - ".from_pixmap"
Cohesion: 0.08
Nodes (5): load(), TestImageBlank, TestImagePadded, TestImageSized, TestImageSources

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 132 - "on_modal"
Cohesion: 0.12
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.23
Nodes (4): CallbackRecorderMock, alphas(), blink(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.12
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 139 - "TestSelectInputFooter"
Cohesion: 0.16
Nodes (4): echo(), footer_of(), TestSelectInputFooter, spy()

### Community 140 - "test_animation.py"
Cohesion: 0.16
Nodes (5): color_of(), from_bytes(), TestAnimationMovie, TestAnimationSources, animated_bytes()

### Community 142 - "DSNoticeLink"
Cohesion: 0.19
Nodes (3): DSNoticeLink, TestNoticeLink, _links()

### Community 144 - "MethodSpy"
Cohesion: 0.14
Nodes (5): TestImageable, palette_case(), make(), TestPaletteable, MethodSpy

### Community 147 - "inputs/test_read_only.py"
Cohesion: 0.13
Nodes (11): _token(), border(), clipboard(), closest(), field(), fill(), focus(), has_ring() (+3 more)

### Community 148 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

### Community 151 - "DSOption"
Cohesion: 0.07
Nodes (6): DSOption, make(), build(), TestSelectInputIcon, TestSelectInputOptions, TestOption

### Community 152 - "_DSLoopAnimation"
Cohesion: 0.11
Nodes (3): _DSLoopAnimation, DSShimmerAnimation, DSSlideAnimation

### Community 153 - "render"
Cohesion: 0.10
Nodes (7): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarShimmer, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "ink_bounds"
Cohesion: 0.17
Nodes (5): _is_light(), TestButtonTextElision, TestImageTinted, ink(), ink_bounds()

### Community 156 - "steps"
Cohesion: 0.18
Nodes (12): steps, steps, id, name, run, shell, uses, with (+4 more)

### Community 158 - "test_segmented.py"
Cohesion: 0.11
Nodes (5): TestSegmentedIndicator, TestSegmentedLayout, TestTabsAnimation, is_running(), reference_option_rects()

### Community 159 - "ReadOnlyHostSpy"
Cohesion: 0.15
Nodes (3): ReadOnlyHostSpy, host(), TestReadOnlyMixin

### Community 161 - "make"
Cohesion: 0.10
Nodes (8): any_field(), make(), build(), message_of(), shown_message(), TestInputBase, TestInputBaseHelpText, TestInputBaseStatusImage

### Community 163 - "component_slug"
Cohesion: 0.13
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 166 - "make"
Cohesion: 0.10
Nodes (9): bounds(), is_blue(), is_red(), make(), build(), shown(), TestLabel, TestLabelImage (+1 more)

### Community 167 - "DSScrollBar"
Cohesion: 0.08
Nodes (7): DSScrollBar, big_table(), send_enter(), send_leave(), TestScrollBarHover, TestScrollBarStyle, show()

### Community 168 - "_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), DSFontFamilyToken, load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 171 - "component_pages.py"
Cohesion: 0.05
Nodes (13): ComponentPages, _file(), slug(), write_components(), ComponentDoc, parse(), with_imports(), TestParse (+5 more)

### Community 173 - "DSSizeMode"
Cohesion: 0.21
Nodes (3): _check_mode(), _check_mode(), DSSizeMode

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 176 - "test_build.py"
Cohesion: 0.11
Nodes (11): _build(), unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts (+3 more)

### Community 179 - "snapshot.py"
Cohesion: 0.06
Nodes (17): build(), build(), add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host() (+9 more)

### Community 180 - "make"
Cohesion: 0.15
Nodes (5): make(), _rect(), TestStatusBar, TestStatusBarAccessory, TestStatusBarIdentifier

### Community 181 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 182 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 187 - "test_notice.py"
Cohesion: 0.23
Nodes (6): _document(), _lines(), _link_colors(), _links_label(), TestNoticeLinks, _visible_text()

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
Cohesion: 0.18
Nodes (3): label_of(), TestLoadingLayout, TestLoadingText

### Community 197 - "DSBarChartItem"
Cohesion: 0.15
Nodes (4): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem

### Community 198 - "stories/inputs/select_input.py"
Cohesion: 0.53
Nodes (4): _custom_icon(), _disabled(), _error(), _select()

### Community 199 - "TestSelectInputCTA"
Cohesion: 0.14
Nodes (3): row_label(), shown(), TestSelectInputCTA

### Community 200 - "ds_paint_bar"
Cohesion: 0.16
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 203 - "re"
Cohesion: 0.08
Nodes (18): broken(), describe(), _missing_copy(), _paths(), plugin(), _board(), _item(), _labels() (+10 more)

### Community 205 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 208 - "test_badge.py"
Cohesion: 0.10
Nodes (6): background(), border_color(), dot_color(), rendered(), TestBadgeBorder, TestBadgeIdentifier

### Community 209 - "SizedWidgetStub"
Cohesion: 0.17
Nodes (5): _destroyed_flag(), _flush_deletes(), show(), TestCollapsibleCardContent, SizedWidgetStub

### Community 212 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 217 - "DSPalette"
Cohesion: 0.02
Nodes (21): ds_badge_palette(), _palette(), _status_icon(), _calendar_qss(), _view_style(), _divider_color(), _bar_style(), _orientation_style() (+13 more)

### Community 218 - "DSRoundable"
Cohesion: 0.09
Nodes (5): DSRoundable, DSCorner, DSLayoutTokens, Spy, TestRoundable

### Community 219 - "_card"
Cohesion: 0.40
Nodes (4): _card(), _disabled(), _fields(), _with_icon()

### Community 222 - "TestTextColor"
Cohesion: 0.22
Nodes (3): _center(), ColorLabel, TestTextColor

### Community 230 - "TestTableLiveCell"
Cohesion: 0.10
Nodes (3): _SpyView, TestTableDecoration, TestTableLiveCell

### Community 239 - "ds_scrollbar_setup"
Cohesion: 0.15
Nodes (4): _DSAreaEdit, ds_scrollbar_setup(), TestScrollBarSetup, _list()

### Community 258 - "fold"
Cohesion: 0.13
Nodes (4): find_match(), fold(), TestFindMatch, TestFold

### Community 261 - "_DSRowDelegate"
Cohesion: 0.17
Nodes (3): ds_card_mask(), _mask(), _DSRowDelegate

### Community 269 - "components/__init__.py"
Cohesion: 0.03
Nodes (11): DSPaletteable, DSColorTokens, DSFontFamily, DSIconStyle, DSShadows, DSTypographyTokens, png_path(), search() (+3 more)

### Community 273 - "loading_animation"
Cohesion: 0.18
Nodes (7): build(), from_file(), parent(), _loading(), build(), _moving(), loading_animation()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1822 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **120 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `components/containers/container.py`, `on_modal`, `DSDialog`, `DSCollapsibleCard`, `_DSSlot`, `components/__init__.py`, `test_collapsible_card.py`, `DSInputType`, `_border_color`, `.__init__`, `DSIcon`, `MethodSpy`, `make_avatar`, `DSCheckbox`, `_DSLoopAnimation`, `render`, `render`, `DSSelectInput`, `ink_bounds`, `dialogs/types.py`, `TestCheckbox`, `DSSectionHeader`, `make`, `make`, `DSSegmented`, `DSDetailRow`, `make`, `DSScrollBar`, `make_dialog`, `DSSizeMode`, `pyqt6_qtcore`, `DSStatCard`, `make`, `DSCircle`, `.__init__`, `DSInputGroup`, `.dark_brand`, `test_notice.py`, `DSLabel`, `DSLoading`, `DSContainer`, `label_of`, `make_notice`, `DSEmptyState`, `_DSTableView`, `DSButtonType`, `DSTableSection`, `_DSCheckboxItem`, `test_badge.py`, `DSDateInput`, `.set_header`, `SizedWidgetStub`, `motion.py`, `api.py`, `DSTable`, `_DSSegmentButton`, `make`, `DSTextCell`, `_DSSearchDelegate`, `DSBarChart`, `_DSCompleter`, `Hashable`, `DSViewCell`, `TestStatusType`, `DSAvatar`, `ds_scrollbar_setup`, `components/tables/table.py`, `make`, `.from_accent`, `DSScrollArea`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 97 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 97 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.07657657657657657 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `pyqt6_qtcore` to `DSInputBase`, `.from_pixmap`, `DSButtonBase`, `._paint_image`, `DSDialog`, `DSCollapsibleCard`, `components/__init__.py`, `test_collapsible_card.py`, `DSIcon`, `story_code.py`, `_DSNavItemButton`, `make`, `DSAvatarProfile`, `DSStory`, `DSNotice`, `DSLabel`, `DSEmptyState`, `DSButtonType`, `mocks/__init__.py`, `DSDateInput`, `.pixmap`, `_DSCollapsibleHeader`, `QColor`, `DSPalette`, `.from_icon`, `_DSSearchDelegate`, `.is_icon`, `DSButton`, `DSAvatar`, `DSSidebar`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_search.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12292358803986711 - nodes in this community are weakly interconnected._