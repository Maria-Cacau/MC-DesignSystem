# Graph Report - MC-DesignSystem  (2026-12-13)

## Corpus Check
- 275 files · ~94,345 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 5, .css 1, .ttf 1)

## Summary
- 4309 nodes · 9508 edges · 216 communities (113 shown, 103 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 776 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `07004633`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- helpers/__init__.py
- publish
- DSProgressBar
- pre-merge.yml
- test_dialog.py
- test_pages.py
- make
- DSDialog
- policies
- pipeline
- Como contribuir
- DSTextInput
- Components available
- load_fonts
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- _Writer
- wiki-sync
- make
- DSLoadingHandler
- DSOption
- DSSelectInput
- dialogs/__init__.py
- ComponentPages
- qss_color
- TestSelectInputSearch
- QPixmap
- SignalRecorderMock
- components/__init__.py
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- test_select_input.py
- TestDSProgressBarShimmer
- DSDialogAction
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- DSStatusType
- DSSectionHeader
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
- DSImage
- DSNotice
- render
- test_input_group.py
- DSLabel
- .blank
- .from_icon
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- mocks/__init__.py
- DSDialogModel
- buttons/__init__.py
- make_profile
- DSContainer
- TestIdentifiable
- ButtonBaseHostMock
- test_bar_chart.py
- DSDateInput
- DSSidebar
- frames
- test_selectable.py
- api.py
- DSScrollArea
- DSTable
- _DSSegmentButton
- test_story_code.py
- TestHoverable
- make
- make_empty
- .from_pixmap
- TestSidebarHeader
- _DSSearchDelegate
- _DSSegmentLayout
- DSBadge
- story_code.py
- make_rows
- component_slug
- inspect
- TestStatusType
- DSButton
- MethodSpy
- TestStyleRole
- _DSRowDelegate
- masks/types.py
- TestIcon
- ._refresh_content_widths
- test_segmented.py
- TestTabsNative
- test_base.py
- test_tabs.py
- DSMaskable
- TestInputValidator
- TestTableIdentifier
- DSAvatar
- DSNavItem
- TestInputGroupSubmit
- DSTableColumn
- _DSCombo
- DSInputMask
- DSBarChartItem
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- .dark_brand
- TestSidebarSelection
- recheck.yml
- on_modal
- CallbackRecorderMock
- DSButtonBase
- pyqt6_qtcore
- test_progress_bar.py
- DSDigitSpec
- DSBarChart
- TestPaletteable
- _DSLoopAnimation
- DSInputValidator
- .test_buttons_match_reference_option_rects_at_every_width
- component_pages.py
- .__init__
- make
- _DSBarChartCanvas
- make_avatar
- TestSlideAnimation
- _Clock
- components/inputs/select_input.py
- DSIconLabel
- _DSWidgetSlot
- ._compute_widths
- make
- .initials
- TestSegmentedIndicator
- charts/types.py
- TestBlinkAnimation
- snapshot.py
- DSDetailRow
- DSInputType
- make
- test_package.py
- test_image.py
- MC Design System
- ink_bounds
- test_input_mask.py
- _pad_left
- TestShimmerAnimation
- .test_qss_color
- _DSTableModel
- dialogs/test_types.py
- test_cell_kind.py
- test_status_bar.py
- test_maskable.py
- TestTableHighlight
- test_sidebar.py
- _DSPalette
- .__init__
- test_icon_size.py
- _DSTableView
- _DSBand
- TestSegmentedRequiredSelection
- TestTextStyle
- _DSDateEdit
- TestDSDetailListIdentifier
- .test_typing_past_maximum_is_locked
- ds_paint_bar
- components/tables/table.py
- _DSInputFrame
- TestSelectableOnWidgets
- TestSidebarItems
- TestDSBarChartIdentifier
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- TestTableDecoration
- TestDSProgressBarIdentifier
- test_size_mode.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 174 edges
2. `DSButton` - 74 edges
3. `DSImage` - 70 edges
4. `qss_color()` - 69 edges
5. `DSSelectInput` - 62 edges
6. `DSTable` - 60 edges
7. `DSIdentifiable` - 54 edges
8. `DSDialog` - 52 edges
9. `DSPaletteable` - 52 edges
10. `DSSegmented` - 52 edges

## Surprising Connections (you probably didn't know these)
- `Colors` --references--> `DSPalette`  [INFERRED]
  README.md → src/mc_designsystem/tokens/_palette.py
- `Site de documentação` --references--> `DSMotionStory`  [INFERRED]
  CONTRIBUTING.md → tests/support/story.py
- `Components available` --references--> `DSAvatar`  [INFERRED]
  README.md → src/mc_designsystem/components/avatars/avatar.py
- `Components available` --references--> `DSAvatarProfile`  [INFERRED]
  README.md → src/mc_designsystem/components/avatars/avatar_profile.py
- `Components available` --references--> `DSBadge`  [INFERRED]
  README.md → src/mc_designsystem/components/badges/badge.py

## Import Cycles
- None detected.

## Communities (216 total, 103 thin omitted)

### Community 1 - "helpers/__init__.py"
Cohesion: 0.07
Nodes (8): _check_mode(), _check_mode(), DSSizeMode, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifierPart

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSProgressBar"
Cohesion: 0.05
Nodes (3): DSProgressBar, _bar(), _progress()

### Community 4 - "pre-merge.yml"
Cohesion: 0.14
Nodes (13): permissions, secrets, uses, jobs, evidence, name, on, workflow_dispatch (+5 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.11
Nodes (10): click(), form(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "test_pages.py"
Cohesion: 0.05
Nodes (27): without_images(), write_components(), _colors(), _swatches(), _type_sample(), _typography(), write_foundations(), _config() (+19 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (8): DSDialog, build(), TestDialogIdentifier, _confirm(), _form(), _form_error(), _notice(), _submit()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "pipeline"
Cohesion: 0.09
Nodes (22): jobs, pipeline, name, on, pull_request, permissions, actions, contents (+14 more)

### Community 11 - "Como contribuir"
Cohesion: 0.11
Nodes (17): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Site de documentação, Snapshots no PR, Testes locais (+9 more)

### Community 12 - "DSTextInput"
Cohesion: 0.09
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 13 - "Components available"
Cohesion: 0.22
Nodes (8): Colors, Coming from 1.x, Components available, Development, Index, Install, MC-DesignSystem, Quick usage

### Community 14 - "load_fonts"
Cohesion: 0.39
Nodes (3): load_fonts(), _fonts(), TestLoadFonts

### Community 18 - "tokens/__init__.py"
Cohesion: 0.03
Nodes (9): DSColorTokens, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSShadowConfig, DSShadows, DSTypographyToken (+1 more)

### Community 19 - "_Writer"
Cohesion: 0.08
Nodes (14): Call, _inline(), Node, _parts(), _render(), Sequence, statement(), _explicit() (+6 more)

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
Cohesion: 0.07
Nodes (7): DSCheckbox, DSOption, TestCheckboxIdentifier, TestOption, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.05
Nodes (6): _DSCompleter, DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 27 - "qss_color"
Cohesion: 0.09
Nodes (7): DSContainerStyle, _make_divider(), _style_divider(), ds_set_style_role(), ds_style_selector(), DSStyleRole, qss_color()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 30 - "SignalRecorderMock"
Cohesion: 0.08
Nodes (8): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox, SignalRecorderMock

### Community 31 - "components/__init__.py"
Cohesion: 0.05
Nodes (22): _story(), _accent_palette(), _build(), build(), _build_constrained(), build(), _stories_of(), _freeze() (+14 more)

### Community 33 - "make"
Cohesion: 0.07
Nodes (4): make(), render(), TestButton, TestButtonPainting

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (6): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented(), _sliding()

### Community 36 - "DSTabs"
Cohesion: 0.09
Nodes (5): DSTabs, tab_names(), TestTabsIdentifier, _sliding(), _tabs()

### Community 37 - "test_select_input.py"
Cohesion: 0.08
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 38 - "TestDSProgressBarShimmer"
Cohesion: 0.10
Nodes (5): bar(), _PaintCountSpy, TestDSProgressBar, TestDSProgressBarRepaint, TestDSProgressBarShimmer

### Community 39 - "DSDialogAction"
Cohesion: 0.17
Nodes (4): DSDialogAction, build(), make_dialog(), TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.10
Nodes (8): columns(), build(), rows(), TestTableColumns, TestTableContent, TestTableHeight, TestTableHover, TestTablePalette

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.08
Nodes (25): default, description, options, type, permissions, secrets, uses, with (+17 more)

### Community 45 - "DSSectionHeader"
Cohesion: 0.12
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSPalette"
Cohesion: 0.04
Nodes (15): _calendar_qss(), ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), with_alpha(), DSPalette, _token(), TestScrollAreaPalette (+7 more)

### Community 47 - "DSStatCard"
Cohesion: 0.10
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (11): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, TestAreaInputIdentifier (+3 more)

### Community 49 - "make"
Cohesion: 0.06
Nodes (7): make(), TestBadge, TestBadgeBorder, make_notice(), TestNotice, TestNoticeTrailing, TestPaletteFromAccent

### Community 50 - "DSAvatarProfile"
Cohesion: 0.15
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.12
Nodes (15): if, permissions, secrets, uses, types, jobs, accept, name (+7 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (6): DSCircle, TestCircleIdentifier, TestDSCircle, _blinking(), _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.08
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (3): DSNotice, build(), TestNoticeIdentifier

### Community 59 - "render"
Cohesion: 0.18
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 63 - ".from_icon"
Cohesion: 0.18
Nodes (4): DSImageLabel, TestImageLabel, TestImageResolved, _notice()

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.11
Nodes (6): pytest_configure(), _png(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.08
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 71 - "DSEmptyState"
Cohesion: 0.08
Nodes (5): DSEmptyState, _style_for(), TestEmptyStateActionsIdentifier, TestEmptyStateIdentifier, _empty_state()

### Community 72 - "DSHoverable"
Cohesion: 0.05
Nodes (6): _DSCheckboxItem, DSScrollBar, DSHoverable, send_enter(), send_leave(), TestScrollBarHover

### Community 73 - "mocks/__init__.py"
Cohesion: 0.09
Nodes (6): read_asset(), ReadAssetSpy, FontDatabaseMock, TestReadAsset, _rewarm_icon_font(), TestFontFamily

### Community 74 - "DSDialogModel"
Cohesion: 0.15
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, identified_dialog()

### Community 75 - "buttons/__init__.py"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "DSContainer"
Cohesion: 0.10
Nodes (4): DSContainer, TestContainer, TestContainerIdentifier, _container()

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "ButtonBaseHostMock"
Cohesion: 0.12
Nodes (4): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy

### Community 80 - "test_bar_chart.py"
Cohesion: 0.19
Nodes (5): TestDSBarChartPainting, track_bounds(), background(), colored_run(), render()

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.17
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "frames"
Cohesion: 0.09
Nodes (7): frames(), record(), _changed(), _story(), TestMotion, _draw(), SnapshotHost

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 85 - "api.py"
Cohesion: 0.10
Nodes (19): _arguments(), _code(), _description(), _is_support_type(), _lineage(), Members, members(), parameters() (+11 more)

### Community 86 - "DSScrollArea"
Cohesion: 0.21
Nodes (3): DSScrollArea, TestScrollAreaBuild, _scroll_area()

### Community 87 - "DSTable"
Cohesion: 0.08
Nodes (8): DSTable, _wrapped_height(), big_table(), _column_highlight(), _column_style(), _columns(), _row_highlight(), _table()

### Community 89 - "test_story_code.py"
Cohesion: 0.21
Nodes (6): story_code(), _run(), _story(), TestStoryCode, _with_code(), build()

### Community 91 - "TestHoverable"
Cohesion: 0.11
Nodes (5): enter(), host(), leave(), TestHoverable, HoverableHostSpy

### Community 92 - "make"
Cohesion: 0.19
Nodes (3): make(), TestDSBarChart, TestDSBarChartMaximumAndValueColumn

### Community 93 - "make_empty"
Cohesion: 0.17
Nodes (4): make_empty(), build(), TestEmptyState, TestEmptyStateActions

### Community 94 - ".from_pixmap"
Cohesion: 0.11
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 99 - "DSBadge"
Cohesion: 0.12
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "story_code.py"
Cohesion: 0.16
Nodes (6): _recorded(), _Recording, _recording_call(), _recording_widget(), __getattribute__(), _RecordingPart

### Community 101 - "make_rows"
Cohesion: 0.27
Nodes (5): build(), make_rows(), build(), numbered_items(), TestDSBarChartHeight

### Community 102 - "component_slug"
Cohesion: 0.12
Nodes (4): pytest_collection_modifyitems(), _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 105 - "DSButton"
Cohesion: 0.08
Nodes (6): DSButton, build(), TestButtonIdentifier, _button(), _button_row(), _warning()

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 111 - "._refresh_content_widths"
Cohesion: 0.19
Nodes (5): _as_badge(), _band_style(), _cell_text(), _column_style(), DSTableBadge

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
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 120 - "DSNavItem"
Cohesion: 0.23
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 122 - "DSTableColumn"
Cohesion: 0.15
Nodes (6): DSTableColumn, make(), table(), TestTableColumnStyle, TestTableWidgetCells, SizedWidgetStub

### Community 125 - "DSBarChartItem"
Cohesion: 0.15
Nodes (3): DSBarChartItem, TestDSBarChartItem, TestDSBarChartStyle

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "recheck.yml"
Cohesion: 0.14
Nodes (13): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+5 more)

### Community 132 - "on_modal"
Cohesion: 0.19
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 133 - "CallbackRecorderMock"
Cohesion: 0.16
Nodes (7): CallbackRecorderMock, alphas(), blink(), target(), positions(), shimmer(), target()

### Community 134 - "DSButtonBase"
Cohesion: 0.13
Nodes (3): DSButtonBase, DSButtonState, DSButtonVisualState

### Community 135 - "pyqt6_qtcore"
Cohesion: 0.05
Nodes (5): DSImageable, DSPaletteable, DSIdentifiable, DSShimmerAnimation, DSSlideAnimation

### Community 136 - "test_progress_bar.py"
Cohesion: 0.12
Nodes (6): TestDSProgressBarLoading, TestDSProgressBarPainting, TestDSProgressBarSpeed, close(), painted_columns(), render()

### Community 140 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 144 - "component_pages.py"
Cohesion: 0.08
Nodes (7): slug(), ComponentDoc, parse(), with_imports(), TestParse, TestWithImports, TestComponentPages

### Community 148 - "make_avatar"
Cohesion: 0.26
Nodes (3): make_avatar(), build(), TestAvatar

### Community 149 - "TestSlideAnimation"
Cohesion: 0.12
Nodes (4): positions(), slide(), target(), TestSlideAnimation

### Community 152 - "components/inputs/select_input.py"
Cohesion: 0.08
Nodes (8): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon, DSIconSize

### Community 153 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 154 - "_DSWidgetSlot"
Cohesion: 0.13
Nodes (6): _DSWidgetSlot, button(), destroyed(), _flush_deletes(), slot(), TestWidgetSlot

### Community 156 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 163 - "snapshot.py"
Cohesion: 0.07
Nodes (16): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), TestSelectStoryIds, repo() (+8 more)

### Community 166 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 167 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 168 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 171 - "ink_bounds"
Cohesion: 0.33
Nodes (3): _is_light(), TestButtonTextElision, ink_bounds()

### Community 178 - "dialogs/test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 185 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 200 - "ds_paint_bar"
Cohesion: 0.16
Nodes (3): ds_paint_bar(), _paint(), TestPaintBar

### Community 202 - "components/tables/table.py"
Cohesion: 0.08
Nodes (13): _check_mode(), _DSHeader, _header_height(), _line_height(), _row_height(), _text_color(), _view_qss(), DSCellKind (+5 more)

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1401 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **103 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `helpers/__init__.py`, `.dark_brand`, `DSProgressBar`, `test_pages.py`, `pyqt6_qtcore`, `DSDialog`, `._derived_palette`, `test_progress_bar.py`, `TestPaletteable`, `Components available`, `.__init__`, `tokens/__init__.py`, `make_avatar`, `DSOption`, `components/inputs/select_input.py`, `qss_color`, `make`, `SignalRecorderMock`, `make`, `_DSNavItemButton`, `DSSegmented`, `DSInputType`, `TestDSProgressBarShimmer`, `DSDialogAction`, `make`, `test_table.py`, `ink_bounds`, `DSStatusType`, `DSSectionHeader`, `DSStatCard`, `_DSTableModel`, `make`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `DSImage`, `DSNotice`, `Hashable`, `.__init__`, `DSLabel`, `_DSBand`, `DSDetailList`, `DSEmptyState`, `DSHoverable`, `components/tables/table.py`, `buttons/__init__.py`, `_DSInputFrame`, `DSContainer`, `DSDateInput`, `DSSidebar`, `frames`, `DSScrollArea`, `_DSSegmentButton`, `make`, `_DSSearchDelegate`, `TestStatusType`, `_DSRowDelegate`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 64 inferred relationships involving `DSPalette` (e.g. with `_colors()` and `Colors`) actually correct?**
  _`DSPalette` has 64 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `helpers/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06612021857923497 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `helpers/__init__.py`, `DSButtonBase`, `pyqt6_qtcore`, `DSDialog`, `Components available`, `_Writer`, `components/inputs/select_input.py`, `qss_color`, `QPixmap`, `components/__init__.py`, `_DSNavItemButton`, `test_image.py`, `DSAvatarProfile`, `DSNotice`, `.blank`, `.from_icon`, `DSEmptyState`, `buttons/__init__.py`, `ButtonBaseHostMock`, `DSDateInput`, `.from_pixmap`, `DSButton`, `DSAvatar`, `DSNavItem`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `DSButton` (e.g. with `Components available` and `DSButtonState`) actually correct?**
  _`DSButton` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._