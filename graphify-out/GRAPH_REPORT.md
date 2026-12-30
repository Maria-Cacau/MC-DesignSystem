# Graph Report - MC-DesignSystem  (2026-12-30)

## Corpus Check
- 317 files · ~123,038 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 11 file(s) not represented in the graph (top: (none) 5, .toml 2, .css 1)

## Summary
- 5374 nodes · 12306 edges · 268 communities (140 shown, 128 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 980 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `eedca669`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- test_search.py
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
- pyqt6_qtgui
- story_code.py
- wiki-sync
- make
- LoadingHandlerSpy
- DSCheckbox
- DSSelectInput
- render
- stories/inputs/area_input.py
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
- TestDSProgressBarShimmer
- DSDialogAction
- test_story_code.py
- TestMaskHandler
- DSSelectable
- bump
- _DSPalette
- _DSLazyCells
- tokens/__init__.py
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
- motion/__init__.py
- TestTableIdentifier
- buttons/__init__.py
- DSLoadingHandler
- DSContainer
- TestIdentifiable
- ButtonBaseHostMock
- test_bar_chart.py
- DSDateInput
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
- .from_pixmap
- _DSCheckboxItem
- _DSSearchDelegate
- DSBarChart
- _DSSegmentLayout
- DSBadge
- make_rows
- inspect
- TestStatusType
- DSButton
- test_package.py
- TestStyleRole
- ds_apply_part_name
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
- DSSidebar
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- DSScrollArea
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- make
- TestSidebarSelection
- recheck
- on_modal
- mocks/__init__.py
- DSButtonBase
- ComponentPages
- DSAnimation
- DSCollapsibleCard
- DSDigitSpec
- type_text
- test_animation.py
- stories/tables/table.py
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
- .from_icon
- steps
- TestSegmentedIndicator
- DSReadOnly
- DSShadowConfig
- make
- TestBlinkAnimation
- component_slug
- DSDetailRow
- DSInputValidator
- make
- test_colors.py
- conftest.py
- DSSelectCTA
- MC Design System
- parse
- test_input_mask.py
- DSSizeMode
- TestShimmerAnimation
- ds_paint_bar
- test_build.py
- DSTableRow
- SignalRecorderMock
- test_status_bar.py
- release.yml
- site
- TestCheckboxIdentifier
- test_sidebar.py
- .dark_brand
- test_notice.py
- foundation_pages.py
- test_icon_size.py
- publish
- test_checkbox.py
- TestContainer
- images.py
- permissions
- label_of
- TestDSDetailListIdentifier
- DSBarChartItem
- DSSlideAnimation
- TestPaletteable
- _paint
- environment
- re
- env
- TestSidebarItems
- stories/buttons/button.py
- states.py
- .pixmap
- charts/test_types.py
- test_area_input.py
- make_profile
- DSAvatar
- _DSMovieFrame
- DSPalette
- DSBlinkAnimation
- stories/cards/collapsible_card.py
- dialogs/test_types.py
- HoverableHostSpy
- DSMotionStory
- _DSCompleter
- test_size_mode.py
- TestTableDecoration
- test_table.py
- pytest
- test_cell_kind.py
- TestDSBarChartIdentifier
- TestContainerIdentifier
- _DSSearchPopup
- TestDSProgressBarIdentifier
- TestCollapsibleCardFocusRing
- DSStatusType
- is_running
- DSBarChartStyle
- containers/__init__.py
- fold
- _DSNoticeLayout
- _DSAreaEdit
- TestSelectableOnWidgets
- dataclasses
- TestTextStyle

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 205 edges
2. `DSImage` - 89 edges
3. `DSButton` - 79 edges
4. `DSSelectInput` - 77 edges
5. `type_text()` - 77 edges
6. `qss_color()` - 76 edges
7. `DSOption` - 70 edges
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
- `_file()` --uses--> `DSMotionStory`  [INFERRED]
  docs_site/component_pages.py → tests/support/story.py
- `_file()` --uses--> `DSStory`  [INFERRED]
  docs_site/component_pages.py → tests/support/story.py

## Import Cycles
- None detected.

## Communities (268 total, 128 thin omitted)

### Community 1 - "test_search.py"
Cohesion: 0.13
Nodes (11): bold(), end_of(), make(), build(), paint(), TestSearchDelegateCTA, TestSearchDelegateMatch, TestSearchDelegateTrailing (+3 more)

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
Nodes (10): click(), form(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "component_pages.py"
Cohesion: 0.06
Nodes (20): slug(), without_images(), write_components(), write_foundations(), _build(), _check_fonts(), _config(), _home() (+12 more)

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
Cohesion: 0.08
Nodes (12): DSTextInput, TestTextInputIdentifier, build(), _disabled(), _error(), _error_icon(), _filled(), _focus_editor() (+4 more)

### Community 13 - "MC-DesignSystem"
Cohesion: 0.29
Nodes (6): Autor, Documentação, Instalar, MC-DesignSystem, Requisitos, Uso rápido

### Community 14 - "ink_bounds"
Cohesion: 0.11
Nodes (11): _changed_bounds(), _is_light(), TestButtonTextElision, _is_blue(), _is_red(), _snapshot(), TestCollapsibleCardIdentifier, TestCollapsibleCardImage (+3 more)

### Community 18 - "pyqt6_qtgui"
Cohesion: 0.04
Nodes (11): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), DSImage, DSImageable, paint_drop_icon() (+3 more)

### Community 19 - "story_code.py"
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

### Community 23 - "DSCheckbox"
Cohesion: 0.16
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.06
Nodes (6): DSSelectInput, TestSelectInputIdentifier, _custom_icon(), _disabled(), _error(), _select()

### Community 25 - "render"
Cohesion: 0.11
Nodes (10): _advance(), _assert_underlined(), _enter(), render(), _show_idle(), shown(), _strongest_color(), TestButtonText (+2 more)

### Community 26 - "stories/inputs/area_input.py"
Cohesion: 0.10
Nodes (10): _focus_header(), _hover_month(), _hover_last(), focus(), hover(), _drag(), _point_at(), _press() (+2 more)

### Community 27 - "write_wiki"
Cohesion: 0.10
Nodes (11): call(), _convert(), target(), pages(), _slug(), WikiPage, write_wiki(), root() (+3 more)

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
Cohesion: 0.11
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.23
Nodes (8): activate_first(), drawn_icons(), emitted(), picked(), requested(), search_host(), searching(), select()

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 39 - "DSDialogAction"
Cohesion: 0.17
Nodes (4): DSDialogAction, build(), make_dialog(), TestDSDialogContentAndActions

### Community 40 - "test_story_code.py"
Cohesion: 0.21
Nodes (7): story_code(), _draw(), _run(), _story(), TestStoryCode, _with_code(), build()

### Community 41 - "TestMaskHandler"
Cohesion: 0.18
Nodes (6): cursor(), key(), make(), paste(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 46 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (5): DSPaletteable, DSIdentifiable, DSIdentifierPart, DSShadows, DSLabelStyle

### Community 47 - "DSStatCard"
Cohesion: 0.15
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.12
Nodes (9): DSAreaInput, build(), TestAreaInputIdentifier, _area(), _disabled(), _error(), _error_icon(), _help_text() (+1 more)

### Community 49 - "make"
Cohesion: 0.09
Nodes (4): make(), TestBadge, TestBadgeBorder, TestPaletteFromAccent

### Community 50 - "DSAvatarProfile"
Cohesion: 0.10
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "_show"
Cohesion: 0.29
Nodes (4): _rect(), _show(), TestNoticeIconAlignment, _text_label()

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, with, types, jobs, accept (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.07
Nodes (4): DSInputGroup, build(), TestInputGroupIdentifier, _group()

### Community 56 - "components/__init__.py"
Cohesion: 0.10
Nodes (3): _story(), DSStory, DSStoryState

### Community 57 - "DSNotice"
Cohesion: 0.07
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 58 - "test_loading.py"
Cohesion: 0.13
Nodes (9): advance(), box_of(), flush_deleted(), own_painting(), painted_area(), solid(), TestLoadingAnimation, TestLoadingBox (+1 more)

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.12
Nodes (9): field_box_top(), group(), make_group(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth, TestInputGroupLayout (+1 more)

### Community 61 - "DSLabel"
Cohesion: 0.10
Nodes (3): DSLabel, TestLabelIdentifier, _icon_label()

### Community 63 - "SizedWidgetStub"
Cohesion: 0.16
Nodes (5): _destroyed_flag(), _flush_deletes(), show(), TestCollapsibleCardContent, SizedWidgetStub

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
Cohesion: 0.16
Nodes (4): make_notice(), small_text(), TestNotice, TestNoticeTrailing

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSImageLabel"
Cohesion: 0.06
Nodes (10): DSEmptyState, DSIconLabel, DSImageLabel, build(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, TestIconLabel, TestIconLabelIdentifier (+2 more)

### Community 75 - "buttons/__init__.py"
Cohesion: 0.09
Nodes (5): DSButtonType, DSButtonWidth, load(), _button_row(), _warning()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "ButtonBaseHostMock"
Cohesion: 0.12
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "test_bar_chart.py"
Cohesion: 0.21
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.06
Nodes (10): _DSDateEdit, DSDateInput, _to_qdate(), make(), build(), TestDateInput, TestDateInputIdentifier, _date_input() (+2 more)

### Community 83 - "motion.py"
Cohesion: 0.08
Nodes (7): _Clock, frames(), record(), _changed(), _story(), TestMotion, SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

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
Cohesion: 0.09
Nodes (5): load(), TestImageBlank, TestImagePadded, TestImageSized, TestImageSources

### Community 99 - "DSBadge"
Cohesion: 0.12
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 105 - "DSButton"
Cohesion: 0.07
Nodes (5): DSButton, build(), TestButtonIdentifier, _press(), _button()

### Community 106 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 108 - "ds_apply_part_name"
Cohesion: 0.11
Nodes (4): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments()

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "components/tables/table.py"
Cohesion: 0.03
Nodes (25): create(), _DSBand, _DSTableCells, as_badge(), band_style(), cell_text(), column_key(), column_style() (+17 more)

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
Cohesion: 0.13
Nodes (6): DSDialogModel, labels(), TestDSDialogHeader, _confirm(), _notice(), identified_dialog()

### Community 120 - "DSSidebar"
Cohesion: 0.21
Nodes (8): DSSidebar, DSNavGroup, DSNavItem, TestSidebarIdentifier, with_header(), _groups(), _selected(), _sidebar()

### Community 122 - "DSTableColumn"
Cohesion: 0.19
Nodes (4): DSTableColumn, make(), TestTableColumnStyle, TestTableWidgetCells

### Community 125 - "DSScrollArea"
Cohesion: 0.08
Nodes (9): DSScrollArea, ds_scrollbar_setup(), DSScrollBar, TestScrollAreaBuild, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup (+1 more)

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 132 - "on_modal"
Cohesion: 0.19
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "mocks/__init__.py"
Cohesion: 0.11
Nodes (9): CallbackRecorderMock, FontDatabaseMock, DrawnText, alphas(), blink(), target(), positions(), shimmer() (+1 more)

### Community 136 - "DSAnimation"
Cohesion: 0.12
Nodes (8): DSAnimation, build(), from_bytes(), from_file(), _loading(), build(), _moving(), loading_animation()

### Community 139 - "type_text"
Cohesion: 0.10
Nodes (10): add_label(), echo(), footer_of(), row_label(), shown(), TestSelectInputCTA, TestSelectInputFooter, spy() (+2 more)

### Community 140 - "test_animation.py"
Cohesion: 0.16
Nodes (5): color_of(), parent(), TestAnimationMovie, TestAnimationSources, animated_bytes()

### Community 141 - "stories/tables/table.py"
Cohesion: 0.27
Nodes (8): _actions_cell(), _column_highlight(), _column_style(), _columns(), _hover_second_row(), _row_highlight(), _table(), _widget_cells()

### Community 142 - "DSNoticeLink"
Cohesion: 0.24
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

### Community 151 - "DSOption"
Cohesion: 0.06
Nodes (6): DSOption, make(), build(), TestSelectInputIcon, TestSelectInputOptions, TestOption

### Community 153 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 154 - "test_widget_slot.py"
Cohesion: 0.22
Nodes (5): button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 155 - ".from_icon"
Cohesion: 0.10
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

### Community 163 - "component_slug"
Cohesion: 0.14
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 166 - "make"
Cohesion: 0.10
Nodes (8): bounds(), is_blue(), is_red(), make(), build(), shown(), TestLabel, TestLabelImage

### Community 167 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 168 - "conftest.py"
Cohesion: 0.06
Nodes (16): read_asset(), load_fonts(), build(), build(), add(), _fonts(), _icon_font_warmed(), image() (+8 more)

### Community 169 - "DSSelectCTA"
Cohesion: 0.14
Nodes (3): DSSelectCTA, record_ctas(), TestSelectInputManyCTAs

### Community 171 - "parse"
Cohesion: 0.12
Nodes (5): ComponentDoc, parse(), with_imports(), TestParse, TestWithImports

### Community 173 - "DSSizeMode"
Cohesion: 0.12
Nodes (4): _check_mode(), _check_mode(), _check_mode(), DSSizeMode

### Community 176 - "test_build.py"
Cohesion: 0.13
Nodes (9): unfinished(), builds(), use(), folders(), TestBuild, empty_page(), TestFonts, TestUnfinished (+1 more)

### Community 179 - "SignalRecorderMock"
Cohesion: 0.14
Nodes (5): _header(), TestCollapsibleCardInteraction, TestCollapsibleCardState, TestCollapsibleCardStyle, SignalRecorderMock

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
Cohesion: 0.12
Nodes (10): _click_across(), _document(), _lines(), _link_colors(), _links_label(), TestNoticeBackground, TestNoticeHeight, TestNoticeLinkActivation (+2 more)

### Community 188 - "foundation_pages.py"
Cohesion: 0.28
Nodes (4): _colors(), _swatches(), _type_sample(), _typography()

### Community 190 - "publish"
Cohesion: 0.29
Nodes (7): publish, id-token, if, name, needs, permissions, runs-on

### Community 191 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 194 - "permissions"
Cohesion: 0.40
Nodes (6): permissions, contents, pages, pull-requests, permissions, permissions

### Community 195 - "label_of"
Cohesion: 0.18
Nodes (3): label_of(), TestLoadingLayout, TestLoadingText

### Community 197 - "DSBarChartItem"
Cohesion: 0.15
Nodes (4): _DSBarChartCanvas, _DSBarChartLayout, DSBarChartItem, TestDSBarChartItem

### Community 199 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 202 - "environment"
Cohesion: 0.67
Nodes (4): name, url, environment, environment

### Community 203 - "re"
Cohesion: 0.08
Nodes (18): broken(), describe(), _missing_copy(), _paths(), plugin(), _board(), _item(), _labels() (+10 more)

### Community 205 - "env"
Cohesion: 0.67
Nodes (3): PACKAGE_URL, VERSION, env

### Community 207 - "stories/buttons/button.py"
Cohesion: 0.39
Nodes (6): _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of()

### Community 212 - "test_area_input.py"
Cohesion: 0.25
Nodes (4): field_height(), host(), make(), TestAreaInput

### Community 217 - "DSPalette"
Cohesion: 0.04
Nodes (20): _style_for(), _calendar_qss(), _make_divider(), _style_divider(), ds_scrollbar_style(), _orientation_style(), _DSSlot, _DSHeader (+12 more)

### Community 221 - "stories/cards/collapsible_card.py"
Cohesion: 0.43
Nodes (4): _card(), _disabled(), _fields(), _with_icon()

### Community 223 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 225 - "DSMotionStory"
Cohesion: 0.33
Nodes (3): _freeze(), _freeze_shimmer(), DSMotionStory

### Community 231 - "test_table.py"
Cohesion: 0.08
Nodes (9): columns(), rows(), table(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTablePalette (+1 more)

### Community 237 - "pytest"
Cohesion: 0.11
Nodes (5): pytest_collection_modifyitems(), TestMaskable, TestSelectStoryIds, TestSnapshots, select_story_ids()

### Community 254 - "DSStatusType"
Cohesion: 0.07
Nodes (6): _status_icon(), _DSWidgetSlot, DSColorTokens, with_alpha(), _token(), DSStatusType

### Community 258 - "fold"
Cohesion: 0.13
Nodes (4): find_match(), fold(), TestFindMatch, TestFold

### Community 269 - "dataclasses"
Cohesion: 0.05
Nodes (7): _DSBarChartGeometry, DSFontFamily, DSFontFamilyToken, DSLayoutTokens, DSTypographyToken, DSTypographyTokens, TestPaletteRole

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1660 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **128 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `DSDialog`, `dataclasses`, `ink_bounds`, `DSInputType`, `.__init__`, `pyqt6_qtgui`, `make_avatar`, `DSCheckbox`, `render`, `test_progress_bar.py`, `.__init__`, `TestCheckbox`, `DSSectionHeader`, `make`, `_DSNavItemButton`, `DSSegmented`, `make`, `TestDSProgressBarShimmer`, `DSDialogAction`, `make`, `DSSizeMode`, `tokens/__init__.py`, `make`, `DSBadgeSize`, `DSCircle`, `.__init__`, `DSNotice`, `.dark_brand`, `test_notice.py`, `foundation_pages.py`, `DSLabel`, `DSLoading`, `SizedWidgetStub`, `TestContainer`, `label_of`, `make_notice`, `DSDetailList`, `TestPaletteable`, `buttons/__init__.py`, `DSDateInput`, `.__init__`, `motion.py`, `DSAvatar`, `_DSSegmentButton`, `._derived_palette`, `make`, `_DSCheckboxItem`, `_DSSearchDelegate`, `DSBarChart`, `_DSCompleter`, `Hashable`, `.palette`, `test_table.py`, `TestStatusType`, `components/tables/table.py`, `test_tabs.py`, `DSScrollArea`, `DSStatusType`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 84 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `DSStatusType`) actually correct?**
  _`DSPalette` has 84 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.07657657657657657 - nodes in this community are weakly interconnected._
- **Why does `DSButton` connect `DSButton` to `DSButtonBase`, `DSDialog`, `stories/tables/table.py`, `pyqt6_qtgui`, `render`, `DSSectionHeader`, `tokens/__init__.py`, `DSInputGroup`, `components/__init__.py`, `test_notice.py`, `test_input_group.py`, `DSImageLabel`, `buttons/__init__.py`, `DSLoadingHandler`, `states.py`, `DSPalette`, `make_empty`, `test_package.py`, `components/tables/table.py`, `TestInputGroupSubmit`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_search.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1329268292682927 - nodes in this community are weakly interconnected._