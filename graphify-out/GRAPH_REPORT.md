# Graph Report - MC-DesignSystem  (2026-12-12)

## Corpus Check
- 204 files · ~55,900 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .ttf 1, .typed 1)

## Summary
- 2859 nodes · 5985 edges · 150 communities (80 shown, 70 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 441 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bfd2b91e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- DSInputBase
- DSStory
- publish
- test_cell_kind.py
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
- DSCheckbox
- components/dialogs/dialog.py
- DSIcon
- DSStatCard
- DSSelectInput
- stories/inputs/text_input.py
- DSPalette
- DSTable
- TestSelectInputSearch
- DSImage
- TestCheckbox
- pyqt6_qtcore
- TestSelectable
- TestButton
- _DSNavItemButton
- test_scroll_bar.py
- DSTabs
- DSOption
- _DSTableView
- DSDialogAction
- test_table.py
- DSTextInput
- DSSelectable
- bump
- test_select_input.py
- components/inputs/select_input.py
- components/tables/table.py
- DSButton
- DSAreaInput
- make
- DSAvatarProfile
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
- pyqt6_qtgui
- snapshot_report.py
- make
- TestInputMask
- SnapshotReport
- code-standardize.yml
- DSBlinkAnimation
- DSStatusBar
- DSSegmented
- DSEmptyState
- masks/types.py
- load_fonts
- TestDSDialogHeader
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
- DSStatusType
- DSSectionHeader
- .from_icon
- DSImageLabel
- TestInputGroupAlignment
- DSInputMask
- make_avatar
- DSAvatar
- select_story_ids
- TestBlinkAnimation
- test_sidebar.py
- _search.py
- SignalRecorderMock
- TestSegmentedKeyboard
- DSBadgeSize
- _palette.py
- helpers/__init__.py
- SnapshotHost
- test_tabs.py
- TestStatusType
- make_empty
- MethodSpy
- test_dialog.py
- _DSInputFrame
- _DSDateEdit
- TestIcon
- make
- stories/tables/table.py
- .dark_brand
- _DSSlot
- DSLoadingHandler
- test_segmented.py
- test_input_validator.py
- stories/buttons/button.py
- components/__init__.py
- components/navigation/sidebar.py
- TestInputGroupSubmit
- _DSCombo
- .__init__
- TestSidebarHeader
- TestLabelStyle
- TestTypographyToken
- test_types.py
- TestSidebarSelection
- test_paletteable.py
- on_modal
- test_maskable.py
- TestSelectableOnWidgets
- _DSBand
- test_palette_role.py
- DSDigitSpec
- test_icon_size.py
- DSButtonState
- TestImageCache
- with_alpha
- build
- TestSidebarItems
- test_blink_animation.py
- DSShadowConfig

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
- `build()` --calls--> `DSBadge`  [INFERRED]
  tests/components/badges/test_badge.py → src/mc_designsystem/components/badges/badge.py
- `build()` --calls--> `DSButton`  [INFERRED]
  tests/components/buttons/test_button.py → src/mc_designsystem/components/buttons/button.py
- `build()` --calls--> `DSEmptyState`  [INFERRED]
  tests/components/feedback/test_empty_state.py → src/mc_designsystem/components/feedback/empty_state.py
- `build()` --calls--> `DSSelectInput`  [INFERRED]
  tests/components/inputs/test_select_input.py → src/mc_designsystem/components/inputs/select_input.py
- `build()` --calls--> `DSTextInput`  [INFERRED]
  tests/components/inputs/test_text_input.py → src/mc_designsystem/components/inputs/text_input.py

## Import Cycles
- None detected.

## Communities (150 total, 70 thin omitted)

### Community 1 - "DSStory"
Cohesion: 0.12
Nodes (4): _public_widgets(), TestSnapshotCoverage, component_slug(), DSStory

### Community 2 - "publish"
Cohesion: 0.06
Nodes (34): release-type, jobs, publish, release, name, on, push, workflow_dispatch (+26 more)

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
Nodes (6): click(), keys(), make(), TestSegmentedMultiple, TestSegmentedRequiredSelection, TestSegmentedSelection

### Community 8 - "DSDialog"
Cohesion: 0.10
Nodes (7): DSDialog, DSDialogModel, _confirm(), _form(), _form_error(), _notice(), _submit()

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
Cohesion: 0.06
Nodes (9): DSFontFamily, DSFontFamilyToken, DSLayoutTokens, DSPaletteRole, DSShadows, DSLabelStyle, DSTextStyle, DSTypographyToken (+1 more)

### Community 19 - "DSContainer"
Cohesion: 0.08
Nodes (4): DSContainer, DSContainerStyle, TestContainer, _container()

### Community 20 - "DSCheckbox"
Cohesion: 0.07
Nodes (5): DSCheckbox, _DSCheckboxItem, _checkbox(), _disabled(), _horizontal()

### Community 21 - "components/dialogs/dialog.py"
Cohesion: 0.09
Nodes (3): DSDialogActionRole, DSImageable, DSIconSize

### Community 22 - "DSIcon"
Cohesion: 0.07
Nodes (8): _status_icon(), DSIconLabel, glyph(), icon_font(), paint_icon(), paint_drop_icon(), DSIcon, TestIconLabel

### Community 24 - "DSSelectInput"
Cohesion: 0.08
Nodes (4): DSSelectInput, _disabled(), _error(), _select()

### Community 25 - "stories/inputs/text_input.py"
Cohesion: 0.13
Nodes (6): _focus_editor(), _hover_month(), _hover_last(), focus(), hover(), DSPendingStory

### Community 26 - "DSPalette"
Cohesion: 0.07
Nodes (9): _calendar_qss(), DSPaletteable, _view_qss(), ds_scrollbar_style(), _orientation_style(), qss_color(), DSPalette, TestScrollBarInComponents (+1 more)

### Community 27 - "DSTable"
Cohesion: 0.08
Nodes (5): _check_mode(), DSTable, _pad_left(), _row_height(), big_table()

### Community 28 - "TestSelectInputSearch"
Cohesion: 0.10
Nodes (4): activate_first(), focus_out(), TestSelectInputSearch, type_text()

### Community 29 - "DSImage"
Cohesion: 0.07
Nodes (3): _DSIconSpec, DSImage, _DSImageConfig

### Community 30 - "TestCheckbox"
Cohesion: 0.11
Nodes (3): box_point(), label_point(), TestCheckbox

### Community 31 - "pyqt6_qtcore"
Cohesion: 0.12
Nodes (3): _story(), _header(), DSStoryState

### Community 33 - "TestButton"
Cohesion: 0.15
Nodes (3): make(), build(), TestButton

### Community 35 - "test_scroll_bar.py"
Cohesion: 0.13
Nodes (5): DSScrollBar, send_enter(), send_leave(), TestScrollBarHover, TestScrollBarSetup

### Community 37 - "DSOption"
Cohesion: 0.10
Nodes (3): DSOption, TestSelectInputOptions, TestOption

### Community 39 - "DSDialogAction"
Cohesion: 0.13
Nodes (3): DSDialogAction, make_dialog(), TestDSDialogContentAndActions

### Community 40 - "test_table.py"
Cohesion: 0.08
Nodes (12): columns(), make(), build(), rows(), table(), TestTableColumns, TestTableContent, TestTableDecoration (+4 more)

### Community 41 - "DSTextInput"
Cohesion: 0.07
Nodes (13): DSTextInput, cursor(), key(), make(), build(), paste(), TestMaskHandler, type_() (+5 more)

### Community 43 - "bump"
Cohesion: 0.10
Nodes (20): default, description, options, type, permissions, secrets, uses, with (+12 more)

### Community 44 - "test_select_input.py"
Cohesion: 0.17
Nodes (9): emitted(), make(), build(), picked(), search_host(), searching(), select(), shown() (+1 more)

### Community 45 - "components/inputs/select_input.py"
Cohesion: 0.08
Nodes (3): _check_mode(), DSSizeMode, ds_scrollbar_setup()

### Community 46 - "components/tables/table.py"
Cohesion: 0.09
Nodes (14): _as_badge(), _band_style(), _cell_text(), _DSRowDelegate, _header_font(), _header_height(), _line_height(), _text_width() (+6 more)

### Community 47 - "DSButton"
Cohesion: 0.08
Nodes (3): _blank_icon(), DSButton, _with_trailing_space()

### Community 48 - "DSAreaInput"
Cohesion: 0.07
Nodes (10): _DSAreaEdit, DSAreaInput, field_height(), host(), make(), build(), TestAreaInput, _area() (+2 more)

### Community 49 - "make"
Cohesion: 0.06
Nodes (7): make(), build(), TestBadge, make_notice(), TestNotice, TestPaletteDefaults, TestPaletteFromAccent

### Community 52 - "make"
Cohesion: 0.18
Nodes (4): foreground(), make(), build(), TestInputBase

### Community 53 - "accept"
Cohesion: 0.11
Nodes (17): if, permissions, secrets, uses, types, jobs, accept, name (+9 more)

### Community 54 - "DSCircle"
Cohesion: 0.12
Nodes (4): DSCircle, TestDSCircle, _dot(), _with_content()

### Community 56 - "LoadingHandlerSpy"
Cohesion: 0.17
Nodes (3): TestLoadingHandler, LoadingHandlerMock, LoadingHandlerSpy

### Community 57 - "DSNotice"
Cohesion: 0.14
Nodes (3): DSNotice, build(), _notice()

### Community 59 - ".from_pixmap"
Cohesion: 0.13
Nodes (3): load(), TestImageSized, TestImageSources

### Community 60 - "test_input_group.py"
Cohesion: 0.15
Nodes (7): group(), make_group(), build(), parts(), submit_group(), TestInputGroupButtonWidth, TestInputGroupLayout

### Community 62 - "pyqt6_qtgui"
Cohesion: 0.06
Nodes (8): png_path(), search(), source(), TestImageTinted, ink(), TestColorSources, TestQssColor, TestTextStyle

### Community 63 - "snapshot_report.py"
Cohesion: 0.17
Nodes (4): snapshot_report(), repo(), report(), highlight_diff()

### Community 64 - "make"
Cohesion: 0.22
Nodes (4): make(), build(), TestTextInput, typed()

### Community 66 - "SnapshotReport"
Cohesion: 0.14
Nodes (5): pytest_configure(), _png(), TestSnapshotReport, _relative(), SnapshotReport

### Community 67 - "code-standardize.yml"
Cohesion: 0.12
Nodes (15): jobs, standardize, name, on, push, workflow_dispatch, permissions, contents (+7 more)

### Community 71 - "DSEmptyState"
Cohesion: 0.15
Nodes (3): DSEmptyState, _style_for(), _empty_state()

### Community 72 - "masks/types.py"
Cohesion: 0.12
Nodes (4): DSCurrencySpec, _format_currency(), only_digits(), TestOnlyDigits

### Community 73 - "load_fonts"
Cohesion: 0.10
Nodes (7): read_asset(), load_fonts(), _fonts(), ReadAssetSpy, TestReadAsset, TestFontFamily, TestLoadFonts

### Community 77 - "make"
Cohesion: 0.24
Nodes (3): make(), build(), TestLabel

### Community 78 - "snapshot.py"
Cohesion: 0.15
Nodes (6): pytest_collection_modifyitems(), TestSnapshots, baseline_path(), font_report(), main(), missing_ids()

### Community 79 - "snapshot"
Cohesion: 0.14
Nodes (13): jobs, snapshot, name, on, pull_request, permissions, contents, issues (+5 more)

### Community 81 - "DSDateInput"
Cohesion: 0.27
Nodes (5): DSDateInput, build(), _date_input(), _disabled(), _error()

### Community 82 - "DSSidebar"
Cohesion: 0.11
Nodes (3): DSSidebar, _selected(), _sidebar()

### Community 84 - "test_selectable.py"
Cohesion: 0.19
Nodes (4): host(), loaded(), widget(), SelectableHostMock

### Community 87 - ".from_icon"
Cohesion: 0.19
Nodes (3): TestImageBuild, TestImageResolved, build()

### Community 89 - "TestInputGroupAlignment"
Cohesion: 0.48
Nodes (3): field_box_top(), TestInputGroupAlignment, top_of()

### Community 91 - "make_avatar"
Cohesion: 0.17
Nodes (5): initials_from_name(), make_avatar(), build(), TestAvatar, TestInitialsFromName

### Community 95 - "test_sidebar.py"
Cohesion: 0.21
Nodes (8): DSNavGroup, items(), selected(), sidebar(), TestSidebarGroups, TestSidebarPalette, with_header(), _groups()

### Community 97 - "SignalRecorderMock"
Cohesion: 0.27
Nodes (4): boxes(), emitted(), group(), SignalRecorderMock

### Community 100 - "_palette.py"
Cohesion: 0.13
Nodes (3): DSColorTokens, _DSPalette, DSIconStyle

### Community 103 - "test_tabs.py"
Cohesion: 0.09
Nodes (11): click(), emitted(), focusable(), make(), build(), opts(), tabs(), TestTabsAppearance (+3 more)

### Community 105 - "make_empty"
Cohesion: 0.27
Nodes (3): make_empty(), build(), TestEmptyState

### Community 106 - "MethodSpy"
Cohesion: 0.18
Nodes (3): image_widget(), TestImageable, MethodSpy

### Community 107 - "test_dialog.py"
Cohesion: 0.15
Nodes (5): build(), form_with(), TestDSDialogActionPalette, TestDSDialogTestSupport, TestDSDialogWidth

### Community 111 - "make"
Cohesion: 0.23
Nodes (3): make(), build(), TestStatusBar

### Community 112 - "stories/tables/table.py"
Cohesion: 0.43
Nodes (5): _column_highlight(), _columns(), _hover_second_row(), _row_highlight(), _table()

### Community 116 - "test_segmented.py"
Cohesion: 0.14
Nodes (4): TestSegmentedIndicator, TestSegmentedLayout, TestTabsAnimation, is_running()

### Community 120 - "components/navigation/sidebar.py"
Cohesion: 0.21
Nodes (3): _make_divider(), _style_divider(), DSNavItem

### Community 129 - "test_types.py"
Cohesion: 0.22
Nodes (3): TestDSDialogAction, TestDSDialogActionRole, TestDSDialogModel

### Community 131 - "test_paletteable.py"
Cohesion: 0.25
Nodes (3): palette_case(), make(), TestPaletteable

### Community 132 - "on_modal"
Cohesion: 0.20
Nodes (3): TestDSDialogConfirm, TestDSDialogMessage, on_modal()

### Community 135 - "_DSBand"
Cohesion: 0.14
Nodes (3): _DSBand, _DSHeader, _text_color()

### Community 143 - "with_alpha"
Cohesion: 0.11
Nodes (4): with_alpha(), _token(), TestWithAlpha, TestPaletteDerived

### Community 149 - "test_blink_animation.py"
Cohesion: 0.47
Nodes (3): alphas(), blink(), target()

## Knowledge Gaps
- **1 isolated node(s):** `mc-designsystem`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 981 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **70 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DSPalette` connect `DSPalette` to `DSInputBase`, `test_paletteable.py`, `_DSBand`, `DSDialog`, `.__init__`, `test_palette_role.py`, `with_alpha`, `tokens/__init__.py`, `DSContainer`, `DSCheckbox`, `components/dialogs/dialog.py`, `DSIcon`, `DSTable`, `TestCheckbox`, `_DSNavItemButton`, `DSTabs`, `DSDialogAction`, `test_table.py`, `DSTextInput`, `components/inputs/select_input.py`, `components/tables/table.py`, `make`, `DSAvatarProfile`, `DSBadge`, `make`, `DSCircle`, `DSInputGroup`, `DSNotice`, `DSLabel`, `DSSegmented`, `DSEmptyState`, `DSButtonWidth`, `make`, `DSDateInput`, `DSSidebar`, `DSStatusType`, `DSSectionHeader`, `make_avatar`, `DSAvatar`, `_search.py`, `DSBadgeSize`, `_palette.py`, `helpers/__init__.py`, `SnapshotHost`, `test_tabs.py`, `TestStatusType`, `_DSInputFrame`, `.dark_brand`, `_DSSlot`, `components/navigation/sidebar.py`, `.__init__`?**
  _High betweenness centrality (0.127) - this node is a cross-community bridge._
- **Are the 49 inferred relationships involving `DSPalette` (e.g. with `DSStatusType` and `.test_palette_default_set_and_reset()`) actually correct?**
  _`DSPalette` has 49 INFERRED edges - model-reasoned connections that need verification._
- **What connects `mc-designsystem` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DSStory` be split into smaller, more focused modules?**
  _Cohesion score 0.12380952380952381 - nodes in this community are weakly interconnected._
- **Why does `DSSidebar` connect `DSSidebar` to `TestSidebarSelection`, `test_paletteable.py`, `.dark_brand`, `TestSidebarItems`, `components/__init__.py`, `components/navigation/sidebar.py`, `DSPalette`, `TestSidebarHeader`, `test_sidebar.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `qss_color()` (e.g. with `.test_background_uses_tint()` and `.test_dot_and_text_use_on_tint()`) actually correct?**
  _`qss_color()` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._