# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 216 files · ~65,769 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 3227 nodes · 6998 edges · 174 communities (91 shown, 83 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 603 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `845bebee`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- test_snapshot_coverage.py
- publish
- DSTextInput
- pre-merge.yml
- form
- ci.yml
- make
- DSDialog
- policies
- workflow-audit.yml
- pull_request_template.md
- test_package.py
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
- pyqt6_qtcore
- DSPalette
- ._apply_widths
- TestSelectInputSearch
- DSImage
- TestCheckbox
- story.py
- TestSelectable
- TestButton
- _DSNavItemButton
- DSSegmented
- DSTabs
- TestSelectInputOptions
- _DSTableView
- DSDialogAction
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- test_select_input.py
- DSPaletteable
- tables/__init__.py
- DSButton
- DSAreaInput
- make
- DSAvatarProfile
- DSBadge
- make
- accept
- DSCircle
- DSInputGroup
- DSScrollArea
- DSNotice
- mocks/__init__.py
- .blank
- test_input_group.py
- DSLabel
- test_image.py
- snapshot_report.py
- SignalRecorderMock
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
- DSTableColumn
- components/__init__.py
- .from_icon
- DSImageLabel
- DSTable
- DSInputMask
- make_avatar
- DSInputType
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- _DSSearchDelegate
- DSAvatar
- .from_pixmap
- DSBadgeSize
- components/dialogs/dialog.py
- keys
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
- TestSegmentedKeyboard
- _DSSlot
- test_tabs.py
- is_running
- TestInputValidator
- TestTableIdentifier
- test_size_mode.py
- DSNavItem
- TestInputGroupSubmit
- _DSCombo
- DSImageable
- TestSidebarHeader
- TestTabsInteraction
- TestLabelStyle
- TestTypographyToken
- test_types.py
- TestSidebarSelection
- TestPaletteable
- on_modal
- test_maskable.py
- components/tables/table.py
- ._refresh_content_widths
- DSDigitSpec
- test_icon_size.py
- DSButtonState
- _DSBand
- masks/types.py
- test_dialog.py
- TestSidebarItems
- DSIdentifiable
- _DSPalette
- TestTextStyle
- TestInputGroupLayout
- test_mask_handler.py
- test_checkbox.py
- stories/avatars/avatar.py
- test_cell_kind.py
- .__init__
- test_colors.py
- test_segmented.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 151 edges
2. `qss_color()` - 70 edges
3. `DSImage` - 64 edges
4. `DSSelectInput` - 61 edges
5. `DSTable` - 54 edges
6. `DSSelectorBase` - 52 edges
7. `DSButton` - 51 edges
8. `DSDialog` - 51 edges
9. `DSSegmented` - 48 edges
10. `DSIdentifiable` - 48 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSAvatarProfile`  [INFERRED]
  tests/components/avatars/test_avatar_profile.py → src/mc_designsystem/components/avatars/avatar_profile.py
- `build()` --calls--> `DSBadge`  [INFERRED]
  tests/components/badges/test_badge.py → src/mc_designsystem/components/badges/badge.py
- `build()` --calls--> `DSButton`  [INFERRED]
  tests/components/buttons/test_button.py → src/mc_designsystem/components/buttons/button.py
- `build()` --calls--> `DSNotice`  [INFERRED]
  tests/components/feedback/test_notice.py → src/mc_designsystem/components/feedback/notice.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py

## Import Cycles
- None detected.

## Communities (174 total, 83 thin omitted)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.14
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.09
Nodes (7): DSTextInput, TestTextInputIdentifier, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "form"
Cohesion: 0.19
Nodes (7): click(), form(), build(), TestDSDialogGrowingContent, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.14
Nodes (4): make(), build(), TestSegmentedIndicator, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (5): DSDialog, TestDialogIdentifier, _form(), _form_error(), _submit()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.13
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.04
Nodes (10): DSColorTokens, DSFontFamily, DSIconStyle, DSLayoutTokens, DSPaletteRole, DSShadowConfig, DSShadows, DSTextStyle (+2 more)

### Community 19 - "DSContainer"
Cohesion: 0.05
Nodes (7): DSStatCard, DSContainer, TestStatCard, TestStatCardIdentifier, TestContainer, TestContainerIdentifier, _container()

### Community 21 - "DSIconLabel"
Cohesion: 0.21
Nodes (3): DSIconLabel, TestIconLabel, TestIconLabelIdentifier

### Community 22 - "DSLoadingHandler"
Cohesion: 0.06
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 23 - "DSCheckbox"
Cohesion: 0.14
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.07
Nodes (5): DSSelectInput, TestSelectInputIdentifier, _disabled(), _error(), _select()

### Community 26 - "DSPalette"
Cohesion: 0.06
Nodes (13): _calendar_qss(), _make_divider(), _style_divider(), _text_color(), qss_color(), with_alpha(), DSPalette, _token() (+5 more)

### Community 27 - "._apply_widths"
Cohesion: 0.10
Nodes (6): _header_font(), _header_height(), _line_height(), _row_height(), _text_width(), _wrapped_height()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.11
Nodes (3): focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.07
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "story.py"
Cohesion: 0.12
Nodes (3): _story(), DSStory, DSStoryState

### Community 33 - "TestButton"
Cohesion: 0.12
Nodes (3): make(), build(), TestButton

### Community 35 - "DSSegmented"
Cohesion: 0.10
Nodes (4): DSSegmented, anchors(), TestSegmentedIdentifier, _segmented()

### Community 36 - "DSTabs"
Cohesion: 0.13
Nodes (4): DSTabs, anchors(), TestTabsIdentifier, _tabs()

### Community 39 - "DSDialogAction"
Cohesion: 0.18
Nodes (4): DSDialogAction, build(), make_dialog(), TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.09
Nodes (11): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableColumns, TestTableContent (+3 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.16
Nodes (6): cursor(), key(), make(), build(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "test_select_input.py"
Cohesion: 0.15
Nodes (10): activate_first(), emitted(), make(), build(), picked(), search_host(), searching(), select() (+2 more)

### Community 46 - "tables/__init__.py"
Cohesion: 0.10
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 48 - "DSAreaInput"
Cohesion: 0.05
Nodes (14): _check_mode(), _DSAreaEdit, DSAreaInput, _check_mode(), DSSizeMode, field_height(), host(), make() (+6 more)

### Community 49 - "make"
Cohesion: 0.06
Nodes (8): make(), build(), TestBadge, make_notice(), build(), TestNotice, TestPaletteDefaults, TestPaletteFromAccent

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
Cohesion: 0.11
Nodes (3): DSInputGroup, TestInputGroupIdentifier, _group()

### Community 56 - "DSScrollArea"
Cohesion: 0.10
Nodes (7): DSScrollArea, DSScrollBar, TestScrollAreaBuild, send_enter(), send_leave(), TestScrollBarHover, _scroll_area()

### Community 58 - "mocks/__init__.py"
Cohesion: 0.16
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 59 - ".blank"
Cohesion: 0.13
Nodes (4): load(), load(), TestImageBlank, TestImageSources

### Community 60 - "test_input_group.py"
Cohesion: 0.16
Nodes (9): field_box_top(), group(), make_group(), build(), parts(), submit_group(), TestInputGroupAlignment, TestInputGroupButtonWidth (+1 more)

### Community 61 - "DSLabel"
Cohesion: 0.10
Nodes (4): DSLabel, DSLabelStyle, TestLabelIdentifier, _label()

### Community 62 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 63 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 64 - "SignalRecorderMock"
Cohesion: 0.16
Nodes (5): make(), build(), TestTextInput, typed(), SignalRecorderMock

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 69 - "DSStatusBar"
Cohesion: 0.11
Nodes (4): DSStatusBar, build(), TestStatusBarIdentifier, _bar()

### Community 70 - "stories/inputs/text_input.py"
Cohesion: 0.11
Nodes (9): _build(), _stories_of(), _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover() (+1 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.12
Nodes (5): DSEmptyState, _style_for(), build(), TestEmptyStateIdentifier, _empty_state()

### Community 72 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 73 - "test_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), DSFontFamilyToken, load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.13
Nodes (6): DSDialogModel, labels(), TestDSDialogHeader, _confirm(), _notice(), identified_dialog()

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 77 - "make"
Cohesion: 0.13
Nodes (4): make(), build(), TestLabel, TestPaletteDarkBrand

### Community 78 - "TestIdentifiable"
Cohesion: 0.08
Nodes (9): ds_key_segment(), build(), make(), build(), named(), Page, TestIdentifiable, TestIdentifierKeySegment (+1 more)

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

### Community 85 - "DSTableColumn"
Cohesion: 0.10
Nodes (5): _DSRowDelegate, _DSTableModel, DSTableColumn, big_table(), _columns()

### Community 86 - "components/__init__.py"
Cohesion: 0.12
Nodes (4): DSSectionHeader, TestSectionHeader, TestSectionHeaderIdentifier, _header()

### Community 87 - ".from_icon"
Cohesion: 0.15
Nodes (4): TestNoticeIdentifier, TestImageResolved, build(), _notice()

### Community 89 - "DSTable"
Cohesion: 0.13
Nodes (4): DSTable, _column_highlight(), _row_highlight(), _table()

### Community 93 - "select_story_ids"
Cohesion: 0.23
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 95 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): items(), Page, selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 97 - "DSAvatar"
Cohesion: 0.09
Nodes (5): DSAvatar, initials_from_name(), build(), TestAvatarIdentifier, TestInitialsFromName

### Community 100 - "components/dialogs/dialog.py"
Cohesion: 0.08
Nodes (7): _status_icon(), glyph(), icon_font(), paint_icon(), DSIcon, DSIconSize, DSStatusType

### Community 101 - "keys"
Cohesion: 0.23
Nodes (4): click(), keys(), TestSegmentedMultiple, TestSegmentedRequiredSelection

### Community 102 - "snapshot.py"
Cohesion: 0.13
Nodes (6): TestSnapshots, baseline_path(), font_report(), main(), missing_ids(), SnapshotHost

### Community 103 - "DSOption"
Cohesion: 0.17
Nodes (3): DSOption, TestCheckboxIdentifier, TestOption

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "TestStyleRole"
Cohesion: 0.19
Nodes (4): roles_of(), selector_lines(), sidebar_with_header(), TestStyleRole

### Community 115 - "test_tabs.py"
Cohesion: 0.15
Nodes (8): emitted(), focusable(), make(), build(), opts(), tabs(), TestTabsAppearance, TestTabsCurrent

### Community 120 - "DSNavItem"
Cohesion: 0.20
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
Cohesion: 0.19
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 135 - "components/tables/table.py"
Cohesion: 0.09
Nodes (9): ds_scrollbar_setup(), ds_scrollbar_style(), _orientation_style(), _DSHeader, _view_qss(), ds_set_style_role(), ds_style_selector(), DSStyleRole (+1 more)

### Community 141 - "_DSBand"
Cohesion: 0.16
Nodes (3): _band_style(), _DSBand, _pad_left()

### Community 142 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 143 - "test_dialog.py"
Cohesion: 0.17
Nodes (4): form_with(), TestDSDialogActionPalette, TestDSDialogTestSupport, TestDSDialogWidth

### Community 152 - "DSIdentifiable"
Cohesion: 0.08
Nodes (6): DSContainerStyle, ds_apply_part_name(), ds_part_name(), ds_unique_segments(), DSIdentifiable, DSIdentifierPart

### Community 158 - "test_checkbox.py"
Cohesion: 0.36
Nodes (4): boxes(), emitted(), Flag, group()

### Community 165 - "test_colors.py"
Cohesion: 0.22
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1045 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **83 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `TestPaletteable`, `components/tables/table.py`, `DSDialog`, `Hashable`, `.current_key`, `tokens/__init__.py`, `DSContainer`, `_DSCheckboxItem`, `.__init__`, `DSIdentifiable`, `pyqt6_qtcore`, `._apply_widths`, `TestCheckbox`, `_DSNavItemButton`, `.__init__`, `DSSegmented`, `DSDialogAction`, `test_table.py`, `DSPaletteable`, `DSAreaInput`, `make`, `DSAvatarProfile`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSScrollArea`, `DSLabel`, `DSEmptyState`, `DSButtonWidth`, `make`, `make`, `DSDateInput`, `DSSidebar`, `DSTableColumn`, `components/__init__.py`, `make_avatar`, `DSInputType`, `_DSSearchDelegate`, `DSAvatar`, `DSBadgeSize`, `components/dialogs/dialog.py`, `snapshot.py`, `DSOption`, `TestStatusType`, `_DSInputFrame`, `test_tabs.py`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 51 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_snapshot_coverage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14166666666666666 - nodes in this community are weakly interconnected._
- **Why does `DSImage` connect `DSImage` to `components/tables/table.py`, `DSDialog`, `tokens/__init__.py`, `DSIdentifiable`, `pyqt6_qtcore`, `DSPalette`, `stories/avatars/avatar.py`, `_DSNavItemButton`, `DSPaletteable`, `DSButton`, `DSAvatarProfile`, `DSNotice`, `.blank`, `DSLabel`, `test_image.py`, `DSEmptyState`, `DSButtonWidth`, `DSDateInput`, `components/__init__.py`, `.from_icon`, `DSImageLabel`, `DSAvatar`, `.from_pixmap`, `components/dialogs/dialog.py`, `DSNavItem`, `DSImageable`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `qss_color()` (e.g. with `.test_background_uses_tint()` and `.test_dot_and_text_use_on_tint()`) actually correct?**
  _`qss_color()` has 23 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._