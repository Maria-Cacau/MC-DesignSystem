# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 226 files · ~69,449 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3389 nodes · 7350 edges · 178 communities (97 shown, 81 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 609 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c9eae215`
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
- make
- MC-DesignSystem
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- pyqt6_qtgui
- DSStatCard
- _DSCheckboxItem
- DSIconLabel
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- DSIcon
- with_alpha
- DSTable
- TestSelectInputSearch
- DSImage
- TestCheckbox
- pyqt6_qtcore
- TestSelectable
- make
- _DSNavItemButton
- DSSegmented
- DSTabs
- TestSelectInputOptions
- ._build_view
- make_dialog
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- SignalRecorderMock
- pyqt6_qtwidgets
- components/tables/table.py
- DSButton
- DSAreaInput
- make
- DSAvatar
- DSBadge
- make
- accept
- DSCircle
- DSInputGroup
- DSPalette
- DSNotice
- test_blink_animation.py
- .blank
- test_input_group.py
- DSLabel
- test_image.py
- snapshot_report.py
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusType
- stories/inputs/text_input.py
- DSEmptyState
- DSHoverable
- test_fonts.py
- DSDialogModel
- DSButtonWidth
- make_profile
- make
- TestIdentifiable
- snapshot
- make
- DSDateInput
- DSSidebar
- mocks/__init__.py
- test_selectable.py
- _DSTableModel
- DSSectionHeader
- .from_icon
- _DSSegmentButton
- DSContainer
- TestHoverable
- DSInputType
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- ._enter_search
- ._paint_initials
- _DSSegmentLayout
- DSBadgeSize
- nav_item.py
- DSScrollArea
- snapshot.py
- DSOption
- TestStatusType
- test_empty_state.py
- MethodSpy
- test_style_role.py
- _DSInputFrame
- _DSDateEdit
- TestIcon
- make
- test_segmented.py
- TestTabsNative
- _DSBand
- test_tabs.py
- is_running
- test_input_validator.py
- TestTableIdentifier
- SnapshotHost
- DSNavItem
- TestInputGroupSubmit
- _DSCombo
- TestSidebarHeader
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_status_bar.py
- TestSidebarSelection
- TestPaletteable
- on_modal
- components/__init__.py
- DSButtonBase
- qss_color
- ._refresh_content_widths
- DSDigitSpec
- test_icon_size.py
- states.py
- DSImageLabel
- DSInputValidator
- .dark_brand
- test_palette_role.py
- .__init__
- TestSidebarItems
- .from_pixmap
- make_avatar
- test_checkbox.py
- .test_buttons_match_reference_option_rects_at_every_width
- helpers/__init__.py
- _palette.py
- HoverableHostSpy
- test_mask_handler.py
- TestSegmentedIndicator
- stories/avatars/avatar.py
- _shadows.py
- tokens/__init__.py
- test_cell_kind.py
- .__init__
- test_colors.py
- TestTableHighlight
- TestTableDecoration
- TestSegmentedRequiredSelection

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 158 edges
2. `DSImage` - 68 edges
3. `qss_color()` - 62 edges
4. `DSSelectInput` - 61 edges
5. `DSButton` - 56 edges
6. `DSTable` - 54 edges
7. `DSDialog` - 51 edges
8. `DSSegmented` - 50 edges
9. `DSIdentifiable` - 48 edges
10. `DSTextInput` - 46 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSAvatarProfile`  [INFERRED]
  tests/components/avatars/test_avatar_profile.py → src/mc_designsystem/components/avatars/avatar_profile.py
- `build()` --calls--> `DSBadge`  [INFERRED]
  tests/components/badges/test_badge.py → src/mc_designsystem/components/badges/badge.py
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py

## Import Cycles
- None detected.

## Communities (178 total, 81 thin omitted)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.12
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.09
Nodes (8): DSTextInput, build(), TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.12
Nodes (9): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+1 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.16
Nodes (6): click(), keys(), make(), build(), TestSegmentedMultiple, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (8): DSDialog, DSDialogAction, TestDialogIdentifier, TestDSDialogAction, _form(), _form_error(), _submit(), identified_dialog()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "make"
Cohesion: 0.13
Nodes (6): content_bounds(), enter(), make(), render(), TestDSButtonBaseContent, TestDSButtonBaseVisualState

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.15
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 16 - "DSMaskHandler"
Cohesion: 0.04
Nodes (8): DSMaskHandler, DSMaskable, DSComposedSpec, DSCurrencySpec, DSInputMask, _format_currency(), _format_pattern(), only_digits()

### Community 19 - "DSStatCard"
Cohesion: 0.11
Nodes (3): DSStatCard, TestStatCard, TestStatCardIdentifier

### Community 21 - "DSIconLabel"
Cohesion: 0.16
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 22 - "DSLoadingHandler"
Cohesion: 0.06
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 23 - "DSCheckbox"
Cohesion: 0.14
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.10
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 25 - "DSIcon"
Cohesion: 0.14
Nodes (5): _ink_center(), _measure_ink_center(), DSDialogActionRole, glyph(), DSIcon

### Community 27 - "DSTable"
Cohesion: 0.11
Nodes (7): DSTable, DSTableColumn, big_table(), _column_highlight(), _columns(), _row_highlight(), _table()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "pyqt6_qtcore"
Cohesion: 0.11
Nodes (5): _story(), _build(), _stories_of(), DSStory, DSStoryState

### Community 33 - "make"
Cohesion: 0.09
Nodes (4): make(), render(), TestButton, TestButtonPainting

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 38 - "._build_view"
Cohesion: 0.11
Nodes (5): _DSHeader, _DSRowDelegate, _DSTableView, _row_height(), _view_qss()

### Community 39 - "make_dialog"
Cohesion: 0.13
Nodes (6): make_dialog(), build(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions, TestDSDialogWidth

### Community 40 - "test_table.py"
Cohesion: 0.09
Nodes (11): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableColumns, TestTableContent (+3 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "SignalRecorderMock"
Cohesion: 0.14
Nodes (11): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+3 more)

### Community 46 - "components/tables/table.py"
Cohesion: 0.13
Nodes (8): _header_font(), _header_height(), _line_height(), _text_width(), _wrapped_height(), DSCellKind, DSTableCell, DSTableRow

### Community 47 - "DSButton"
Cohesion: 0.09
Nodes (5): DSButton, DSButtonVisualState, build(), TestButtonIdentifier, build()

### Community 48 - "DSAreaInput"
Cohesion: 0.05
Nodes (14): _check_mode(), _DSAreaEdit, DSAreaInput, _check_mode(), DSSizeMode, field_height(), host(), make() (+6 more)

### Community 49 - "make"
Cohesion: 0.07
Nodes (6): make(), build(), TestBadge, make_notice(), TestNotice, TestPaletteFromAccent

### Community 50 - "DSAvatar"
Cohesion: 0.07
Nodes (4): DSAvatar, DSAvatarProfile, TestAvatarProfileIdentifier, TestAvatarIdentifier

### Community 52 - "make"
Cohesion: 0.17
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (5): DSCircle, TestCircleIdentifier, TestDSCircle, _dot(), _with_content()

### Community 55 - "DSInputGroup"
Cohesion: 0.10
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSPalette"
Cohesion: 0.06
Nodes (12): ds_scrollbar_setup(), ds_scrollbar_style(), DSScrollBar, _orientation_style(), DSPalette, send_enter(), send_leave(), TestScrollBarHover (+4 more)

### Community 57 - "DSNotice"
Cohesion: 0.13
Nodes (3): DSNotice, build(), _notice()

### Community 58 - "test_blink_animation.py"
Cohesion: 0.23
Nodes (4): CallbackRecorderMock, alphas(), blink(), target()

### Community 59 - ".blank"
Cohesion: 0.14
Nodes (3): load(), TestImageBlank, TestImageSources

### Community 60 - "test_input_group.py"
Cohesion: 0.11
Nodes (10): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+2 more)

### Community 62 - "test_image.py"
Cohesion: 0.11
Nodes (8): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink(), ink_bounds()

### Community 63 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 64 - "make"
Cohesion: 0.20
Nodes (3): make(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusType"
Cohesion: 0.06
Nodes (5): _status_icon(), DSStatusBar, DSStatusType, TestStatusBarIdentifier, _bar()

### Community 70 - "stories/inputs/text_input.py"
Cohesion: 0.11
Nodes (7): _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover(), DSPendingStory

### Community 71 - "DSEmptyState"
Cohesion: 0.15
Nodes (4): DSEmptyState, _style_for(), TestEmptyStateIdentifier, _empty_state()

### Community 73 - "test_fonts.py"
Cohesion: 0.10
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.13
Nodes (6): DSDialogModel, labels(), TestDSDialogHeader, TestDSDialogModel, _confirm(), _notice()

### Community 75 - "DSButtonWidth"
Cohesion: 0.11
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 77 - "make"
Cohesion: 0.23
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (8): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock

### Community 79 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 80 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 81 - "DSDateInput"
Cohesion: 0.16
Nodes (5): DSDateInput, TestDateInputIdentifier, _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.16
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 83 - "mocks/__init__.py"
Cohesion: 0.13
Nodes (5): ButtonBaseAbstractHost, ButtonBaseCheckedSpy, ButtonBaseHostMock, ButtonBaseHostSpy, FontDatabaseMock

### Community 84 - "test_selectable.py"
Cohesion: 0.13
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 86 - "DSSectionHeader"
Cohesion: 0.12
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 90 - "DSContainer"
Cohesion: 0.14
Nodes (4): DSContainer, TestContainer, TestContainerIdentifier, _container()

### Community 91 - "TestHoverable"
Cohesion: 0.17
Nodes (3): enter(), leave(), TestHoverable

### Community 95 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 100 - "nav_item.py"
Cohesion: 0.08
Nodes (4): icon_font(), paint_icon(), DSImageable, DSIconSize

### Community 101 - "DSScrollArea"
Cohesion: 0.17
Nodes (4): DSScrollArea, TestScrollAreaBuild, TestScrollAreaPalette, _scroll_area()

### Community 102 - "snapshot.py"
Cohesion: 0.17
Nodes (6): pytest_collection_modifyitems(), TestSnapshots, baseline_path(), font_report(), main(), missing_ids()

### Community 103 - "DSOption"
Cohesion: 0.15
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 105 - "test_empty_state.py"
Cohesion: 0.27
Nodes (3): make_empty(), build(), TestEmptyState

### Community 107 - "test_style_role.py"
Cohesion: 0.15
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 111 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 112 - "test_segmented.py"
Cohesion: 0.23
Nodes (5): button_of(), buttons(), press(), focus(), TestSegmentedKeyboard

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "_DSBand"
Cohesion: 0.11
Nodes (4): _DSBand, _DSSlot, _pad_left(), _text_color()

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 120 - "DSNavItem"
Cohesion: 0.20
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_status_bar.py"
Cohesion: 0.08
Nodes (3): TestDSDialogActionRole, image_widget(), TestTextStyle

### Community 131 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 133 - "components/__init__.py"
Cohesion: 0.09
Nodes (5): TestSizeMode, TestMaskable, TestComponentsRender, TestPackageImports, TestPublicApi

### Community 135 - "qss_color"
Cohesion: 0.09
Nodes (8): DSContainerStyle, _calendar_qss(), _make_divider(), _style_divider(), ds_set_style_role(), ds_style_selector(), DSStyleRole, qss_color()

### Community 137 - "._refresh_content_widths"
Cohesion: 0.18
Nodes (3): _as_badge(), _band_style(), _cell_text()

### Community 148 - "make_avatar"
Cohesion: 0.29
Nodes (3): make_avatar(), build(), TestAvatar

### Community 149 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 152 - "helpers/__init__.py"
Cohesion: 0.06
Nodes (8): DSPaletteable, ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart, DSLabelStyle

### Community 153 - "_palette.py"
Cohesion: 0.13
Nodes (4): DSColorTokens, _DSPalette, DSIconStyle, _token()

### Community 161 - "tokens/__init__.py"
Cohesion: 0.09
Nodes (6): DSFontFamily, DSFontFamilyToken, DSPaletteRole, DSTextStyle, DSTypographyToken, DSTypographyTokens

### Community 165 - "test_colors.py"
Cohesion: 0.25
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1111 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **81 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `TestPaletteable`, `qss_color`, `DSDialog`, `Hashable`, `.dark_brand`, `test_palette_role.py`, `.__init__`, `pyqt6_qtgui`, `_DSCheckboxItem`, `make_avatar`, `helpers/__init__.py`, `DSIcon`, `_palette.py`, `with_alpha`, `DSImage`, `TestCheckbox`, `tokens/__init__.py`, `_DSNavItemButton`, `.__init__`, `DSSegmented`, `make`, `._build_view`, `make_dialog`, `test_table.py`, `pyqt6_qtwidgets`, `components/tables/table.py`, `DSAreaInput`, `make`, `DSAvatar`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSNotice`, `DSLabel`, `DSStatusType`, `DSEmptyState`, `DSButtonWidth`, `make`, `make`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `DSSectionHeader`, `_DSSegmentButton`, `DSContainer`, `DSInputType`, `._enter_search`, `DSBadgeSize`, `nav_item.py`, `DSScrollArea`, `DSOption`, `TestStatusType`, `_DSInputFrame`, `_DSBand`, `test_tabs.py`, `SnapshotHost`, `.__init__`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 54 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 54 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_snapshot_coverage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11578947368421053 - nodes in this community are weakly interconnected._
- **Why does `DSSelectInput` connect `DSSelectInput` to `DSInputBase`, `._enter_search`, `components/__init__.py`, `.set_options`, `qss_color`, `Hashable`, `DSOption`, `.set_empty_message`, `TestSelectInputOptions`, `SignalRecorderMock`, `pyqt6_qtwidgets`, `.browse_max_items`, `.empty_message`, `.searchable`, `helpers/__init__.py`, `.option_rect`, `_DSCombo`, `._leave_search`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `DSImage` (e.g. with `DSAvatar` and `DSAvatarProfile`) actually correct?**
  _`DSImage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._