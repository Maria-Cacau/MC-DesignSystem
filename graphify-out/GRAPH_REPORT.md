# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 203 files · ~55,278 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 2848 nodes · 5974 edges · 159 communities (79 shown, 80 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 441 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c36a6ccd`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- test_snapshot_coverage.py
- publish
- pytest
- pre-merge.yml
- on_modal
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
- DSImage
- DSStatusType
- make
- DSSelectInput
- pyqt6_qtcore
- DSPalette
- DSTable
- TestSelectInputSearch
- .pixmap
- TestCheckbox
- story.py
- TestSelectable
- TestButton
- _DSNavItemButton
- test_scroll_bar.py
- DSTabs
- TestSelectInputOptions
- ._build_view
- DSDialogAction
- test_table.py
- DSTextInput
- DSSelectable
- bump
- test_select_input.py
- pyqt6_qtwidgets
- tables/__init__.py
- DSButton
- DSAreaInput
- make
- test_tabs.py
- DSBadge
- make
- accept
- DSCircle
- DSInputGroup
- LoadingHandlerSpy
- DSNotice
- mocks/__init__.py
- .from_pixmap
- test_input_group.py
- DSLabel
- test_image.py
- DSCheckbox
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSSegmented
- DSEmptyState
- masks/types.py
- test_fonts.py
- DSDialogModel
- DSButtonWidth
- make_profile
- make
- snapshot.py
- snapshot
- TestTabsInteraction
- .message
- DSSidebar
- DSMaskable
- test_selectable.py
- _DSTableModel
- DSSectionHeader
- .from_icon
- DSImageLabel
- TestInputGroupAlignment
- DSInputMask
- make_avatar
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- _DSSearchDelegate
- SignalRecorderMock
- DSOption
- DSBadgeSize
- _DSPalette
- helpers/__init__.py
- DSTableBadge
- TestTabsCurrent
- TestStatusType
- make_empty
- MethodSpy
- test_dialog.py
- DSInputType
- test_colors.py
- TestIcon
- make
- DSTableColumn
- .dark_brand
- _DSBand
- DSLoadingHandler
- is_running
- test_input_validator.py
- stories/buttons/button.py
- components/__init__.py
- DSNavItem
- TestInputGroupSubmit
- _DSCombo
- TestSidebarHeader
- DSCurrencySpec
- test_label_style.py
- test_typography_token.py
- test_types.py
- TestSidebarSelection
- TestPaletteable
- TestDSDialogConfirm
- TestTextStyle
- components/tables/table.py
- DSDigitSpec
- test_icon_size.py
- DSButtonState
- dialogs/__init__.py
- TestSidebarItems
- test_mask_handler.py
- test_blink_animation.py

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 147 edges
2. `qss_color()` - 66 edges
3. `DSImage` - 59 edges
4. `DSSelectInput` - 48 edges
5. `DSSelectorBase` - 47 edges
6. `DSButton` - 45 edges
7. `DSPaletteable` - 44 edges
8. `DSDialog` - 42 edges
9. `DSTable` - 42 edges
10. `make()` - 42 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSAvatarProfile`  [INFERRED]
  tests/components/avatars/test_avatar_profile.py → src/mc_designsystem/components/avatars/avatar_profile.py
- `build()` --calls--> `DSBadge`  [INFERRED]
  tests/components/badges/test_badge.py → src/mc_designsystem/components/badges/badge.py
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py

## Import Cycles
- None detected.

## Communities (159 total, 80 thin omitted)

### Community 0 - "DSInputBase"
Cohesion: 0.05
Nodes (11): DSInputBase, _DSInputFrame, _DSDateEdit, DSDateInput, _to_qdate(), make(), build(), TestDateInput (+3 more)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.11
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "on_modal"
Cohesion: 0.18
Nodes (7): click(), form(), TestDSDialogGrowingContent, open_dialog(), TestDSDialogTrigger, TriggerRecorderMock, on_modal()

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.09
Nodes (11): click(), focus(), keys(), make(), build(), TestSegmentedIndicator, TestSegmentedKeyboard, TestSegmentedLayout (+3 more)

### Community 8 - "DSDialog"
Cohesion: 0.08
Nodes (7): DSDialog, build(), _confirm(), _form(), _form_error(), _notice(), _submit()

### Community 9 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 10 - "workflow-audit.yml"
Cohesion: 0.22
Nodes (8): jobs, workflow-audit, name, on, pull_request, permissions, contents, uses

### Community 11 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 12 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.13
Nodes (9): add(), _icon_font_warmed(), image(), pytest_configure(), pytest_runtest_makereport(), snapshot_host(), snapshot_report(), repo() (+1 more)

### Community 18 - "tokens/__init__.py"
Cohesion: 0.05
Nodes (12): DSColorTokens, with_alpha(), DSFontFamily, DSFontFamilyToken, DSIconStyle, DSLayoutTokens, _token(), DSShadowConfig (+4 more)

### Community 19 - "DSContainer"
Cohesion: 0.06
Nodes (4): DSStatCard, DSContainer, TestStatCard, TestContainer

### Community 21 - "DSImage"
Cohesion: 0.05
Nodes (5): DSAvatar, DSAvatarProfile, DSImage, DSImageable, DSPaletteable

### Community 22 - "DSStatusType"
Cohesion: 0.06
Nodes (9): _status_icon(), DSIconLabel, glyph(), icon_font(), paint_icon(), DSIcon, DSIconSize, DSStatusType (+1 more)

### Community 23 - "make"
Cohesion: 0.19
Nodes (5): cursor(), key(), make(), build(), type_()

### Community 24 - "DSSelectInput"
Cohesion: 0.11
Nodes (4): DSSelectInput, _disabled(), _error(), _select()

### Community 25 - "pyqt6_qtcore"
Cohesion: 0.12
Nodes (7): _focus_editor(), _hover_month(), _hover_last(), _hover_second_row(), focus(), hover(), DSPendingStory

### Community 26 - "DSPalette"
Cohesion: 0.07
Nodes (12): _calendar_qss(), _make_divider(), _style_divider(), _view_qss(), ds_scrollbar_style(), _orientation_style(), qss_color(), DSPalette (+4 more)

### Community 27 - "DSTable"
Cohesion: 0.11
Nodes (4): DSTable, _column_highlight(), _row_highlight(), _table()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.10
Nodes (4): activate_first(), focus_out(), TestSelectInputSearch, type_text()

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "story.py"
Cohesion: 0.12
Nodes (3): _story(), DSStory, DSStoryState

### Community 35 - "test_scroll_bar.py"
Cohesion: 0.09
Nodes (7): _DSAreaEdit, ds_scrollbar_setup(), DSScrollBar, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 39 - "DSDialogAction"
Cohesion: 0.18
Nodes (4): DSDialogAction, build(), make_dialog(), TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.10
Nodes (10): columns(), make(), build(), rows(), table(), TestTableColumns, TestTableContent, TestTableHeight (+2 more)

### Community 41 - "DSTextInput"
Cohesion: 0.10
Nodes (7): DSTextInput, TestMaskHandler, _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "test_select_input.py"
Cohesion: 0.17
Nodes (9): emitted(), make(), build(), picked(), search_host(), searching(), select(), shown() (+1 more)

### Community 46 - "tables/__init__.py"
Cohesion: 0.10
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 47 - "DSButton"
Cohesion: 0.08
Nodes (4): _blank_icon(), DSButton, _with_trailing_space(), build()

### Community 48 - "DSAreaInput"
Cohesion: 0.07
Nodes (12): _check_mode(), DSAreaInput, _check_mode(), DSSizeMode, field_height(), host(), make(), build() (+4 more)

### Community 49 - "make"
Cohesion: 0.06
Nodes (7): make(), build(), TestBadge, make_notice(), TestNotice, TestPaletteDefaults, TestPaletteFromAccent

### Community 50 - "test_tabs.py"
Cohesion: 0.29
Nodes (5): emitted(), focusable(), make(), tabs(), TestTabsAppearance

### Community 52 - "make"
Cohesion: 0.17
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.10
Nodes (4): DSCircle, TestDSCircle, _dot(), _with_content()

### Community 56 - "LoadingHandlerSpy"
Cohesion: 0.16
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 57 - "DSNotice"
Cohesion: 0.14
Nodes (3): DSNotice, build(), _notice()

### Community 60 - "test_input_group.py"
Cohesion: 0.15
Nodes (7): group(), make_group(), build(), parts(), submit_group(), TestInputGroupButtonWidth, TestInputGroupLayout

### Community 61 - "DSLabel"
Cohesion: 0.17
Nodes (4): DSLabel, build(), _container(), _label()

### Community 62 - "test_image.py"
Cohesion: 0.11
Nodes (7): png_path(), search(), source(), TestImageBuild, TestImageCache, TestImageTinted, ink()

### Community 63 - "DSCheckbox"
Cohesion: 0.13
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 64 - "make"
Cohesion: 0.22
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.10
Nodes (6): _png(), report(), TestSnapshotReport, highlight_diff(), _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.17
Nodes (3): DSEmptyState, _style_for(), _empty_state()

### Community 72 - "masks/types.py"
Cohesion: 0.15
Nodes (3): _format_pattern(), only_digits(), TestOnlyDigits

### Community 73 - "test_fonts.py"
Cohesion: 0.09
Nodes (8): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, _rewarm_icon_font(), TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.18
Nodes (3): DSDialogModel, labels(), TestDSDialogHeader

### Community 76 - "make_profile"
Cohesion: 0.22
Nodes (3): make_profile(), build(), TestAvatarProfile

### Community 78 - "snapshot.py"
Cohesion: 0.13
Nodes (6): TestSnapshots, baseline_path(), font_report(), main(), missing_ids(), SnapshotHost

### Community 79 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 80 - "TestTabsInteraction"
Cohesion: 0.22
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 84 - "test_selectable.py"
Cohesion: 0.13
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 86 - "DSSectionHeader"
Cohesion: 0.17
Nodes (3): DSSectionHeader, TestSectionHeader, _header()

### Community 89 - "TestInputGroupAlignment"
Cohesion: 0.39
Nodes (3): field_box_top(), TestInputGroupAlignment, top_of()

### Community 91 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 93 - "select_story_ids"
Cohesion: 0.23
Nodes (3): pytest_collection_modifyitems(), TestSelectStoryIds, select_story_ids()

### Community 95 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): DSNavGroup, items(), selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 97 - "SignalRecorderMock"
Cohesion: 0.27
Nodes (4): boxes(), emitted(), group(), SignalRecorderMock

### Community 102 - "DSTableBadge"
Cohesion: 0.19
Nodes (3): _as_badge(), _cell_text(), DSTableBadge

### Community 103 - "TestTabsCurrent"
Cohesion: 0.17
Nodes (3): build(), opts(), TestTabsCurrent

### Community 105 - "make_empty"
Cohesion: 0.27
Nodes (3): make_empty(), build(), TestEmptyState

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "test_dialog.py"
Cohesion: 0.17
Nodes (4): form_with(), TestDSDialogActionPalette, TestDSDialogTestSupport, TestDSDialogWidth

### Community 109 - "test_colors.py"
Cohesion: 0.22
Nodes (3): TestColorSources, TestQssColor, TestWithAlpha

### Community 111 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 112 - "DSTableColumn"
Cohesion: 0.20
Nodes (4): _DSRowDelegate, DSTableColumn, big_table(), _columns()

### Community 114 - "_DSBand"
Cohesion: 0.11
Nodes (3): _band_style(), _DSBand, _DSSlot

### Community 120 - "DSNavItem"
Cohesion: 0.22
Nodes (4): DSNavItem, _groups(), _selected(), _sidebar()

### Community 126 - "DSCurrencySpec"
Cohesion: 0.22
Nodes (3): DSComposedSpec, DSCurrencySpec, _format_currency()

### Community 129 - "test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 131 - "TestPaletteable"
Cohesion: 0.31
Nodes (3): palette_case(), make(), TestPaletteable

### Community 135 - "components/tables/table.py"
Cohesion: 0.10
Nodes (11): DSContainerStyle, _DSHeader, _header_font(), _header_height(), _line_height(), _row_height(), _text_color(), _text_width() (+3 more)

### Community 149 - "test_blink_animation.py"
Cohesion: 0.47
Nodes (3): alphas(), blink(), target()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 972 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **80 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `TestPaletteable`, `components/tables/table.py`, `DSDialog`, `.__init__`, `.focus_ring`, `tokens/__init__.py`, `DSContainer`, `_DSCheckboxItem`, `DSImage`, `DSStatusType`, `TestCheckbox`, `TestButton`, `_DSNavItemButton`, `DSTabs`, `DSDialogAction`, `test_table.py`, `pyqt6_qtwidgets`, `DSAreaInput`, `make`, `test_tabs.py`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSNotice`, `DSLabel`, `DSCheckbox`, `DSStatusBar`, `DSSegmented`, `DSEmptyState`, `DSButtonWidth`, `make`, `snapshot.py`, `DSSidebar`, `_DSTableModel`, `DSSectionHeader`, `make_avatar`, `_DSSearchDelegate`, `DSBadgeSize`, `TestStatusType`, `DSInputType`, `DSTableColumn`, `.dark_brand`, `_DSBand`?**
  _High betweenness centrality (0.128) - this node is a cross-community bridge._
- **Are the 49 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 49 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSInputBase` be split into smaller, more focused modules?**
  _Cohesion score 0.05069124423963134 - nodes in this community are weakly interconnected._
- **Why does `DSSidebar` connect `DSSidebar` to `TestSidebarSelection`, `TestPaletteable`, `.set_item_tag`, `.dark_brand`, `DSImage`, `components/__init__.py`, `DSNavItem`, `DSPalette`, `TestSidebarHeader`, `test_sidebar.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `qss_color()` (e.g. with `.test_background_uses_tint()` and `.test_dot_and_text_use_on_tint()`) actually correct?**
  _`qss_color()` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_snapshot_coverage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11052631578947368 - nodes in this community are weakly interconnected._