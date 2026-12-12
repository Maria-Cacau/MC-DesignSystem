# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 219 files · ~66,660 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3252 nodes · 7036 edges · 176 communities (92 shown, 84 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 604 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `24b3ac1a`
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
- LoadingHandlerSpy
- MC-DesignSystem
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- DSContainer
- _DSCheckboxItem
- DSIconLabel
- DSLoadingHandler
- DSCheckbox
- DSSelectInput
- qss_color
- DSPalette
- DSTable
- TestSelectInputSearch
- QPixmap
- TestCheckbox
- story.py
- TestSelectable
- TestButton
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
- pyqt6_qtcore
- tables/__init__.py
- DSButton
- DSAreaInput
- make
- DSAvatar
- DSBadge
- make
- accept
- DSCircle
- DSInputGroup
- DSScrollArea
- DSNotice
- mocks/__init__.py
- .from_pixmap
- test_input_group.py
- DSLabel
- test_image.py
- snapshot_report.py
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- stories/inputs/text_input.py
- DSEmptyState
- DSCurrencySpec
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
- DSMaskable
- test_selectable.py
- _DSTableModel
- DSSectionHeader
- .from_icon
- _DSSegmentButton
- DSInputMask
- make_notice
- DSInputType
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- _DSSearchDelegate
- make_avatar
- _DSSegmentLayout
- DSBadgeSize
- DSImage
- snapshot.py
- DSOption
- TestStatusType
- test_empty_state.py
- MethodSpy
- TestStyleRole
- _DSInputFrame
- _DSDateEdit
- TestIcon
- make
- dialogs/__init__.py
- TestTabsNative
- _DSBand
- test_tabs.py
- is_running
- TestInputValidator
- TestTableIdentifier
- SnapshotHost
- DSNavItem
- TestInputGroupSubmit
- _DSCombo
- .from_accent
- TestSidebarHeader
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_types.py
- TestSidebarSelection
- TestPaletteable
- on_modal
- test_maskable.py
- DSStatusType
- components/tables/table.py
- ._refresh_content_widths
- DSDigitSpec
- test_icon_size.py
- DSButtonState
- _DSHeader
- masks/types.py
- .dark_brand
- .set_palette
- .__init__
- TestSidebarItems
- TestInputGroupAlignment
- TestPaletteDefaults
- helpers/__init__.py
- _DSPalette
- TestTextStyle
- test_mask_handler.py
- .blank
- components/__init__.py
- test_cell_kind.py
- .__init__
- test_colors.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 153 edges
2. `qss_color()` - 70 edges
3. `DSImage` - 64 edges
4. `DSSelectInput` - 61 edges
5. `DSTable` - 54 edges
6. `DSButton` - 51 edges
7. `DSDialog` - 51 edges
8. `DSSegmented` - 50 edges
9. `DSPaletteable` - 48 edges
10. `DSIdentifiable` - 48 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSAvatarProfile`  [INFERRED]
  tests/components/avatars/test_avatar_profile.py → src/mc_designsystem/components/avatars/avatar_profile.py
- `build()` --calls--> `DSBadge`  [INFERRED]
  tests/components/badges/test_badge.py → src/mc_designsystem/components/badges/badge.py
- `build()` --calls--> `DSButton`  [INFERRED]
  tests/components/buttons/test_button.py → src/mc_designsystem/components/buttons/button.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py

## Import Cycles
- None detected.

## Communities (176 total, 84 thin omitted)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.15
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
Cohesion: 0.10
Nodes (11): click(), form(), build(), form_with(), TestDSDialogActionPalette, TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog() (+3 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.08
Nodes (15): button_of(), buttons(), click(), press(), focus(), keys(), make(), build() (+7 more)

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (9): DSDialog, DSDialogAction, build(), TestDialogIdentifier, _form(), _form_error(), _notice(), _submit() (+1 more)

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "LoadingHandlerSpy"
Cohesion: 0.12
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.15
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (11): DSColorTokens, DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, DSPaletteRole, DSShadowConfig, DSShadows (+3 more)

### Community 19 - "DSContainer"
Cohesion: 0.05
Nodes (7): DSStatCard, DSContainer, TestStatCard, TestStatCardIdentifier, TestContainer, TestContainerIdentifier, _container()

### Community 21 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 23 - "DSCheckbox"
Cohesion: 0.14
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.11
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 25 - "qss_color"
Cohesion: 0.07
Nodes (7): _calendar_qss(), paint_drop_icon(), _DSCompleter, qss_color(), with_alpha(), DSIcon, _token()

### Community 26 - "DSPalette"
Cohesion: 0.13
Nodes (7): ds_scrollbar_style(), _orientation_style(), _view_qss(), DSPalette, TestScrollBarInComponents, TestScrollBarStyle, TestPaletteDerived

### Community 27 - "DSTable"
Cohesion: 0.10
Nodes (8): DSTable, _pad_left(), DSTableColumn, big_table(), _column_highlight(), _columns(), _row_highlight(), _table()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.10
Nodes (4): activate_first(), focus_out(), TestSelectInputSearch, type_text()

### Community 30 - "TestCheckbox"
Cohesion: 0.09
Nodes (7): box_point(), boxes(), emitted(), Flag, group(), label_point(), TestCheckbox

### Community 31 - "story.py"
Cohesion: 0.11
Nodes (3): _story(), DSStory, DSStoryState

### Community 33 - "TestButton"
Cohesion: 0.11
Nodes (3): make(), build(), TestButton

### Community 35 - "DSSegmented"
Cohesion: 0.13
Nodes (5): DSSegmented, names(), TestSegmentedIdentifier, _four_options(), _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.11
Nodes (4): DSTabs, tab_names(), TestTabsIdentifier, _tabs()

### Community 38 - "._build_view"
Cohesion: 0.12
Nodes (3): _DSRowDelegate, _DSTableView, _row_height()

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
Cohesion: 0.15
Nodes (10): emitted(), make(), build(), picked(), search_host(), searching(), select(), shown() (+2 more)

### Community 46 - "tables/__init__.py"
Cohesion: 0.10
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 47 - "DSButton"
Cohesion: 0.11
Nodes (3): DSButton, TestButtonIdentifier, build()

### Community 48 - "DSAreaInput"
Cohesion: 0.06
Nodes (13): _check_mode(), DSAreaInput, _check_mode(), DSSizeMode, field_height(), host(), make(), build() (+5 more)

### Community 49 - "make"
Cohesion: 0.15
Nodes (3): make(), build(), TestBadge

### Community 50 - "DSAvatar"
Cohesion: 0.07
Nodes (4): DSAvatar, DSAvatarProfile, TestAvatarProfileIdentifier, TestAvatarIdentifier

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.09
Nodes (5): DSCircle, TestCircleIdentifier, TestDSCircle, _dot(), _with_content()

### Community 56 - "DSScrollArea"
Cohesion: 0.06
Nodes (11): _DSAreaEdit, DSScrollArea, ds_scrollbar_setup(), DSScrollBar, TestScrollAreaBuild, TestScrollAreaPalette, send_enter(), send_leave() (+3 more)

### Community 57 - "DSNotice"
Cohesion: 0.14
Nodes (3): DSNotice, build(), _notice()

### Community 58 - "mocks/__init__.py"
Cohesion: 0.16
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 59 - ".from_pixmap"
Cohesion: 0.12
Nodes (4): load(), TestImagePadded, TestImageSized, TestImageSources

### Community 60 - "test_input_group.py"
Cohesion: 0.13
Nodes (8): group(), make_group(), build(), parts(), submit_group(), TestInputGroupButtonWidth, TestInputGroupIdentifier, TestInputGroupLayout

### Community 61 - "DSLabel"
Cohesion: 0.15
Nodes (4): DSLabel, DSLabelStyle, TestLabelIdentifier, _label()

### Community 62 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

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

### Community 70 - "stories/inputs/text_input.py"
Cohesion: 0.11
Nodes (9): _build(), _stories_of(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover() (+1 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.14
Nodes (5): DSEmptyState, _style_for(), build(), TestEmptyStateIdentifier, _empty_state()

### Community 72 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 73 - "test_fonts.py"
Cohesion: 0.10
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.16
Nodes (4): DSDialogModel, labels(), TestDSDialogHeader, _confirm()

### Community 75 - "DSButtonWidth"
Cohesion: 0.10
Nodes (3): DSButtonType, DSButtonWidth, load()

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 77 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 78 - "TestIdentifiable"
Cohesion: 0.05
Nodes (11): build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment, IdentifiableHostMock (+3 more)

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

### Community 84 - "test_selectable.py"
Cohesion: 0.14
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 86 - "DSSectionHeader"
Cohesion: 0.08
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 87 - ".from_icon"
Cohesion: 0.14
Nodes (4): DSImageLabel, TestNoticeIdentifier, TestImageLabel, TestImageResolved

### Community 93 - "select_story_ids"
Cohesion: 0.23
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 95 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 97 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 100 - "DSImage"
Cohesion: 0.05
Nodes (6): glyph(), icon_font(), paint_icon(), DSImage, DSImageable, DSIconSize

### Community 102 - "snapshot.py"
Cohesion: 0.18
Nodes (5): TestSnapshots, baseline_path(), font_report(), main(), missing_ids()

### Community 103 - "DSOption"
Cohesion: 0.14
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 111 - "make"
Cohesion: 0.23
Nodes (3): make(), build(), TestStatusBar

### Community 113 - "TestTabsNative"
Cohesion: 0.20
Nodes (3): build(), opts(), TestTabsNative

### Community 114 - "_DSBand"
Cohesion: 0.11
Nodes (4): _band_style(), _DSBand, _DSSlot, _text_color()

### Community 115 - "test_tabs.py"
Cohesion: 0.18
Nodes (6): emitted(), focusable(), make(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 120 - "DSNavItem"
Cohesion: 0.23
Nodes (4): DSNavGroup, DSNavItem, TestSidebarIdentifier, _groups()

### Community 126 - "TestTabsInteraction"
Cohesion: 0.16
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 131 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 132 - "on_modal"
Cohesion: 0.13
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 134 - "DSStatusType"
Cohesion: 0.11
Nodes (3): _status_icon(), DSStatusType, _bar()

### Community 135 - "components/tables/table.py"
Cohesion: 0.10
Nodes (6): DSContainerStyle, _make_divider(), _style_divider(), ds_set_style_role(), ds_style_selector(), DSStyleRole

### Community 141 - "_DSHeader"
Cohesion: 0.18
Nodes (6): _DSHeader, _header_font(), _header_height(), _line_height(), _text_width(), _wrapped_height()

### Community 142 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 147 - "TestInputGroupAlignment"
Cohesion: 0.39
Nodes (3): field_box_top(), TestInputGroupAlignment, top_of()

### Community 152 - "helpers/__init__.py"
Cohesion: 0.08
Nodes (6): ds_apply_part_name(), ds_key_segment(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 165 - "test_colors.py"
Cohesion: 0.22
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1061 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **84 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `TestPaletteable`, `on_modal`, `test_dialog.py`, `DSStatusType`, `components/tables/table.py`, `DSDialog`, `Hashable`, `_DSHeader`, `.dark_brand`, `.set_palette`, `.__init__`, `tokens/__init__.py`, `DSContainer`, `_DSCheckboxItem`, `TestPaletteDefaults`, `.focus_ring`, `helpers/__init__.py`, `qss_color`, `TestCheckbox`, `TestButton`, `_DSNavItemButton`, `.__init__`, `._build_view`, `test_table.py`, `pyqt6_qtcore`, `DSAreaInput`, `make`, `DSAvatar`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSNotice`, `DSLabel`, `DSStatusBar`, `DSEmptyState`, `DSButtonWidth`, `make`, `make`, `DSDateInput`, `DSSidebar`, `_DSTableModel`, `DSSectionHeader`, `_DSSegmentButton`, `make_notice`, `DSInputType`, `_DSSearchDelegate`, `make_avatar`, `DSBadgeSize`, `DSImage`, `._rebuild_buttons`, `DSOption`, `TestStatusType`, `_DSInputFrame`, `_DSBand`, `test_tabs.py`, `SnapshotHost`, `.from_accent`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 51 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `DSTabs` connect `DSTabs` to `stories/inputs/text_input.py`, `.minimumSizeHint`, `DSOption`, `pyqt6_qtcore`, `DSSelectorBase`, `.__init__`, `TestTabsNative`, `.paintEvent`, `helpers/__init__.py`, `components/__init__.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `qss_color()` (e.g. with `.test_background_uses_tint()` and `.test_dot_and_text_use_on_tint()`) actually correct?**
  _`qss_color()` has 23 INFERRED edges - model-reasoned connections that need verification._
- **Should `DSTextInput` be split into smaller, more focused modules?**
  _Cohesion score 0.09401709401709402 - nodes in this community are weakly interconnected._