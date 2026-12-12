# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 241 files · ~77,120 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3694 nodes · 8111 edges · 192 communities (95 shown, 97 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 672 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4b36a676`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- test_snapshot_coverage.py
- publish
- DSTextInput
- pre-merge.yml
- test_dialog.py
- ci.yml
- make
- DSDialog
- policies
- workflow-audit.yml
- pull_request_template.md
- make_notice
- MC-DesignSystem
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- components/__init__.py
- DSStatCard
- wiki-sync
- make
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- DSDialogActionRole
- with_alpha
- TestSelectInputSearch
- DSImage
- TestCheckbox
- story.py
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- TestSelectInputOptions
- _DSPalette
- DSDialogAction
- DSTableBadge
- TestMaskHandler
- DSSelectable
- bump
- stories/tables/table.py
- DSSectionHeader
- DSContainer
- DSButton
- DSAreaInput
- make
- DSAvatarProfile
- DSBadgeSize
- make
- accept
- DSCircle
- DSInputGroup
- DSScrollArea
- DSNotice
- _DSCheckboxItem
- test_detail_list.py
- test_input_group.py
- DSLabel
- .from_pixmap
- make
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSDetailList
- DSEmptyState
- DSHoverable
- test_fonts.py
- TestDSDialogHeader
- DSButtonType
- make_profile
- make
- TestIdentifiable
- make
- test_bar_chart.py
- DSDateInput
- DSSidebar
- mocks/__init__.py
- test_selectable.py
- _DSTableModel
- ds_scrollbar_style
- DSTable
- _DSSegmentButton
- DSOption
- TestHoverable
- DSInputType
- DSScrollBar
- ._build_view
- TestSidebarHeader
- _DSSearchDelegate
- _DSSegmentLayout
- DSBadge
- buttons/base.py
- DSBarChart
- .from_accent
- TestStatusType
- make_empty
- MethodSpy
- TestStyleRole
- _DSInputFrame
- DSCurrencySpec
- TestIcon
- stories/avatars/avatar_profile.py
- test_segmented.py
- TestTabsNative
- components/tables/table.py
- test_tabs.py
- DSMaskable
- TestInputValidator
- TestTableIdentifier
- DSAvatar
- DSNavItem
- TestInputGroupSubmit
- _DSCombo
- DSInputMask
- snapshot
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_badge.py
- TestSidebarSelection
- DSIconLabel
- on_modal
- TestTableHighlight
- DSButtonBase
- helpers/__init__.py
- ._badge_cell
- DSDigitSpec
- stories/dialogs/dialog.py
- .blank
- DSImageLabel
- DSInputValidator
- DSTableColumn
- TestPaletteRole
- .__init__
- TestSidebarItems
- _DSDateEdit
- make_avatar
- DSDetailRow
- DSPalette
- ._refresh_content_widths
- .__init__
- TestSelectableOnWidgets
- .test_buttons_match_reference_option_rects_at_every_width
- .test_typing_past_maximum_is_locked
- TestSegmentedIndicator
- TestPaletteDefaults
- SnapshotHost
- .dark_brand
- .initials
- qss_color
- .from_icon
- DSButtonVisualState
- _DSSlot
- masks/types.py
- _button_row
- TestDSDialogActionRole
- TestCellKind
- TestTableColumns
- TestMaskable
- .test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor
- test_size_mode.py
- items
- TestTableDecoration
- test_icon_size.py
- TestSegmentedRequiredSelection
- TestTextStyle
- TestDSDetailListIdentifier

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 165 edges
2. `DSImage` - 68 edges
3. `qss_color()` - 66 edges
4. `DSSelectInput` - 61 edges
5. `DSButton` - 58 edges
6. `DSTable` - 54 edges
7. `DSIdentifiable` - 52 edges
8. `DSDialog` - 51 edges
9. `DSPaletteable` - 50 edges
10. `DSSegmented` - 50 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/helpers/masks/test_mask_handler.py → src/mc_designsystem/components/inputs/text_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py

## Import Cycles
- None detected.

## Communities (192 total, 97 thin omitted)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.12
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.09
Nodes (8): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _focus_editor(), _input(), _mono_number()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.10
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.07
Nodes (7): DSDialog, DSDialogModel, TestDialogIdentifier, TestDSDialogModel, _confirm(), _notice(), identified_dialog()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "make_notice"
Cohesion: 0.16
Nodes (3): make_notice(), TestNotice, TestNoticeTrailing

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.07
Nodes (15): add(), _icon_font_warmed(), image(), pytest_collection_modifyitems(), pytest_runtest_makereport(), snapshot_host(), TestSelectStoryIds, TestSnapshots (+7 more)

### Community 18 - "components/__init__.py"
Cohesion: 0.03
Nodes (7): DSLayoutTokens, DSShadowConfig, DSShadows, image_widget(), Page, TestSidebarPalette, TestTablePalette

### Community 19 - "DSStatCard"
Cohesion: 0.09
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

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
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.05
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "with_alpha"
Cohesion: 0.08
Nodes (6): DSColorTokens, with_alpha(), DSIconStyle, _token(), TestWithAlpha, TestPaletteDerived

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.09
Nodes (7): activate_first(), focus_out(), searching(), shown(), TestSelectInputSearch, type_text(), type_()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "story.py"
Cohesion: 0.10
Nodes (3): _story(), DSStory, DSStoryState

### Community 33 - "make"
Cohesion: 0.07
Nodes (7): _is_light(), make(), render(), TestButton, TestButtonPainting, TestButtonTextElision, ink_bounds()

### Community 35 - "DSSegmented"
Cohesion: 0.09
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.10
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 37 - "TestSelectInputOptions"
Cohesion: 0.10
Nodes (5): make(), build(), search_host(), select(), TestSelectInputOptions

### Community 39 - "DSDialogAction"
Cohesion: 0.14
Nodes (7): DSDialogAction, make_dialog(), build(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogAction

### Community 40 - "DSTableBadge"
Cohesion: 0.12
Nodes (9): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableContent, TestTableHeight (+1 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "stories/tables/table.py"
Cohesion: 0.11
Nodes (11): _build(), build(), _build_constrained(), build(), _stories_of(), _hover_month(), _hover_last(), _hover_second_row() (+3 more)

### Community 45 - "DSSectionHeader"
Cohesion: 0.13
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 46 - "DSContainer"
Cohesion: 0.09
Nodes (4): DSContainer, DSContainerStyle, TestContainer, TestContainerIdentifier

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (3): DSButton, build(), TestButtonIdentifier

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (13): _check_mode(), _DSAreaEdit, DSAreaInput, DSSizeMode, field_height(), host(), make(), build() (+5 more)

### Community 50 - "DSAvatarProfile"
Cohesion: 0.14
Nodes (3): DSAvatarProfile, build(), TestAvatarProfileIdentifier

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (5): DSCircle, TestCircleIdentifier, TestDSCircle, _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.09
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 57 - "DSNotice"
Cohesion: 0.09
Nodes (4): DSNotice, build(), TestNoticeIdentifier, _notice()

### Community 59 - "test_detail_list.py"
Cohesion: 0.17
Nodes (7): column(), TestDSDetailListPainting, distance(), ink_color(), nearest(), region_bounds(), render()

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 61 - "DSLabel"
Cohesion: 0.13
Nodes (4): DSLabel, TestLabelIdentifier, _container(), _scroll_area()

### Community 62 - ".from_pixmap"
Cohesion: 0.11
Nodes (3): TestImagePadded, TestImageSized, TestImageSources

### Community 63 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 64 - "make"
Cohesion: 0.21
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.09
Nodes (9): pytest_configure(), snapshot_report(), _png(), repo(), report(), TestSnapshotReport, highlight_diff(), _relative() (+1 more)

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 68 - "DSBlinkAnimation"
Cohesion: 0.05
Nodes (6): DSBlinkAnimation, CallbackRecorderMock, alphas(), blink(), target(), TestBlinkAnimation

### Community 69 - "DSStatusBar"
Cohesion: 0.05
Nodes (9): DSStatusBar, make(), build(), TestStatusBar, TestStatusBarIdentifier, _bar(), TestComponentsRender, TestPackageImports (+1 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.14
Nodes (5): DSEmptyState, _style_for(), build(), TestEmptyStateIdentifier, _empty_state()

### Community 73 - "test_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, FontDatabaseMock, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 75 - "DSButtonType"
Cohesion: 0.12
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 77 - "make"
Cohesion: 0.23
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.11
Nodes (6): ds_key_segment(), build(), make(), named(), TestIdentifiable, TestIdentifierKeySegment

### Community 79 - "make"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 80 - "test_bar_chart.py"
Cohesion: 0.09
Nodes (14): make(), build(), make_rows(), build(), numbered_items(), TestDSBarChart, TestDSBarChartHeight, TestDSBarChartIdentifier (+6 more)

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "mocks/__init__.py"
Cohesion: 0.05
Nodes (15): boxes(), emitted(), Flag, group(), emitted(), picked(), selected(), build() (+7 more)

### Community 84 - "test_selectable.py"
Cohesion: 0.21
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 86 - "ds_scrollbar_style"
Cohesion: 0.21
Nodes (3): ds_scrollbar_style(), TestScrollBarInComponents, TestScrollBarStyle

### Community 87 - "DSTable"
Cohesion: 0.11
Nodes (6): _check_mode(), DSTable, _column_highlight(), _columns(), _row_highlight(), _table()

### Community 89 - "DSOption"
Cohesion: 0.16
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 91 - "TestHoverable"
Cohesion: 0.11
Nodes (5): enter(), host(), leave(), TestHoverable, HoverableHostSpy

### Community 93 - "DSScrollBar"
Cohesion: 0.20
Nodes (4): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover

### Community 99 - "DSBadge"
Cohesion: 0.08
Nodes (3): DSBadge, build(), TestBadgeIdentifier

### Community 100 - "buttons/base.py"
Cohesion: 0.05
Nodes (14): _ink_center(), _measure_ink_center(), glyph(), icon_font(), paint_icon(), paint_drop_icon(), _text_color(), DSFontFamily (+6 more)

### Community 101 - "DSBarChart"
Cohesion: 0.05
Nodes (9): _check_mode(), DSBarChart, _DSBarChartCanvas, _DSBarChartLayout, _DSBarChartGeometry, DSBarChartItem, DSBarChartStyle, TestDSBarChartItem (+1 more)

### Community 106 - "MethodSpy"
Cohesion: 0.14
Nodes (5): TestImageable, palette_case(), make(), TestPaletteable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 109 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 112 - "test_segmented.py"
Cohesion: 0.21
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "components/tables/table.py"
Cohesion: 0.09
Nodes (6): _status_icon(), DSCellKind, DSTableCell, DSTableRow, DSStatusType, DSLabelStyle

### Community 115 - "test_tabs.py"
Cohesion: 0.12
Nodes (8): emitted(), focusable(), make(), tabs(), TestTabsAnimation, TestTabsAppearance, TestTabsCurrent, is_running()

### Community 119 - "DSAvatar"
Cohesion: 0.15
Nodes (3): DSAvatar, build(), TestAvatarIdentifier

### Community 120 - "DSNavItem"
Cohesion: 0.23
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 125 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 131 - "DSIconLabel"
Cohesion: 0.25
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 135 - "helpers/__init__.py"
Cohesion: 0.07
Nodes (6): DSImageable, ds_apply_part_name(), ds_part_name(), ds_unique_segments(), DSIdentifierPart, DSIconSize

### Community 137 - "._badge_cell"
Cohesion: 0.14
Nodes (6): _DSHeader, _header_font(), _header_height(), _pad_left(), _text_width(), _wrapped_height()

### Community 139 - "stories/dialogs/dialog.py"
Cohesion: 0.40
Nodes (3): _form(), _form_error(), _submit()

### Community 143 - "DSTableColumn"
Cohesion: 0.11
Nodes (7): _band_style(), _DSBand, _DSRowDelegate, _line_height(), _row_height(), DSTableColumn, big_table()

### Community 152 - "DSPalette"
Cohesion: 0.06
Nodes (7): _DSCompleter, DSPaletteable, ds_scrollbar_setup(), _orientation_style(), DSIdentifiable, DSPalette, TestScrollBarSetup

### Community 167 - "qss_color"
Cohesion: 0.07
Nodes (11): _calendar_qss(), _make_divider(), _style_divider(), _view_qss(), ds_set_style_role(), ds_style_selector(), DSStyleRole, qss_color() (+3 more)

### Community 168 - ".from_icon"
Cohesion: 0.10
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageResolved, TestImageTinted, ink()

### Community 172 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 185 - "items"
Cohesion: 0.33
Nodes (4): items(), sidebar(), TestSidebarGroups, with_header()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1189 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **97 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `test_badge.py`, `DSButtonBase`, `helpers/__init__.py`, `DSDialog`, `._badge_cell`, `make_notice`, `DSTableColumn`, `TestPaletteRole`, `.__init__`, `components/__init__.py`, `DSStatCard`, `make_avatar`, `DSCheckbox`, `DSSelectInput`, `.__init__`, `with_alpha`, `._status_circle`, `TestCheckbox`, `make`, `_DSNavItemButton`, `DSSegmented`, `SnapshotHost`, `.dark_brand`, `TestPaletteDefaults`, `qss_color`, `DSDialogAction`, `DSSectionHeader`, `DSContainer`, `DSAreaInput`, `make`, `DSAvatarProfile`, `DSBadgeSize`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `_DSCheckboxItem`, `DSLabel`, `make`, `DSDetailList`, `DSEmptyState`, `DSButtonType`, `make`, `test_bar_chart.py`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `ds_scrollbar_style`, `_DSSegmentButton`, `DSInputType`, `_DSSearchDelegate`, `DSBadge`, `buttons/base.py`, `DSBarChart`, `.from_accent`, `TestStatusType`, `MethodSpy`, `_DSInputFrame`, `components/tables/table.py`, `test_tabs.py`, `DSAvatar`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 57 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_snapshot_coverage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12418300653594772 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `TestSelectInputOptions`, `qss_color`, `Hashable`, `components/__init__.py`, `DSPalette`, `DSOption`, `_DSCombo`, `._apply_identifier`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._