# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 204 files · ~56,118 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 2869 nodes · 6004 edges · 158 communities (79 shown, 79 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 443 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2b8bc168`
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
- test_package.py
- MC-DesignSystem
- conftest.py
- mc-designsystem
- DSMaskHandler
- DSSelectorBase
- tokens/__init__.py
- DSContainer
- _DSCheckboxItem
- DSStatusType
- DSIconLabel
- DSCheckbox
- DSSelectInput
- stories/inputs/text_input.py
- DSPalette
- DSTable
- TestSelectInputSearch
- DSImage
- TestCheckbox
- story.py
- TestSelectable
- TestButton
- _DSNavItemButton
- test_scroll_bar.py
- DSTabs
- DSOption
- _DSTableView
- DSDialogAction
- test_table.py
- TestMaskHandler
- DSSelectable
- bump
- test_select_input.py
- pyqt6_qtcore
- tables/types.py
- DSButton
- DSAreaInput
- make
- DSAvatar
- DSBadge
- make
- accept
- DSCircle
- DSInputGroup
- DSLoadingHandler
- DSNotice
- mocks/__init__.py
- .from_file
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
- make_notice
- DSEmptyState
- masks/types.py
- test_fonts.py
- DSDialogModel
- DSButtonWidth
- make_profile
- make
- snapshot.py
- snapshot
- make
- DSDateInput
- DSSidebar
- DSMaskable
- test_selectable.py
- DSTableColumn
- DSSectionHeader
- .from_icon
- DSImageLabel
- TestInputGroupAlignment
- DSInputMask
- make_avatar
- DSInputType
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- _DSSearchDelegate
- SignalRecorderMock
- .from_pixmap
- DSBadgeSize
- dataclasses
- DSInputValidator
- SnapshotHost
- TestTabsCurrent
- TestStatusType
- make_empty
- MethodSpy
- _DSInputFrame
- _DSDateEdit
- TestIcon
- make
- stories/tables/table.py
- .dark_brand
- _DSSlot
- test_tabs.py
- is_running
- TestInputValidator
- stories/buttons/button.py
- components/__init__.py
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
- test_paletteable.py
- on_modal
- test_maskable.py
- components/tables/table.py
- DSDigitSpec
- test_icon_size.py
- DSButtonState
- test_input_mask.py
- dialogs/__init__.py
- .blank
- TestSidebarItems
- stories/navigation/sidebar.py
- components/cards/stat_card.py
- .test_qss_color
- test_text_style.py
- .test_paste

## God Nodes (most connected - your core abstractions)
1. `DSPalette` - 147 edges
2. `qss_color()` - 66 edges
3. `DSImage` - 63 edges
4. `DSSelectInput` - 48 edges
5. `DSSelectorBase` - 47 edges
6. `DSButton` - 45 edges
7. `DSPaletteable` - 44 edges
8. `DSDialog` - 42 edges
9. `DSTable` - 42 edges
10. `make()` - 42 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSDateInput`  [INFERRED]
  tests/components/inputs/test_date_input.py → src/mc_designsystem/components/inputs/date_input.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSLabel`  [INFERRED]
  tests/components/label/test_label.py → src/mc_designsystem/components/label/label.py
- `build()` --calls--> `DSStatusBar`  [INFERRED]
  tests/components/status_bar/test_status_bar.py → src/mc_designsystem/components/status_bar/status_bar.py

## Import Cycles
- None detected.

## Communities (158 total, 79 thin omitted)

### Community 1 - "test_snapshot_coverage.py"
Cohesion: 0.11
Nodes (3): _public_widgets(), TestSnapshotCoverage, component_slug()

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

### Community 3 - "DSTextInput"
Cohesion: 0.08
Nodes (8): DSTextInput, build(), build(), _disabled(), _error(), _filled(), _input(), _mono_number()

### Community 4 - "pre-merge.yml"
Cohesion: 0.11
Nodes (17): jobs, pre-merge, name, on, pull_request, workflow_dispatch, permissions, actions (+9 more)

### Community 5 - "test_dialog.py"
Cohesion: 0.11
Nodes (10): click(), form(), build(), form_with(), TestDSDialogGrowingContent, TestDSDialogTestSupport, open_dialog(), TestDSDialogTrigger (+2 more)

### Community 6 - "ci.yml"
Cohesion: 0.15
Nodes (12): uses, with, jobs, ci, name, on, pull_request, push (+4 more)

### Community 7 - "make"
Cohesion: 0.05
Nodes (13): DSSegmented, click(), focus(), keys(), make(), build(), TestSegmentedIndicator, TestSegmentedKeyboard (+5 more)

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
Cohesion: 0.11
Nodes (16): Branches, Como contribuir, Estilo, O que é obrigatório em todo PR, Pull request, Snapshots no PR, Testes locais, Versões e release (+8 more)

### Community 12 - "test_package.py"
Cohesion: 0.14
Nodes (3): TestComponentsRender, TestPackageImports, TestPublicApi

### Community 13 - "MC-DesignSystem"
Cohesion: 0.50
Nodes (3): Development, Install, MC-DesignSystem

### Community 14 - "conftest.py"
Cohesion: 0.15
Nodes (7): add(), _icon_font_warmed(), image(), pytest_runtest_makereport(), snapshot_host(), warm_up_icon_font(), _rewarm_icon_font()

### Community 18 - "tokens/__init__.py"
Cohesion: 0.05
Nodes (6): DSFontFamily, DSFontFamilyToken, DSLayoutTokens, DSTypographyToken, DSTypographyTokens, TestCellKind

### Community 19 - "DSContainer"
Cohesion: 0.06
Nodes (5): DSStatCard, DSContainer, TestStatCard, TestContainer, _container()

### Community 21 - "DSStatusType"
Cohesion: 0.07
Nodes (8): _status_icon(), glyph(), icon_font(), paint_icon(), DSImageable, DSIcon, DSIconSize, DSStatusType

### Community 23 - "DSCheckbox"
Cohesion: 0.13
Nodes (4): DSCheckbox, _checkbox(), _disabled(), _horizontal()

### Community 24 - "DSSelectInput"
Cohesion: 0.08
Nodes (4): DSSelectInput, _disabled(), _error(), _select()

### Community 25 - "stories/inputs/text_input.py"
Cohesion: 0.14
Nodes (6): _focus_editor(), _hover_month(), _hover_last(), focus(), hover(), DSPendingStory

### Community 26 - "DSPalette"
Cohesion: 0.06
Nodes (11): _calendar_qss(), _view_qss(), ds_scrollbar_style(), _orientation_style(), qss_color(), DSPalette, TestScrollBarInComponents, TestScrollBarStyle (+3 more)

### Community 27 - "DSTable"
Cohesion: 0.08
Nodes (6): _as_badge(), _band_style(), _cell_text(), _check_mode(), DSTable, _pad_left()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.10
Nodes (4): activate_first(), focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.06
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "story.py"
Cohesion: 0.12
Nodes (3): _story(), DSStory, DSStoryState

### Community 35 - "test_scroll_bar.py"
Cohesion: 0.09
Nodes (8): _DSAreaEdit, ds_scrollbar_setup(), DSScrollBar, big_table(), send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 37 - "DSOption"
Cohesion: 0.10
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 39 - "DSDialogAction"
Cohesion: 0.19
Nodes (5): DSDialogAction, make_dialog(), TestDSDialogActionPalette, TestDSDialogConfirm, TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.09
Nodes (11): DSTableBadge, columns(), make(), build(), rows(), table(), TestTableColumns, TestTableContent (+3 more)

### Community 41 - "TestMaskHandler"
Cohesion: 0.22
Nodes (5): cursor(), key(), make(), TestMaskHandler, type_()

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "test_select_input.py"
Cohesion: 0.17
Nodes (9): emitted(), make(), build(), picked(), search_host(), searching(), select(), shown() (+1 more)

### Community 46 - "tables/types.py"
Cohesion: 0.11
Nodes (5): DSCellKind, DSTableCell, DSTableRow, TestTableDecoration, TestTableHighlight

### Community 48 - "DSAreaInput"
Cohesion: 0.07
Nodes (11): _check_mode(), DSAreaInput, DSSizeMode, field_height(), host(), make(), build(), TestAreaInput (+3 more)

### Community 50 - "DSAvatar"
Cohesion: 0.08
Nodes (3): DSAvatar, DSAvatarProfile, build()

### Community 52 - "make"
Cohesion: 0.17
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.10
Nodes (4): DSCircle, TestDSCircle, _dot(), _with_content()

### Community 56 - "DSLoadingHandler"
Cohesion: 0.10
Nodes (4): DSLoadingHandler, TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 57 - "DSNotice"
Cohesion: 0.14
Nodes (3): DSNotice, build(), _notice()

### Community 58 - "mocks/__init__.py"
Cohesion: 0.16
Nodes (5): CallbackRecorderMock, FontDatabaseMock, alphas(), blink(), target()

### Community 60 - "test_input_group.py"
Cohesion: 0.15
Nodes (7): group(), make_group(), build(), parts(), submit_group(), TestInputGroupButtonWidth, TestInputGroupLayout

### Community 61 - "DSLabel"
Cohesion: 0.14
Nodes (3): DSLabel, DSLabelStyle, _label()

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

### Community 71 - "DSEmptyState"
Cohesion: 0.17
Nodes (3): DSEmptyState, _style_for(), _empty_state()

### Community 72 - "masks/types.py"
Cohesion: 0.14
Nodes (4): DSComposedSpec, DSCurrencySpec, _format_currency(), _format_pattern()

### Community 73 - "test_fonts.py"
Cohesion: 0.11
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 74 - "DSDialogModel"
Cohesion: 0.18
Nodes (3): DSDialogModel, labels(), TestDSDialogHeader

### Community 77 - "make"
Cohesion: 0.22
Nodes (3): make(), build(), TestLabel

### Community 78 - "snapshot.py"
Cohesion: 0.15
Nodes (6): pytest_collection_modifyitems(), TestSnapshots, baseline_path(), font_report(), main(), missing_ids()

### Community 79 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 80 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestDateInput

### Community 81 - "DSDateInput"
Cohesion: 0.20
Nodes (5): DSDateInput, _to_qdate(), _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.24
Nodes (3): DSSidebar, _make_divider(), _style_divider()

### Community 84 - "test_selectable.py"
Cohesion: 0.13
Nodes (5): host(), loaded(), TestSelectableOnWidgets, widget(), SelectableHostMock

### Community 85 - "DSTableColumn"
Cohesion: 0.10
Nodes (4): _DSRowDelegate, _DSTableModel, _row_height(), DSTableColumn

### Community 86 - "DSSectionHeader"
Cohesion: 0.09
Nodes (3): DSSectionHeader, TestSectionHeader, _header()

### Community 89 - "TestInputGroupAlignment"
Cohesion: 0.48
Nodes (3): field_box_top(), TestInputGroupAlignment, top_of()

### Community 91 - "make_avatar"
Cohesion: 0.11
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 95 - "test_sidebar.py"
Cohesion: 0.21
Nodes (7): DSNavGroup, items(), selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header()

### Community 97 - "SignalRecorderMock"
Cohesion: 0.31
Nodes (4): boxes(), emitted(), group(), SignalRecorderMock

### Community 100 - "dataclasses"
Cohesion: 0.07
Nodes (7): paint_drop_icon(), DSColorTokens, _DSPalette, with_alpha(), DSIconStyle, _token(), TestWithAlpha

### Community 103 - "TestTabsCurrent"
Cohesion: 0.17
Nodes (3): build(), opts(), TestTabsCurrent

### Community 105 - "make_empty"
Cohesion: 0.27
Nodes (3): make_empty(), build(), TestEmptyState

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 111 - "make"
Cohesion: 0.27
Nodes (3): make(), build(), TestStatusBar

### Community 112 - "stories/tables/table.py"
Cohesion: 0.43
Nodes (5): _column_highlight(), _columns(), _hover_second_row(), _row_highlight(), _table()

### Community 115 - "test_tabs.py"
Cohesion: 0.29
Nodes (5): emitted(), focusable(), make(), tabs(), TestTabsAppearance

### Community 126 - "TestTabsInteraction"
Cohesion: 0.22
Nodes (3): click(), TestTabsFocusRing, TestTabsInteraction

### Community 129 - "test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 131 - "test_paletteable.py"
Cohesion: 0.25
Nodes (3): palette_case(), make(), TestPaletteable

### Community 135 - "components/tables/table.py"
Cohesion: 0.09
Nodes (10): _DSBand, _DSHeader, _header_font(), _header_height(), _line_height(), _text_color(), _text_width(), _wrapped_height() (+2 more)

### Community 151 - "stories/navigation/sidebar.py"
Cohesion: 0.60
Nodes (3): _groups(), _selected(), _sidebar()

### Community 152 - "components/cards/stat_card.py"
Cohesion: 0.13
Nodes (3): DSContainerStyle, DSShadowConfig, DSShadows

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 982 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **79 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `test_paletteable.py`, `.palette`, `make`, `DSDialog`, `.__init__`, `components/tables/table.py`, `.__init__`, `.focus_ring`, `tokens/__init__.py`, `DSContainer`, `_DSCheckboxItem`, `DSStatusType`, `DSCheckbox`, `components/cards/stat_card.py`, `TestCheckbox`, `TestButton`, `_DSNavItemButton`, `DSTabs`, `DSDialogAction`, `test_table.py`, `pyqt6_qtcore`, `DSAreaInput`, `make`, `DSAvatar`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSNotice`, `DSLabel`, `make_notice`, `DSEmptyState`, `DSButtonWidth`, `make`, `make`, `DSDateInput`, `DSSidebar`, `DSTableColumn`, `DSSectionHeader`, `make_avatar`, `DSInputType`, `_DSSearchDelegate`, `DSBadgeSize`, `dataclasses`, `SnapshotHost`, `TestStatusType`, `_DSInputFrame`, `.dark_brand`, `_DSSlot`, `test_tabs.py`, `.from_accent`?**
  _High betweenness centrality (0.133) - this node is a cross-community bridge._
- **Are the 49 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 49 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_snapshot_coverage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11052631578947368 - nodes in this community are weakly interconnected._
- **Why does `DSSelectorBase` connect `DSSelectorBase` to `DSTabs`, `DSOption`, `make`, `pyqt6_qtcore`, `components/__init__.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `qss_color()` (e.g. with `.test_background_uses_tint()` and `.test_dot_and_text_use_on_tint()`) actually correct?**
  _`qss_color()` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._