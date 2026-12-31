# Graph Report - MC-DesignSystem  (2026-12-31)

## Corpus Check
- 337 files · ~135,064 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 5921 nodes · 13492 edges · 283 communities (159 shown, 124 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 1099 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `dbc7c65b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- test_search.py
- release-type
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- write_wiki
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
- TestSelectInputSearch
- _DSTableModel
- TestCheckbox
- DSSectionHeader
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- SignalRecorderMock
- TestDSProgressBar
- make_dialog
- test_story_code.py
- TestMaskHandler
- DSSelectable
- bump
- __main__.py
- _DSLazyCells
- DSImage
- DSStatCard
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- TestNoticeIconAlignment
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
- _header
- make
- TestInputMask
- SnapshotReport
- standardize
- make_notice
- helpers/__init__.py
- DSDetailList
- DSEmptyState
- DSHoverable
- _DSTableView
- TestTableIdentifier
- DSButtonType
- DSTableSection
- TestIdentifiable
- ButtonBaseHostMock
- test_bar_chart.py
- DSDateInput
- .set_header
- frames
- test_selectable.py
- api.py
- _DSCollapsibleHeader
- DSTable
- _DSSegmentButton
- DSStatusBar
- TestHoverable
- make
- make_empty
- .from_icon
- DSSectionCell
- _DSSearchDelegate
- DSBarChart
- _DSSegmentLayout
- DSBadge
- make_rows
- LoadingHandlerSpy
- DSViewCell
- TestStatusType
- DSButton
- test_package.py
- test_identifiable.py
- snapshot.py
- masks/types.py
- TestIcon
- components/tables/table.py
- test_segmented.py
- TestTabsNative
- test_base.py
- test_tabs.py
- DSMaskable
- TestInputValidator
- make_loading
- DSDialogModel
- DSNavItem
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
- mocks/__init__.py
- DSButtonBase
- ComponentPages
- _DSDateEdit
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
- pyqt6_qtcore
- test_progress_bar.py
- test_widget_slot.py
- ink_bounds
- with
- dialogs/__init__.py
- is_running
- ReadOnlyHostSpy
- make
- TestBlinkAnimation
- component_slug
- DSDetailRow
- DSInputValidator
- make
- qss_color
- read_asset
- DSSelectCTA
- MC Design System
- test_pages.py
- test_input_mask.py
- component_pages.py
- TestShimmerAnimation
- DSTextColorable
- test_build.py
- _DSTableCells
- conftest.py
- make
- release.yml
- site
- DSSidebar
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
- _DSBarChartCanvas
- type_text
- ds_paint_bar
- environment
- re
- steps
- make
- Date
- test_badge.py
- SizedWidgetStub
- .pixmap
- DSBarChartItem
- test_area_input.py
- make_profile
- DSImageLabel
- _DSMovieFrame
- DSPalette
- DSRoundable
- stories/cards/collapsible_card.py
- ref
- TestTextColor
- dialogs/test_types.py
- ds_paint_box
- stories/tables/table.py
- _DSCompleter
- site
- select_story_ids
- TestTableLiveCell
- foundation_pages.py
- pull_request_template.md
- with
- TestPaletteable
- _Clock
- _list
- _DSInputFrame
- TestDSBarChartIdentifier
- stories/buttons/button.py
- _DSSearchPopup
- .from_accent
- TestBadgeBorder
- items
- IdentifiableHostMock
- inspect
- permissions
- DSReadOnly
- components/feedback/notice.py
- charts/types.py
- components/feedback/empty_state.py
- fold
- _DSNoticeLayout
- card_paint.py
- TestCollapsibleCardFocusRing
- big_table
- TestSegmentedIndicator
- stories/indicators/progress_bar.py
- _DSSlot
- site-publish.yml
- tokens/__init__.py
- tag
- _border_color
- DSAnimation
- TestScrollAreaBuild
- DSTypographyToken
- TestCorner
- test_maskable.py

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
- `build()` --calls--> `DSNotice`  [INFERRED]
  tests/components/feedback/test_notice.py → src/mc_designsystem/components/feedback/notice.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py

## Import Cycles
- None detected.

## Communities (283 total, 124 thin omitted)

### Community 1 - "test_search.py"
Cohesion: 0.13
Nodes (11): bold(), end_of(), make(), build(), paint(), TestSearchDelegateCTA, TestSearchDelegateMatch, TestSearchDelegateTrailing (+3 more)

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
Cohesion: 0.14
Nodes (9): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+1 more)

### Community 6 - "write_wiki"
Cohesion: 0.10
Nodes (11): call(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki(), root() (+3 more)

### Community 7 - "make"
Cohesion: 0.14
Nodes (7): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (10): DSDialog, DSDialogAction, build(), TestDialogIdentifier, _confirm(), _form(), _form_error(), _notice() (+2 more)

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
Cohesion: 0.08
Nodes (12): DSTextInput, TestTextInputIdentifier, build(), _disabled(), _error(), _error_icon(), _filled(), _focus_editor() (+4 more)

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "test_collapsible_card.py"
Cohesion: 0.14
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

### Community 23 - "DSCheckbox"
Cohesion: 0.11
Nodes (5): DSCheckbox, TestCheckboxIdentifier, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (6): DSSelectInput, TestSelectInputIdentifier, _custom_icon(), _disabled(), _error(), _select()

### Community 25 - "render"
Cohesion: 0.11
Nodes (11): _advance(), _assert_underlined(), _changed_bounds(), _enter(), render(), _show_idle(), shown(), _strongest_color() (+3 more)

### Community 26 - "scrolling.py"
Cohesion: 0.28
Nodes (4): _drag(), _point_at(), _press(), _release()

### Community 27 - "parametrize"
Cohesion: 0.24
Nodes (3): TestNoticeBackground, TestNoticeHeight, TestNoticeLinkActivation

### Community 29 - "_DSTableModel"
Cohesion: 0.05
Nodes (4): create(), _DSTableModel, _DSSectionLines, DSTableBand

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "DSSectionHeader"
Cohesion: 0.15
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 33 - "make"
Cohesion: 0.07
Nodes (4): make(), TestButton, TestButtonPainting, build()

### Community 35 - "DSSegmented"
Cohesion: 0.09
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "SignalRecorderMock"
Cohesion: 0.15
Nodes (12): activate_first(), add_label(), drawn_icons(), emitted(), picked(), record_ctas(), requested(), search_host() (+4 more)

### Community 38 - "TestDSProgressBar"
Cohesion: 0.11
Nodes (4): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint

### Community 39 - "make_dialog"
Cohesion: 0.14
Nodes (5): make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogWidth

### Community 40 - "test_story_code.py"
Cohesion: 0.21
Nodes (6): story_code(), _run(), _story(), TestStoryCode, _with_code(), build()

### Community 41 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 44 - "__main__.py"
Cohesion: 0.10
Nodes (12): without_images(), write_components(), write_foundations(), _build(), _check_fonts(), _config(), _home(), main() (+4 more)

### Community 46 - "DSImage"
Cohesion: 0.06
Nodes (6): DSAvatar, DSImage, DSImageable, DSPaletteable, DSLabelStyle, TestAvatarIdentifier

### Community 47 - "DSStatCard"
Cohesion: 0.11
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (12): _check_mode(), _DSAreaEdit, DSAreaInput, DSSizeMode, build(), TestAreaInputIdentifier, _area(), _disabled() (+4 more)

### Community 50 - "DSAvatarProfile"
Cohesion: 0.13
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 51 - "DSBadgeSize"
Cohesion: 0.16
Nodes (4): ds_badge_size(), ds_paint_badge(), _ds_text_size(), DSBadgeSize

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.06
Nodes (7): DSCircle, DSBlinkAnimation, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.07
Nodes (10): _story(), _hover_month(), _hover_last(), logo_image(), focus(), hover(), DSMotionStory, DSPendingStory (+2 more)

### Community 57 - "DSNotice"
Cohesion: 0.07
Nodes (3): DSNotice, TestNoticeIdentifier, _notice()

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
Nodes (3): DSLabel, TestLabelIdentifier, _label()

### Community 63 - "_header"
Cohesion: 0.16
Nodes (3): _header(), TestCollapsibleCardInteraction, TestCollapsibleCardState

### Community 64 - "make"
Cohesion: 0.19
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.13
Nodes (6): pytest_collection_modifyitems(), pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "standardize"
Cohesion: 0.10
Nodes (19): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+11 more)

### Community 68 - "make_notice"
Cohesion: 0.13
Nodes (5): make_notice(), build(), small_text(), TestNotice, TestNoticeTrailing

### Community 69 - "helpers/__init__.py"
Cohesion: 0.06
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 71 - "DSEmptyState"
Cohesion: 0.11
Nodes (5): DSEmptyState, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 73 - "_DSTableView"
Cohesion: 0.06
Nodes (4): _DSLiveCell, _DSHeader, _DSRowDelegate, _DSTableView

### Community 74 - "TestTableIdentifier"
Cohesion: 0.16
Nodes (3): TestTableIdentifier, identified_table(), table_rows()

### Community 75 - "DSButtonType"
Cohesion: 0.10
Nodes (4): DSButtonType, DSButtonWidth, _button_row(), _warning()

### Community 76 - "DSTableSection"
Cohesion: 0.04
Nodes (13): DSTableRow, DSTableSection, HeaderSpy, make(), build(), sections(), table(), TestTableSectionCards (+5 more)

### Community 78 - "TestIdentifiable"
Cohesion: 0.15
Nodes (4): build(), make(), named(), TestIdentifiable

### Community 79 - "ButtonBaseHostMock"
Cohesion: 0.12
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "test_bar_chart.py"
Cohesion: 0.22
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 83 - "frames"
Cohesion: 0.09
Nodes (8): frames(), record(), _changed(), _story(), TestMotion, _draw(), TestSnapshotHover, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 89 - "DSStatusBar"
Cohesion: 0.07
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 91 - "TestHoverable"
Cohesion: 0.11
Nodes (5): enter(), host(), leave(), TestHoverable, HoverableHostSpy

### Community 92 - "make"
Cohesion: 0.18
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.18
Nodes (3): make_empty(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_icon"
Cohesion: 0.09
Nodes (9): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, _icon_label() (+1 more)

### Community 95 - "DSSectionCell"
Cohesion: 0.07
Nodes (8): DSBadgeCell, DSCellOption, DSSectionCell, DSTextCell, DSTableBadge, painted(), TestBadgeCell, TestTextCell

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "LoadingHandlerSpy"
Cohesion: 0.11
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 103 - "DSViewCell"
Cohesion: 0.15
Nodes (3): _DSSectionViewPainter, _DSViewPainter, DSViewCell

### Community 105 - "DSButton"
Cohesion: 0.07
Nodes (5): DSButton, build(), TestButtonIdentifier, _press(), _button()

### Community 106 - "test_package.py"
Cohesion: 0.16
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 108 - "snapshot.py"
Cohesion: 0.13
Nodes (6): TestSnapshots, baseline_path(), font_report(), main(), missing_ids(), highlight_diff()

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "components/tables/table.py"
Cohesion: 0.06
Nodes (19): _DSBand, column_cell(), band_style(), cell_content_rect(), cell_text(), column_key(), column_style(), header_font() (+11 more)

### Community 112 - "test_segmented.py"
Cohesion: 0.13
Nodes (7): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard, TestSegmentedLayout, reference_option_rects()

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
Cohesion: 0.22
Nodes (4): make_loading(), movie_of(), TestLoadingIdentifier, TestLoadingPlayback

### Community 119 - "DSDialogModel"
Cohesion: 0.18
Nodes (3): DSDialogModel, labels(), TestDSDialogHeader

### Community 120 - "DSNavItem"
Cohesion: 0.23
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.04
Nodes (19): DSTableColumn, CellSpy, columns(), make(), build(), rows(), _SpyView, table() (+11 more)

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

### Community 133 - "mocks/__init__.py"
Cohesion: 0.11
Nodes (9): CallbackRecorderMock, FontDatabaseMock, DrawnText, alphas(), blink(), target(), positions(), slide() (+1 more)

### Community 134 - "DSButtonBase"
Cohesion: 0.12
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 139 - "TestSelectInputFooter"
Cohesion: 0.17
Nodes (4): echo(), footer_of(), TestSelectInputFooter, spy()

### Community 140 - "test_animation.py"
Cohesion: 0.16
Nodes (5): color_of(), parent(), TestAnimationMovie, TestAnimationSources, animated_bytes()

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

### Community 151 - "DSOption"
Cohesion: 0.06
Nodes (6): DSOption, make(), build(), TestSelectInputIcon, TestSelectInputOptions, TestOption

### Community 152 - "pyqt6_qtcore"
Cohesion: 0.04
Nodes (3): _DSLoopAnimation, DSShimmerAnimation, DSSlideAnimation

### Community 153 - "test_progress_bar.py"
Cohesion: 0.09
Nodes (8): TestDSProgressBarIdentifier, TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarShimmer, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - "ink_bounds"
Cohesion: 0.27
Nodes (3): _is_light(), TestButtonTextElision, ink_bounds()

### Community 156 - "with"
Cohesion: 0.20
Nodes (10): steps, id, uses, with, name, path, pinned-versions, skip-existing (+2 more)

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

### Community 167 - "qss_color"
Cohesion: 0.05
Nodes (15): _calendar_qss(), _view_style(), _bar_style(), ds_scrollbar_setup(), DSScrollBar, _orientation_style(), qss_color(), send_enter() (+7 more)

### Community 168 - "read_asset"
Cohesion: 0.17
Nodes (4): read_asset(), ReadAssetSpy, TestReadAsset, TestFontFamily

### Community 171 - "test_pages.py"
Cohesion: 0.08
Nodes (8): slug(), ComponentDoc, parse(), TestParse, TestBuild, TestCatalog, TestComponentPages, TestFoundationPages

### Community 174 - "TestShimmerAnimation"
Cohesion: 0.12
Nodes (4): positions(), shimmer(), target(), TestShimmerAnimation

### Community 176 - "test_build.py"
Cohesion: 0.13
Nodes (9): builds(), use(), folders(), TestBuild, empty_page(), TestFonts, TestUnfinished, TestVersion (+1 more)

### Community 179 - "conftest.py"
Cohesion: 0.09
Nodes (15): load_fonts(), build(), build(), add(), _fonts(), _icon_font_warmed(), image(), pytest_runtest_makereport() (+7 more)

### Community 180 - "make"
Cohesion: 0.18
Nodes (4): make(), _rect(), TestStatusBar, TestStatusBarAccessory

### Community 181 - "release.yml"
Cohesion: 0.25
Nodes (7): jobs, release, name, uses, with, qt, release-type

### Community 182 - "site"
Cohesion: 0.25
Nodes (8): cancel-in-progress, group, site, concurrency, if, name, needs, runs-on

### Community 184 - "DSSidebar"
Cohesion: 0.17
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 187 - "test_notice.py"
Cohesion: 0.19
Nodes (10): _click_across(), _document(), _lines(), _link_colors(), _links_label(), _rect(), _show(), TestNoticeLinks (+2 more)

### Community 190 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 191 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 192 - "DSContainer"
Cohesion: 0.10
Nodes (6): DSContainer, color_at(), TestContainer, TestContainerIdentifier, TestContainerShadow, _container()

### Community 194 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 195 - "label_of"
Cohesion: 0.18
Nodes (3): label_of(), TestLoadingLayout, TestLoadingText

### Community 199 - "type_text"
Cohesion: 0.15
Nodes (5): row_label(), shown(), TestSelectInputCTA, type_text(), type_()

### Community 200 - "ds_paint_bar"
Cohesion: 0.12
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 203 - "re"
Cohesion: 0.08
Nodes (18): broken(), describe(), _missing_copy(), _paths(), plugin(), _board(), _item(), _labels() (+10 more)

### Community 205 - "steps"
Cohesion: 0.29
Nodes (7): PACKAGE_URL, VERSION, steps, env, name, run, shell

### Community 206 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 208 - "test_badge.py"
Cohesion: 0.14
Nodes (5): background(), border_color(), dot_color(), rendered(), TestBadgeIdentifier

### Community 209 - "SizedWidgetStub"
Cohesion: 0.17
Nodes (5): _destroyed_flag(), _flush_deletes(), show(), TestCollapsibleCardContent, SizedWidgetStub

### Community 211 - "DSBarChartItem"
Cohesion: 0.17
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 212 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 217 - "DSPalette"
Cohesion: 0.04
Nodes (13): ds_badge_palette(), _palette(), _status_icon(), _divider_color(), with_alpha(), DSPalette, DSPaletteRole, _token() (+5 more)

### Community 218 - "DSRoundable"
Cohesion: 0.11
Nodes (4): DSRoundable, DSCorner, Spy, TestRoundable

### Community 219 - "stories/cards/collapsible_card.py"
Cohesion: 0.36
Nodes (5): _card(), _disabled(), _fields(), _focus_header(), _with_icon()

### Community 220 - "ref"
Cohesion: 0.18
Nodes (11): ref, wiki-date, on, workflow_dispatch, default, description, type, default (+3 more)

### Community 222 - "TestTextColor"
Cohesion: 0.22
Nodes (3): _center(), ColorLabel, TestTextColor

### Community 223 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 225 - "stories/tables/table.py"
Cohesion: 0.27
Nodes (8): _actions_cell(), _column_highlight(), _column_style(), _columns(), _hover_second_row(), _row_highlight(), _table(), _widget_cells()

### Community 227 - "site"
Cohesion: 0.20
Nodes (10): cancel-in-progress, group, name, url, jobs, site, concurrency, environment (+2 more)

### Community 231 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 232 - "pull_request_template.md"
Cohesion: 0.22
Nodes (8): Ajustes feitos, Bugs found, Como funciona, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 236 - "with"
Cohesion: 0.22
Nodes (9): steps, id, uses, with, pinned-versions, ref, tag, versions (+1 more)

### Community 237 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 242 - "stories/buttons/button.py"
Cohesion: 0.39
Nodes (6): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of()

### Community 247 - "items"
Cohesion: 0.33
Nodes (4): items(), sidebar(), TestSidebarGroups, with_header()

### Community 252 - "permissions"
Cohesion: 0.40
Nodes (5): contents, id-token, pages, pull-requests, permissions

### Community 257 - "components/feedback/empty_state.py"
Cohesion: 0.06
Nodes (8): DSContainerStyle, _style_for(), ds_set_style_role(), ds_style_selector(), DSStyleRole, roles_of(), selector_lines(), TestStyleRole

### Community 258 - "fold"
Cohesion: 0.13
Nodes (4): find_match(), fold(), TestFindMatch, TestFold

### Community 261 - "card_paint.py"
Cohesion: 0.18
Nodes (3): ds_card_mask(), ds_paint_card(), _mask()

### Community 269 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (15): DSColorTokens, _DSPalette, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSShadowConfig, DSShadows (+7 more)

### Community 270 - "tag"
Cohesion: 0.50
Nodes (4): tag, default, description, type

### Community 273 - "DSAnimation"
Cohesion: 0.12
Nodes (8): DSAnimation, build(), from_bytes(), from_file(), _loading(), build(), _moving(), loading_animation()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1851 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **124 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `components/feedback/empty_state.py`, `TestCollapsibleCardFocusRing`, `DSDialog`, `_DSSlot`, `tokens/__init__.py`, `test_collapsible_card.py`, `DSInputType`, `_border_color`, `.__init__`, `DSIcon`, `make_avatar`, `DSTypographyToken`, `DSCheckbox`, `pyqt6_qtcore`, `render`, `test_progress_bar.py`, `ink_bounds`, `DSSelectInput`, `TestCheckbox`, `make`, `make`, `DSSegmented`, `make`, `qss_color`, `make_dialog`, `DSImage`, `DSStatCard`, `DSAreaInput`, `DSTextColorable`, `make`, `DSCircle`, `.__init__`, `DSInputGroup`, `DSNotice`, `.dark_brand`, `test_notice.py`, `DSLabel`, `DSLoading`, `DSContainer`, `label_of`, `make_notice`, `helpers/__init__.py`, `DSDetailList`, `DSHoverable`, `_DSTableView`, `DSButtonType`, `DSTableSection`, `make`, `Date`, `test_badge.py`, `DSDateInput`, `.set_header`, `frames`, `_DSSegmentButton`, `make`, `_DSSearchDelegate`, `DSBarChart`, `_DSCompleter`, `Hashable`, `foundation_pages.py`, `TestStatusType`, `TestPaletteable`, `components/tables/table.py`, `_DSInputFrame`, `test_tabs.py`, `.from_accent`, `DSTableColumn`, `DSScrollArea`, `components/feedback/notice.py`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 97 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 97 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.1076923076923077 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `DSInputBase`, `components/feedback/empty_state.py`, `.from_pixmap`, `DSButtonBase`, `DSDialog`, `DSCollapsibleCard`, `test_collapsible_card.py`, `DSIcon`, `story_code.py`, `pyqt6_qtcore`, `_DSNavItemButton`, `make`, `DSTextColorable`, `DSAvatarProfile`, `components/__init__.py`, `DSNotice`, `DSLabel`, `DSEmptyState`, `DSButtonType`, `ButtonBaseHostMock`, `DSDateInput`, `.pixmap`, `_DSCollapsibleHeader`, `DSImageLabel`, `.icon_color`, `DSPalette`, `.from_icon`, `_DSSearchDelegate`, `.is_icon`, `DSButton`, `DSNavItem`, `components/feedback/notice.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_search.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1329268292682927 - nodes in this community are weakly interconnected._