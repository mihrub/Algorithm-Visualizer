---
name: AlgoBench
description: A traced algorithm visualizer worked on engineering graph paper and marked in the examiner's red pen.
colors:
  paper: "#edf3e8"
  sheet: "#f7f9f4"
  surface: "#ffffff"
  grid: "#d6e3cf"
  grid-major: "#b9cfae"
  ink: "#18214d"
  ink-2: "#3b4572"
  pencil: "#5c665f"
  pencil-soft: "#9aa49c"
  rule: "#d2dccb"
  rule-strong: "#18214d"
  red: "#c4122f"
  red-wash: "#fbe7ea"
  hl: "#f6e05a"
  hl-ink: "#18214d"
  ok: "#157647"
  ok-wash: "#e1f1e7"
  blue: "#2350c8"
  blue-wash: "#e5ebfa"
  orange: "#a84d0c"
  orange-wash: "#fbeadb"
  magenta: "#a3246f"
  teal: "#0b6f7a"
  focus: "#2350c8"
  code-bg: "#ffffff"
  overlay: "rgba(24, 33, 77, 0.38)"
  dark-paper: "#111938"
  dark-sheet: "#151e42"
  dark-surface: "#1b2550"
  dark-grid: "#1f2a58"
  dark-grid-major: "#2b3870"
  dark-ink: "#e9edf9"
  dark-ink-2: "#bcc4e2"
  dark-pencil: "#8f99bf"
  dark-pencil-soft: "#5a6596"
  dark-rule: "#2a3567"
  dark-rule-strong: "#c9d0ec"
  dark-red: "#ff6f73"
  dark-red-wash: "rgba(255, 111, 115, 0.16)"
  dark-hl: "#6b5f1c"
  dark-hl-ink: "#fff6c4"
  dark-ok: "#63d698"
  dark-ok-wash: "rgba(99, 214, 152, 0.14)"
  dark-blue: "#93abff"
  dark-blue-wash: "rgba(147, 171, 255, 0.16)"
  dark-orange: "#ffb070"
  dark-orange-wash: "rgba(255, 176, 112, 0.15)"
  dark-magenta: "#f58ac7"
  dark-teal: "#5ccfdb"
  dark-focus: "#93abff"
  dark-code-bg: "#182148"
  dark-overlay: "rgba(5, 8, 22, 0.6)"
  landing-muted: "#464e48"
  landing-inverse-surface: "#242e58"
  landing-inverse-muted: "#a7b0c9"
  landing-inverse-accent: "#ff8a8d"
typography:
  display:
    fontFamily: "Atkinson Hyperlegible Next, system-ui, sans-serif"
    fontSize: "calc(0.84 * clamp(40px, 3.048vw + 28.11px, 72px))"
    fontWeight: 700
    lineHeight: 1.04
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "Atkinson Hyperlegible Next, ui-sans-serif, system-ui, sans-serif"
    fontSize: "28px"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Atkinson Hyperlegible Next, ui-sans-serif, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 800
  body:
    fontFamily: "Atkinson Hyperlegible Next, ui-sans-serif, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.45
  control:
    fontFamily: "Atkinson Hyperlegible Next, ui-sans-serif, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1
  label:
    fontFamily: "Atkinson Hyperlegible Next, ui-sans-serif, system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 700
    letterSpacing: "0.07em"
  value:
    fontFamily: "Atkinson Hyperlegible Mono, ui-monospace, Cascadia Mono, monospace"
    fontSize: "13px"
    fontWeight: 700
    fontFeature: '"tnum" 1, "zero" 1'
  code:
    fontFamily: "Atkinson Hyperlegible Mono, ui-monospace, monospace"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: "24px"
    fontFeature: '"tnum" 1, "zero" 1'
rounded:
  none: "0px"
  sm: "4px"
  plate: "5px"
  md: "6px"
  lg: "8px"
  full: "9999px"
spacing:
  hair: "4px"
  tight: "6px"
  sm: "8px"
  snug: "10px"
  md: "12px"
  lg: "16px"
  square: "20px"
  xl: "24px"
  major: "100px"
components:
  button:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.control}"
    rounded: "{rounded.md}"
    padding: "0 12px"
    height: "34px"
  button-on:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.surface}"
  button-icon:
    rounded: "{rounded.md}"
    size: "34px"
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.surface}"
    typography: "{typography.control}"
    rounded: "{rounded.md}"
    padding: "0 12px"
    height: "34px"
  button-primary-hover:
    backgroundColor: "{colors.ink-2}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
  button-ghost-hover:
    backgroundColor: "{colors.surface}"
  button-play:
    backgroundColor: "{colors.red}"
    textColor: "{colors.surface}"
    rounded: "{rounded.full}"
    size: "44px"
  segment:
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "0 0.85rem"
    height: "31px"
  segment-selected:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.surface}"
  field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "0 0.7rem"
    height: "36px"
  kbd:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.plate}"
    padding: "0 0.35rem"
    height: "24px"
  plate:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.value}"
    rounded: "{rounded.plate}"
    padding: "0 0.55rem"
    height: "28px"
  cell:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    size: "60px"
  cell-compare:
    backgroundColor: "{colors.hl}"
    textColor: "{colors.hl-ink}"
  cell-write:
    backgroundColor: "{colors.red-wash}"
    textColor: "{colors.red}"
  cell-done:
    backgroundColor: "{colors.ok-wash}"
    textColor: "{colors.ok}"
  cell-key:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.surface}"
  cell-left:
    backgroundColor: "{colors.blue-wash}"
    textColor: "{colors.ink}"
  cell-right:
    backgroundColor: "{colors.orange-wash}"
    textColor: "{colors.ink}"
  cell-dim:
    backgroundColor: "transparent"
    textColor: "{colors.pencil}"
  tab:
    textColor: "{colors.pencil}"
    padding: "12px 12px 10px"
  tab-selected:
    textColor: "{colors.ink}"
  dialog:
    backgroundColor: "{colors.sheet}"
    rounded: "{rounded.lg}"
  top-bar:
    backgroundColor: "{colors.sheet}"
    height: "56px"
  rail:
    backgroundColor: "{colors.sheet}"
    width: "284px"
  side-panel:
    backgroundColor: "{colors.surface}"
    width: "440px"
  transport:
    backgroundColor: "{colors.sheet}"
  step-caption:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    height: "60px"
    padding: "8px 20px"
---

# Design System: AlgoBench

## Overview

**Creative North Star: "The Exam Booklet"**

Every trace is worked out on engineering graph paper and marked by the examiner's red pen as it runs. The stage is a pale green engineering pad ruled in 20px squares with a heavier line every 100px; the data structure sits on it as square ink boxes at whole-square scale. Text and borders are blue-black ballpoint, anything settled or out of range drops to pencil grey, a yellow highlighter wash marks what is being compared, and ink green marks what is resolved. One colour is held back: grader's red, which rings the live cell by hand, underlines the live code line and stands for the playhead. On every step the ring is drawn on again with one short stroke.

The workbench is dense and operational. It is built for a student stepping through a trace on a laptop and for an instructor projecting it to the back of a lecture hall. The furniture never moves: every algorithm opens to the same header, step caption, stage and transport in the same places, so the eye goes straight to what changed. Numbers carry the content, so every value, index and count is set in one monospace with tabular figures and aligned right in its column. Both themes are first-class. Light is the paper pad for projectors; dark is ink-blue paper with a pale grid and a coral pen for night study; light is the default, and dark is a choice the theme button remembers.

The system refuses the category default it replaced: the dark IDE workbench with a neon accent and glowing cards. There are no shadows and no glass; depth comes from paper tones and ruled ink lines.

**Key Characteristics:**
- Graph paper (20px minor, 100px major) on the stage only; plain sheet everywhere else.
- Blue-black ink for text and rules, pencil grey for settled state, red only for the live mark.
- Square ink cells with 2px borders; controls rounded to 6px; no shadows.
- Atkinson Hyperlegible Next for words, Atkinson Hyperlegible Mono with tabular figures for every value.
- The hand-drawn red-pen ring, redrawn on every step, is the signature.
- Light and dark share every token name; components never hardcode a hex.

## Colors

A stationery set: green-tinted paper, blue-black ballpoint, pencil, one highlighter, a few coloured markers and a single red pen. Every colour is a CSS custom property on `:root`, redefined under `[data-theme="dark"]` in `frontend/src/index.css` and exposed to Tailwind as `bg-surface`, `text-ink`, `border-rule` and so on. Dark values carry the `dark-` prefix in the frontmatter.

### Primary
- **Grader's Red** (#c4122f; dark, Coral Pen #ff6f73): the examiner's pen. It rings the live cell or node, underlines the live code line and colours its line number, draws the playhead and the write ticks on the scrubber, fills the play button, underlines the open panel tab, rings the current algorithm's number in the rail, labels the live pointer and colours the live edge. It also marks what is wrong: a wrong quiz answer, a rejected custom input.
- **Red-Pen Wash** (#fbe7ea; dark rgba(255, 111, 115, 0.16)): the ground under a value written this step, the live code line's band, a wrong quiz answer, a changed row in the Variables table.

### Secondary
- **Highlighter Yellow** (#f6e05a; dark, Olive Highlighter #6b5f1c) with **Ink on Highlighter** (#18214d; dark #fff6c4): a wash, never a text colour. Compared cells, the neighbour node, the heap's largest-so-far, text and editor selection, and the offline warning strip.

### Tertiary
Markers for structure, applied as a wash with a matching border:
- **Ink Green** (#157647, wash #e1f1e7): resolved, sorted, visited, on the hull, in the tree, a correct answer, the winning figure in Compare.
- **Second-Marker Blue** (#2350c8, wash #e5ebfa): the left half of a divide, the frontier (stack or queue), the line under test, the theoretical curve on the complexity chart, code keywords, inline text links. **Focus Blue** (#2350c8; dark #93abff) is the 2px focus outline.
- **Third-Marker Orange** (#a84d0c, wash #fbeadb): the right half of a divide; numbers in code.
- **Colouring Magenta** (#a3246f) and **Colouring Teal** (#0b6f7a): extra markers for graph colouring, where blue, green, orange, magenta and teal cycle; magenta also tints types in code.

### Neutral
- **Engineering-Pad Green** (#edf3e8; dark, Ink-Blue Paper #111938): the stage ground under the grid, and the landing page ground.
- **Minor Grid Rule** (#d6e3cf) and **Major Grid Rule** (#b9cfae): the 20px and 100px rules of the graph paper.
- **Booklet Sheet** (#f7f9f4): the shell: body, top bar, rail, algorithm header, transport, dialogs.
- **Answer-Box White** (#ffffff): cells, buttons, fields, plates, the step caption, the side panel. **Code Page** (#ffffff; dark #182148) is the editor ground.
- **Blue-Black Ballpoint** (#18214d; dark #e9edf9): primary text, cell borders, the primary button, selected segments.
- **Faded Ballpoint** (#3b4572): secondary text, narratives, pointer labels, button hover borders.
- **Pencil Grey** (#5c665f): muted text, labels, indices, placeholders, settled state.
- **Soft Pencil** (#9aa49c): dashed out-of-range outlines, untraversed edges, scrollbars.
- **Hairline Rule** (#d2dccb): 1.5px dividers and resting control borders. **Ruled Ink Line** (#18214d; dark #c9d0ec): 2px structural seams.
- **Ink Scrim** (rgba(24, 33, 77, 0.38); dark rgba(5, 8, 22, 0.6)): behind dialogs and the mobile drawer.

### Named Rules
**The One Red Pen Rule.** Red answers "where are we" or "what is wrong", nothing else. It marks the live step, the current position (playhead, open tab, current algorithm, the play button that advances it) and errors. It never decorates, never colours a category, never appears on hover.

**The Wash-and-Border Rule.** A state colour goes on as a pale wash with a full-strength border, and the value inside stays legible. Full-strength fills are rare: ink for a key cell and for selected controls, red for the play button and the playhead.

**The Shared Names Rule.** Light and dark are the same token names with different values, so a component written against the variables works in both and a hardcoded hex is a bug. The one exception: Monaco cannot read CSS variables, so the `booklet-light` and `booklet-dark` editor themes in `CodeView.tsx` carry hex copies that must change together with `index.css`.

## Typography

**Display Font:** Atkinson Hyperlegible Next (with ui-sans-serif, system-ui)
**Body Font:** Atkinson Hyperlegible Next (with ui-sans-serif, system-ui)
**Label/Mono Font:** Atkinson Hyperlegible Mono (with ui-monospace, Cascadia Mono)

Both are self-hosted variable fonts (weights 200 to 800) in `frontend/public/fonts`, split into latin and latin-ext subsets, `font-display: swap`, preloaded by both HTML entries.

**Character:** A pairing drawn for low-vision legibility, which is what a washed-out projector needs: open apertures, an unmistakable 0 and O, 1 and l. The sans carries the words in heavy, slightly tightened headings; the mono carries every number so columns line up.

### Hierarchy
- **Display** (700, calc(0.84 × clamp(40px, 3.048vw + 28.11px, 72px)), 1.04, −0.025em): the landing page hero only. The 0.84 factor compensates for Atkinson setting wider than the kit's default face.
- **Headline** (800, 28px, 24px below 640px, line-height 1, −0.02em): the algorithm's name in its header, preceded by its question index in mono at 0.6em in pencil ("4.2 Merge Sort").
- **Title** (800, 18px): dialog titles and the wordmark (the wordmark at −0.01em, 24px in its large size).
- **Body** (400, 15px, 1.45): base text. Panel prose runs 14 to 15px with lines capped at 60 to 70ch.
- **Control** (600, 14px, line-height 1): buttons. Segmented buttons are 700; panel tabs and rail rows are 14.5px.
- **Label** (700, 12px, 0.07em, uppercase, pencil): the heading of a panel section (Input, Variables, Call stack, How it works, Measured vs., Question 3). Rail categories use the same shape at 13px, 0.06em, in ink.
- **Value** (mono, 600 to 700, 12 to 15px, tabular-nums slashed-zero): plates at 13px/600, pointer labels at 12px/700, caption counts at 13px, the step counter at 15px/700, indices at 12px/400 in pencil. Inside a cell the mono scales with the cell, 40% of its size for short values.
- **Code** (mono 400, 14px on a 24px line): the Monaco editor.

### Named Rules
**The One Mono Rule.** Every value, index, count, complexity, pointer label, line number and key cap is set in Atkinson Hyperlegible Mono with tabular, slashed-zero figures. Words stay in the sans. A number inside a sans sentence still switches to mono ("2/2 chosen", "14 / 58").

**The Right-Hand Count Rule.** In every two-column readout (variables, complexity table, rail, compare metrics) the name sits left and the value aligns right, so a changing digit never shifts the column.

## Layout

The workbench is a full-height app frame (100dvh) with no page scroll on desktop.

- **Top bar:** 56px, sheet, 2px ruled ink below. Rail toggle, wordmark, the Visualize / Compare segmented control, Custom input, Cheat sheet, shortcuts, theme.
- **Rail:** 284px from 1024px up, toggled with B. Below 1024px it becomes a drawer, min(320px, 86vw), over the ink scrim.
- **Centre column:** the algorithm header (index and headline, then one quiet line: category · complexity), the step caption, the graph-paper stage (flexes; at least 260px on desktop, 380px stacked), the transport bar.
- **Side panel:** 440px by default, resizable from 340 to 780px by a 7px separator that also takes arrow keys. Tabs: Code, Variables, Notes, Complexity, Quiz. Below 1024px it stacks under the centre column, at least 560px tall.
- **Compare mode:** two stages side by side (stacked below 768px), each with a compact header tagged A or B, one shared transport, and a metrics table under the transport that holds the running counts, so each stage caption leaves them out.

Spacing follows Tailwind's 4px steps; the reused set is 4, 6, 8, 10, 12, 16, 20 and 24px. Panels pad 16px, shell rows pad 16 to 20px across and 8 to 12px down, readout rows 6px down. Breakpoints: 640px (Custom input and Cheat sheet buttons appear as icons, the speed label shows), 768px (shortcuts button, side-by-side compare), 1024px (the three-column desktop frame), 1280px (text labels on Custom input and Cheat sheet).

### Named Rules
**The Whole-Square Rule.** Everything on the stage sits on the grid. `GridSnap` centres the structure, then rounds its position to 20px squares. Array cells start at 60px with a 20px gap (three squares and one) and step down through 52/12, 44/8, 36/6, 30/4 and 28/3 only when the row would not fit; DP tables fit 44px down to 20px squares.

**The Fixed Furniture Rule.** Every algorithm gets the same furniture in the same place: header with index, headline and the category · complexity line, the step caption across the top of the stage, the legend along the stage's bottom-left edge, transport under the stage. A new renderer adds to the stage; it never moves the furniture.

**The Grid-on-Stage Rule.** Graph paper is the ground of the stage and nothing else. The shell (top bar, rail, header, caption, transport, panel, dialogs) is plain sheet or surface. On the landing page graph paper appears only inside pictures of the product.

## Elevation & Depth

Flat, layered paper. Depth comes from three paper tones (the paper stage, the sheet shell, white surface for anything read or pressed) and from ruled ink: 1px rules between table rows, 1.5px hairlines between panels, 2px ruled ink at structural seams (under the top bar, over the transport, around dialogs, above the stacked side panel). The only object that reads as raised is the key cap, whose bottom border thickens to 2.5px. There is no shadow vocabulary.

### Named Rules
**The Flat Paper Rule.** Nothing casts a shadow, glows or blurs. An element that needs separating gets a tone step or a rule; an element that floats (dialog, drawer) gets a 1.5 to 2px ink border. The build carries one drift, a soft shadow on the mobile drawer; it is not part of the system.

## Shapes

Ruled and square-ish. Data cells are square with no rounding and a 2px ink border; in tables neighbouring cells overlap by 2px so every rule is single, and Sudoku's 3×3 boxes take a 3px rule. Controls round to 6px (buttons, segmented control, fields, cards, quiz options); plates and key caps to 5px; small tags (A/B badges, edge-weight badges) to 4px; dialogs to 8px, top corners only when they rise as a bottom sheet on phones. Full circles are kept for the play button, graph and tree nodes (17px radius in graphs) and the pen ring; the scrubber track, playhead and tab underline are fully rounded bars.

Lines come in three weights: 1px between table and readout rows, 1.5px for hairlines between panels and for control borders, 2px for cells, nodes and seams. A live edge thickens to 3 to 3.25px; out-of-range outlines are dashed.

### Named Rules
**The One Hand-Drawn Line Rule.** Everything is ruled except the pen ring: a hand-drawn ellipse that overshoots its start (1.08 turns, tilted −7°, swelling slightly mid-stroke), generated by `ringPath()` in `frontend/src/player/viz/shared.ts`. It is the only hand-drawn curve, and it appears only where red is allowed: around the live element, the current algorithm's number, the legend key, the wordmark and the favicon.

## Components

### Buttons
Quiet paper keys; ink shows what is pressed.
- **Shape:** gently squared (6px), 34px tall, 1.5px border.
- **Default:** white surface, ink text, hairline border, 14px/600, 12px side padding, 6px icon gap. Icon-only buttons are 34px square with 16px Lucide icons.
- **Hover / Focus:** the border darkens to faded ballpoint over 150ms; a press nudges the button down 1px. Pressed toggles (`aria-pressed`) fill with ink and take surface-coloured text. Every control shows the 2px focus-blue outline at a 2px offset.
- **Primary:** ink fill, surface text, hover to faded ballpoint. The commit action in a dialog or panel: Run trace, Markdown, Next question.
- **Ghost:** transparent until hover, then surface with a hairline border. Chrome icons: rail toggle, close, copy.
- **Play (the primary action):** a 44px red circle with a filled play or pause glyph in surface colour; hover scales to 1.04, press to 0.95. The only red control.

### Chips (segmented control)
- **Style:** Visualize / Compare and the code language switch. A 1.5px ink frame with 6px corners, segments split by ink rules, 14px/700 labels.
- **State:** the selected segment fills with ink and takes surface text; unselected segments hover to surface.

### Cards / Containers
- **Corner Style:** 6px.
- **Background:** surface on the sheet, or surface over the graph paper.
- **Shadow Strategy:** none (see Elevation & Depth).
- **Border:** 1.5px hairline for passive containers (notes grid, quiz options); 1.5px ruled ink for the one that speaks (loading and empty states, the top frame of the call stack).
- **Internal Padding:** 8 to 12px for readouts, 16 to 20px for dialog bodies.

### Inputs / Fields
- **Style:** 36px, white surface, 1.5px hairline border, 6px corners, 14px text, pencil placeholder. The algorithm search insets a pencil search icon left and a `/` key cap right.
- **Focus:** no glow; the border turns ink.
- **Error / Disabled:** a JSON error in custom input turns the border and its helper line red. Disabled controls keep their shape and show a not-allowed cursor; the play button drops to 40% opacity.

### Key caps and plates
- **Key cap:** mono 12px/700 in a 24px white cap, 1.5px hairline border thickened to 2.5px at the bottom, 5px corners. Used wherever a shortcut is named.
- **Complexity line:** under the headline, after the category and a pencil middle dot: pencil sans keys (best, avg, worst, space; one "time" when the three cases agree) with mono 13px/600 ink values, no boxes. The 28px plate (5px corners, hairline border) remains for the landing page's mock header.

### Navigation
- **Rail:** numbered sections in caps (13px/700, 0.06em) with a mono count and a chevron. Only the section holding the current algorithm starts open (a search opens every match), so 211 entries read as a table of contents. Algorithms as rows (14.5px, faded ballpoint, names wrap rather than truncate) with the mono question index left; complexity lives in the header, not the rail. Hover lifts a row to surface. The current algorithm goes bold ink on surface, its index red and ringed by the pen, and scrolls into view; in Compare an ink A or B badge sits at the right.
- **Panel tabs:** 14.5px/600 labels (Code, Variables, Notes, Quiz); inactive in pencil, active in ink over a 3px red underline bar. Arrow keys move between tabs; C, V, E and Q jump to them from anywhere, and O (the old Complexity key) opens Notes. The letters live in the tooltip and the shortcuts list, not on the tab.
- **Header category:** the algorithm's section in 14px/600 pencil beside its name; it replaced the top-bar breadcrumb, which repeated the header.
- **Mobile:** the rail becomes a drawer behind a menu button; button labels collapse to icons below 1280px and secondary buttons hide below 640px.

### Dialogs
Sheet ground, 2px ruled ink border, 8px corners, a hairline under the title row and over the footer. They rise 8px into place over 200ms from scale 0.985 (never from 0) over the ink scrim, and become bottom sheets on phones. Esc closes; focus is trapped inside and returned to the opener.

### The stage and its cells (signature)
The stage is graph paper with the structure snapped to the grid. Cells are square ink boxes holding a mono 700 value:
- **Default:** white, 2px ink border, ink value.
- **Compared:** highlighter wash, ink value.
- **Written this step:** red wash, red border, red value.
- **Done / visited:** green wash, green border, green value.
- **Key** (pivot, mid, queen, set root): ink fill, surface value.
- **Left half / right half:** blue or orange wash and border.
- **Out of range:** transparent, dashed soft-pencil border, pencil value.
- **Muted** (empty, false, blocked): hairline border, pencil value.

State changes cross-fade over 180ms; when values move, cells slide on a spring (stiffness 520, damping 38). Above each cell a mono pointer label (low, mid, high, i, j, k, min) names its role, the live one in red; below it sits the index in pencil. Graph and tree nodes reuse the same state map on circles; edges are soft pencil until traversed, faded ballpoint once both ends are visited, green in the tree, red when live, with weights in small white 4px badges. A **step caption** runs across the top of the stage in a fixed 60px strip, so the drawing never jumps: one line saying what the step did (the view's own headline such as "Merging [4..4] and [5..5] into [4..5]", else the tracer's sentence, else the running line in the chosen language), and under it the view's facts (depth, sizes) in mono pencil with the running comparisons and writes on the right. Nothing floats over the drawing. A **legend** runs unboxed along the stage's bottom-left edge in 12px pencil and always leads with the ring.

### The red-pen mark (signature)
The one moving mark. On every step the live element is ringed by the hand-drawn pen ring (2.75px red stroke, round caps), drawn on rather than faded in: the stroke runs from dash offset 1 to 0 over 240ms on the ease-out-quint curve, and the ring remounts per step so it redraws. In the code panel the live line takes a red-wash band, a 2px red underline offset 5px under its text, and a bold red line number; when a step has no sentence of its own, the step caption shows that line in mono.

### Transport
A sheet bar under a 2px ruled ink seam: first and previous icon buttons, the red play button, next and last; then the exact scrubber, a 4px hairline track filling with ink, a 3px red playhead and a faded red tick above the track at each step that wrote a value; then the mono step counter ("14 / 58", total in pencil) and a mono speed select from 0.25× to 4×.

### Step caption
What the step did, on white across the top of the stage, in a fixed 60px strip so the drawing never jumps. Line one (15.5px/600 ink, one line, ellipsis) is the view's own headline when it has one ("Splitting [0..1] at mid 0"), else the tracer's sentence ("Visiting edge C to E (weight 3)"), else "Running" and the live line in the chosen language. Line two (13px mono pencil) holds the view's facts (depth, sizes, mode) on the left and the running comparisons and writes on the right, counts in bold ink. It replaced the ledger and the floating stage note; the changed variables (old value struck through in pencil, new value bold red) and the run's input with its Change input button now live in the Variables tab, and the live line in the code panel.

### Code view
Monaco, read-only, no minimap, no folding, Atkinson Hyperlegible Mono 14px on a 24px line. Syntax maps onto the markers: keywords blue and bold, types magenta, strings green, numbers orange, delimiters faded ballpoint, comments italic in an editor-local grey; selection is highlighter. A C++ / Python / Pseudocode segmented switch, the live line number in red mono and a ghost copy button sit above the editor. When a language is not line-mapped, a dashed soft-pencil note says so instead of marking a wrong line.

### Landing page (secondary surface)
The page at `/` is built with the taste-skill kit on this palette and type. Its `:root` maps the world onto the kit's tokens: ground is engineering-pad green, surface white, text ballpoint, accent and action grader's red (so its primary button is red), muted text Landing Muted (#464e48, darker than pencil for long reading), and an inverse band of ballpoint ground with paper text, Landing Inverse Surface (#242e58), Landing Inverse Muted (#a7b0c9) and Landing Inverse Accent (#ff8a8d). Its product pictures are drawn in the workbench's own vocabulary (cells, pen ring, code lines with the red underline, variable readouts on graph paper) as 6px pieces with 1.5px ink borders. The kit's own soft radius preset (8px buttons, 12px panels, 20px cards) is local to that page and is not the world's corner language. The page is compact: the hero holds the first screen, every later section is as tall as its content (the kit's one-screen rule is overridden on this page), the page has a single "Open the workbench", in the nav, visible on every screen (no hero button, phone action bar or closing button); the hero instead offers quick starts into the three traces it pictures, and no algorithm or claim is pictured twice (the hero shows a linked list, an AVL rotation and a grid search; the workbench section shows Merge Sort).

## Do's and Don'ts

### Do:
- **Do** reference the tokens (`var(--ink)`, `bg-surface`, `text-pencil`, `border-rule`) so every component works in both themes.
- **Do** ring the live element with `PenRing` or `SvgPenRing`, keyed to the step so the ring redraws, and lead every stage legend with the ring.
- **Do** set every number in Atkinson Hyperlegible Mono with tabular, slashed-zero figures, and align counts right.
- **Do** back every colour state with a second cue: a pointer label, a dashed outline, a struck-through previous value, a tick or a cross, a legend entry.
- **Do** snap stage content to the 20px grid and size cells in whole squares where they fit.
- **Do** use 1px rules between table rows, 1.5px hairlines between panels and around controls, and 2px ink for cells, nodes and structural seams.
- **Do** give every action both a visible control and a key, and name the key in the control's title or a key cap.
- **Do** move on the ease-out-quint curve (cubic-bezier(0.22, 1, 0.36, 1)): 150ms for controls, 180ms for cell states, 200ms for dialogs, 240ms for the pen; `prefers-reduced-motion` clamps all of it to 1ms.
- **Do** check the light theme at projector contrast and the dark theme at night; both ship.

### Don't:
- **Don't** use red for decoration, hover, category colour or emphasis; it marks the live step, the current position and errors only.
- **Don't** add shadows, glows, blur or glass; separate with a tone step or an ink rule.
- **Don't** let the dark theme become the dark IDE workbench with a neon accent and glowing cards; it is ink-blue paper with a pale grid and a coral pen.
- **Don't** round data cells or turn them into pills; cells are square ink boxes.
- **Don't** put graph paper behind the shell chrome; it is the stage's ground.
- **Don't** fade or scale the pen ring in; it is drawn on along its stroke.
- **Don't** set text in highlighter yellow; yellow is a wash under ink.
- **Don't** hardcode hex in workbench components; the Monaco themes are the one sanctioned copy.
- **Don't** grow dialogs from scale 0; they rise 8px from 0.985.
