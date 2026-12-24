"""Writes project/components/<Comp>/README.md and preview.html for the AIROV design system.
Markup and icons follow the platform prototype pages. Edit the components here, then run build.py."""
import shutil, pathlib, sys, textwrap

ROOT = pathlib.Path(__file__).resolve().parent / "source" / "components"

def icon(body, sw="2", fill=False, cls=""):
    c = f' class="{cls}"' if cls else ""
    if fill:
        return f'<svg{c} viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{body}</svg>'
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

COPY = icon('<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>')
EYE = icon('<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>')
PLAY = icon('<path d="M8 5.5v13a1 1 0 0 0 1.5.86l11-6.5a1 1 0 0 0 0-1.72l-11-6.5A1 1 0 0 0 8 5.5Z"/>', fill=True)
SUN = icon('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>')
MOON = icon('<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>')
CHEVRON = icon('<path d="m6 9 6 6 6-6"/>', cls="chevron")
LOGOUT = icon('<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/>')
INFO = icon('<path d="M12 16v-4M12 8h.01"/><circle cx="12" cy="12" r="10"/>')
TICK = icon('<path d="M20 6 9 17l-5-5"/>')
ALERT = icon('<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>')
CLOUD = icon('<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>')
TAG = icon('<path d="M12.586 2.586A2 2 0 0 0 11.172 2H4a2 2 0 0 0-2 2v7.172a2 2 0 0 0 .586 1.414l8.704 8.704a2.426 2.426 0 0 0 3.42 0l6.58-6.58a2.426 2.426 0 0 0 0-3.42z"/><circle cx="7.5" cy="7.5" r=".5" fill="currentColor"/>')
CLOCK = icon('<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>')
PAUSE_CIRCLE = icon('<circle cx="12" cy="12" r="10"/><path d="M10 15V9M14 15V9"/>')
TRIANGLE = icon('<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4M12 17h.01"/>')

# The previews use the icons the way platform's pages do: sized with utilities
def sized(svg, cls): return svg.replace("<svg ", f'<svg class="{cls}" ', 1)
COPY4, EYE4, SUN4, MOON4, LOGOUT4 = (sized(x, "size-4") for x in (COPY, EYE, SUN, MOON, LOGOUT))
PLAY5 = sized(PLAY, "size-5")
ALERT4 = sized(ALERT, "size-4 shrink-0")
CHEVRON_UI = CHEVRON.replace('class="chevron"', 'class="chevron size-4 shrink-0 text-ice/50 transition-transform"')

def page(group, height, title, body, script=""):
    s = f"<script>\n{textwrap.dedent(script).strip()}\n</script>\n" if script else ""
    return (f'<!-- @dsCard group="{group}" height={height} -->\n<!doctype html>\n<html lang="en">\n'
            f'<head><meta charset="utf-8"><title>{title} — preview</title></head>\n<body>\n'
            f'{textwrap.dedent(body).strip()}\n{s}</body>\n</html>\n')

C = {}

# ── Button ──────────────────────────────────────────────────────────────────
C["Button"] = (page("Actions", 196, "Button", f"""
<div class="ds-stage ds-col">
  <div class="ds-row">
    <button type="button" class="btn btn-primary btn-lg">{PLAY5}Start session</button>
    <button type="button" class="btn btn-primary">Go live</button>
    <button type="button" class="btn btn-secondary">Keep streaming</button>
    <button type="button" class="btn btn-ghost">Cancel</button>
    <button type="button" class="btn btn-danger">End session</button>
  </div>
  <div class="ds-row">
    <button type="button" class="btn btn-secondary btn-sm">Fit</button>
    <button type="button" class="btn btn-ghost btn-sm aria-pressed:bg-ice/10 aria-pressed:text-ice" aria-pressed="true">Live</button>
    <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy stream key" data-tip="Copy stream key">{COPY4}</button>
    <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Show stream key" data-tip="Show key">{EYE4}</button>
    <button type="button" class="btn btn-primary" disabled>Publish</button>
    <button type="button" class="btn btn-primary" disabled aria-busy="true">Entering…</button>
  </div>
</div>
"""), """# Button

Buttons start, confirm and cancel things; `.btn` plus one colour variant and, if needed, a size.

## When to use

- **`btn-primary`** (Sea Blue, white label): the one action the view is for. One per view: *Start session*, *Run*, *Register person*, a dialog's confirm. Buttons inside panels and cards are secondary, even when they repeat on every card (*Watch stream*).
- **`btn-secondary`**: the other choices beside it, and the safe choice in a confirmation ("Keep streaming").
- **`btn-ghost`**: quiet actions in toolbars, panels and value boxes (Copy, Show, Cancel).
- **`btn-danger`**: actions that stop or delete something ("End session"). Always behind a confirmation dialog.
- Sizes: default 40px (`size-control`); `btn-sm` 32px for dense toolbars; `btn-lg` 48px only for the main action of an empty state. `btn-icon` makes it square.

## Markup

```html
<button type="button" class="btn btn-primary btn-lg">
  <svg class="size-5" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">…</svg>
  Start session
</button>
<button type="button" class="btn btn-secondary">Keep streaming</button>
<button type="button" class="btn btn-danger">End session</button>

<!-- Icon only: aria-label and a tooltip with the same words -->
<button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy stream key" data-tip="Copy stream key">
  <svg class="size-4" …>…</svg>
</button>
```

## The consumer provides

A verb-first label in sentence case, an optional 16px icon (20px in `btn-lg`) before it, and `type="button"` unless it submits a form. Icon-only buttons need `aria-label` and `data-tip`. Toggle-style ghost buttons use `aria-pressed`; add `aria-pressed:bg-ice/10 aria-pressed:text-ice` for the pressed look, as AIROV does.

## States

Hover raises the fill one step; primary goes to `#0A78F2`, pressed `#0560C9`. Keyboard focus: 2px `color-electric` outline, 2px offset. Disabled: 50% opacity, not-allowed cursor, no tooltip.

A **primary button you can't use yet turns neutral** (`color-ice` 7% fill, 50% label, full opacity), so it stops being the loudest thing on the page and the eye goes to what can be done. A **busy** primary (`aria-busy="true"` with `disabled`, as the login's *Entering…*) keeps its colour at 80% opacity: it is working, not unavailable.

```html
<button type="submit" class="btn btn-primary" disabled aria-busy="true">Entering…</button>
```

## Don't

- Don't put two primary buttons in one view, or a primary button inside a dialog that destroys something (use `btn-danger`).
- Don't use `btn-danger` as a red "primary": it is for stop and delete only.

Contrast: the white label on `#0A78F2` (hover) is 4.22:1, just under 4.5:1. That is the source value, kept; the resting state is 4.98:1.
""")

# ── Panel ───────────────────────────────────────────────────────────────────
C["Panel"] = (page("Surfaces", 300, "Panel", """
<div class="ds-stage ds-col">
  <section class="panel">
    <div class="flex items-center justify-between gap-3 border-b border-ice/[0.07] px-5 py-4 light:border-ice/10">
      <h2 class="panel-title">Devices <span class="count ml-1.5">3</span></h2>
      <button type="button" class="btn btn-secondary btn-sm">Add device</button>
    </div>
    <ul class="divide-y divide-ice/[0.07] light:divide-ice/10">
      <li class="flex items-center gap-3 px-5 py-3"><span class="size-2 shrink-0 rounded-full bg-electric light:bg-sea" aria-hidden="true"></span><span class="min-w-0 flex-1 truncate font-semibold">Kikeh FPSO</span><span class="pill pill-idle h-6 px-2.5 text-xs">Syncing</span></li>
      <li class="flex items-center gap-3 px-5 py-3"><span class="size-2 shrink-0 rounded-full bg-aqua light:bg-[#00A08E]" aria-hidden="true"></span><span class="min-w-0 flex-1 truncate font-semibold">Natuna support vessel</span><span class="pill pill-live h-6 px-2.5 text-xs">Online</span></li>
      <li class="flex items-center gap-3 px-5 py-3"><span class="size-2 shrink-0 rounded-full bg-ice/30" aria-hidden="true"></span><span class="min-w-0 flex-1 truncate font-semibold">Aberdeen backup</span><span class="pill pill-idle h-6 px-2.5 text-xs">Offline</span></li>
    </ul>
  </section>
  <section class="panel p-5">
    <h2 class="panel-title">Registered people <span class="count ml-1.5">2</span></h2>
    <ul class="mt-4 grid gap-3 sm:grid-cols-2">
      <li class="flex items-center gap-3 rounded-xl bg-ice/[0.04] p-3 light:bg-sea/[0.05]"><span class="grid size-10 shrink-0 place-items-center rounded-full bg-sea/25 text-sm font-semibold text-electric light:bg-sea/10 light:text-signature">JT</span><span class="min-w-0 leading-tight"><span class="block truncate font-semibold">J. Tan</span><span class="block truncate text-[13px] text-ice/60">Diver supervisor</span></span></li>
      <li class="flex items-center gap-3 rounded-xl bg-ice/[0.04] p-3 light:bg-sea/[0.05]"><span class="grid size-10 shrink-0 place-items-center rounded-full bg-sea/25 text-sm font-semibold text-electric light:bg-sea/10 light:text-signature">AR</span><span class="min-w-0 leading-tight"><span class="block truncate font-semibold">A. Rahman</span><span class="block truncate text-[13px] text-ice/60">ROV pilot, Kikeh</span></span></li>
    </ul>
  </section>
</div>
"""), """# Panel

The basic container: a `color-trench` card with a 7% `color-ice` hairline and `radius-2xl` corners.

## When to use

Group one topic on a page: a settings block, a session's details, a list of folders or devices. Panels are the page's work, so they sit on `color-abyss` with a hairline. Key figures sit a level below them, on flat, filled cards (**Stat card**).

## Inside a panel

- Don't nest panels. Separate the header from the content with a 1px `color-ice` 7% rule (10% in light mode).
- A count beside the title is a **Count** badge: `<span class="count ml-1.5">3</span>`.
- **List rows are divided by a 1px hairline**: `divide-y divide-ice/[0.07] light:divide-ice/10` on the list (Sync's folders and devices).
- **Cards inside a panel are filled, not outlined**: `rounded-xl bg-ice/[0.04] p-3`, `light:bg-sea/[0.05]` (registered people, Vision's models and events). A border inside a bordered panel only adds noise.

## Markup

```html
<section class="panel">
  <div class="flex items-center justify-between gap-3 border-b border-ice/[0.07] px-5 py-4 light:border-ice/10">
    <h2 class="panel-title">Devices <span class="count ml-1.5">3</span></h2>
    <button type="button" class="btn btn-secondary btn-sm">Add device</button>
  </div>
  <ul class="divide-y divide-ice/[0.07] light:divide-ice/10">
    <li class="flex items-center gap-3 px-5 py-3">…</li>
    <li class="flex items-center gap-3 px-5 py-3">…</li>
  </ul>
</section>

<!-- A filled card inside a panel -->
<li class="flex items-center gap-3 rounded-xl bg-ice/[0.04] p-3 light:bg-sea/[0.05]">…</li>
```

## The consumer provides

Padding (`p-5`, 20px, is standard; `p-4` in tight side panels), a `.panel-title` heading (16px, 600) and the content. Secondary text inside is `color-ice` at 60–65%.

## Modes

Dark: border only, no shadow. Light: a 10% border and the faint `shadow-panel`.
""")

# ── Field ───────────────────────────────────────────────────────────────────
C["Field"] = (page("Forms", 268, "Field", f"""
<div class="ds-stage grid items-start gap-6 sm:grid-cols-2">
  <div>
    <label class="field-label" for="op">Operator name</label>
    <input id="op" class="field mt-1.5" placeholder="e.g. Aisha Rahman" value="Aisha Rahman">
    <p class="mt-2 text-sm text-ice/50">Shown to your team and recorded in session logs.</p>
  </div>
  <div>
    <label class="field-label" for="op2">Operator name</label>
    <input id="op2" class="field mt-1.5" aria-invalid="true" aria-describedby="op2-error" placeholder="e.g. Aisha Rahman">
    <p id="op2-error" class="mt-2 flex items-center gap-1.5 text-sm text-alert" role="alert">{ALERT4}<span>Enter your name to continue.</span></p>
  </div>
  <div>
    <label class="field-label" for="q">Search streams</label>
    <input id="q" type="search" class="field mt-1.5" placeholder="Vehicle, region or task">
  </div>
</div>
"""), """# Field

A single-line text input: `.field` with a `.field-label` above it, and a hint or an error below.

## When to use

Any typed value: names, search, workflow names, new types. For a value the operator only reads and copies, use **ValueBox**. For on/off, use **Toggle**.

## Markup

```html
<label class="field-label" for="operatorName">Operator name</label>
<input id="operatorName" class="field mt-1.5" autocomplete="name"
       aria-describedby="operatorName-hint operatorName-error">
<p id="operatorName-hint" class="mt-2 text-sm text-ice/50">Shown to your team and recorded in session logs.</p>

<!-- On error: set aria-invalid="true" on the input and show the message -->
<p id="operatorName-error" class="mt-2 flex items-center gap-1.5 text-sm text-alert" role="alert">
  <svg class="size-4 shrink-0" …>…</svg><span>Enter your name to continue.</span>
</p>
```

## The consumer provides

A visible label (never a placeholder alone), an `id` that ties label, hint and error together, `aria-invalid="true"` when the value is wrong, and an error message that says how to fix it ("Enter your name to continue.").

## States

Hover: border to 25% (light 35%). Focus: `color-electric` border plus a 4px ring at 15%. Invalid: `color-alert` border; the ring turns `color-alert` on focus. Placeholder: `color-ice` at 35% (light 55%), for examples only.

## Notes

- The login page uses a larger field: 48px tall, 16px side padding, 16px text (`h-12 px-4 text-base`).
- The hint and the error message are plain utilities, not component classes.
""")

# ── ValueBox ────────────────────────────────────────────────────────────────
C["ValueBox"] = (page("Forms", 200, "ValueBox", f"""
<div class="ds-stage ds-col max-w-[520px]">
  <div>
    <span class="field-label" id="rtmp-label">Server</span>
    <div class="value-box mt-1.5">
      <span class="min-w-0 flex-1 truncate" aria-labelledby="rtmp-label">rtmp://ingest.example.com/live</span>
      <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy server address" data-tip="Copy server address">{COPY4}</button>
    </div>
  </div>
  <div>
    <span class="field-label" id="key-label">Stream key</span>
    <div class="value-box mt-1.5">
      <span class="min-w-0 flex-1 break-all" aria-labelledby="key-label">••••••••••••••••••••••••</span>
      <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-pressed="false" aria-label="Show stream key" data-tip="Show key">{EYE4}</button>
      <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-label="Copy stream key" data-tip="Copy stream key">{COPY4}</button>
    </div>
  </div>
</div>
"""), """# ValueBox

A read-only machine value in mono type, with ghost icon buttons to copy or reveal it.

## When to use

Server addresses, stream keys, session IDs, stream names: anything the operator copies into another tool. Never for editable input (use **Field**).

## Markup

```html
<span class="field-label" id="key-label">Stream key</span>
<div class="value-box mt-1.5">
  <span class="min-w-0 flex-1 break-all" aria-labelledby="key-label">…</span>
  <button type="button" class="btn btn-ghost btn-sm btn-icon" aria-pressed="false"
          aria-label="Show stream key" data-tip="Show key">…eye icon…</button>
  <button type="button" class="btn btn-ghost btn-sm btn-icon"
          aria-label="Copy stream key" data-tip="Copy stream key">…copy icon…</button>
</div>
```

## The consumer provides

A label, the value, and the buttons. Secrets (stream keys) are hidden by default with a Show button (`aria-pressed`). Long keys wrap with `break-all`; addresses truncate. After a copy, the icon turns into a `color-aqua` tick for 1.6s and the label and tooltip say "Copied".
""")

# ── Tooltip ─────────────────────────────────────────────────────────────────
C["Tooltip"] = (page("Surfaces", 132, "Tooltip", f"""
<div class="ds-stage ds-row" style="padding-bottom:56px;justify-content:space-around">
  <button type="button" class="btn btn-ghost btn-sm btn-icon ds-tip-open" aria-label="Copy session ID" data-tip="Copy session ID">{COPY4}</button>
  <button type="button" class="btn btn-secondary btn-sm ds-tip-open" data-tip="Fit the workflow to the screen" data-tip-center>Fit</button>
</div>
"""), """# Tooltip

A short label that appears under an icon-only control on hover and keyboard focus, written in `data-tip`.

## When to use

Every icon-only button gets one, with the same words as its `aria-label`. Also for a one-line explanation of a compact control ("Auto-run: run the workflow after each change"). Never for information the operator must read to finish a task.

## Markup

```html
<button type="button" class="btn btn-ghost btn-sm btn-icon"
        aria-label="Copy session ID" data-tip="Copy session ID">…</button>

<!-- Centred under a wide control -->
<button … data-tip="Fit the workflow to the screen" data-tip-center>Fit</button>
<!-- Opens upwards, for controls near the bottom edge -->
<button … data-tip="Clear log" data-tip-up>…</button>
```

## Look

`color-abyss` text on `color-ice` (light on dark, dark on light), 12px medium, `radius-md`, `shadow-tip`. It opens below the control, aligned to its right edge, 6px away. A disabled control shows no tooltip.
""")

# ── Pill ────────────────────────────────────────────────────────────────────
C["Pill"] = (page("Status", 196, "Pill", """
<div class="ds-stage ds-col">
  <div class="ds-row">
    <span class="pill pill-live"><span class="live-dot"></span>Live</span>
    <span class="pill pill-idle">Not run yet</span>
    <span class="pill pill-warn">Waiting</span>
    <span class="pill pill-alert">Player error</span>
  </div>
  <div class="ds-row">
    <span class="pill pill-live"><span class="live-dot"></span>27 live</span>
    <span class="pill pill-idle">No active streams</span>
    <span class="pill pill-live h-6 px-2.5 text-xs">Within limits</span>
    <span class="pill pill-warn h-6 px-2.5 text-xs">Near limit</span>
    <span class="pill pill-alert h-6 px-2.5 text-xs">Over limit</span>
  </div>
  <div class="ds-row">
    <span class="inline-flex items-center gap-2 rounded-md bg-alert px-2 py-1 font-sans text-xs font-bold tracking-wide text-abyss"><span class="live-dot text-abyss"></span>LIVE</span>
  </div>
</div>
"""), """# Pill

A status label: one or two words on a 10% tint of the status colour, with a 30% border. `.live-dot` adds a pulsing dot.

## When to use

- **`pill-live`** (`color-aqua`): streaming, connected, healthy. Add a `.live-dot`.
- **`pill-idle`**: nothing happening yet ("Not run yet").
- **`pill-warn`** (`color-warn`): waiting or needs attention ("Waiting").
- **`pill-alert`** (`color-alert`): failed ("Player error").
- **LIVE badge** (`.live-badge`): the only all-caps word in the product, over video: `color-abyss` on `color-alert`, 12px bold, with a dark live dot.

## In the product

- **Fleet status** in the app header, after the nav (from 1024px): `pill-live` with a live dot and the count (*27 live*), or `pill-idle` *No active streams* when nothing is streaming. It links to the Fleet viewer.
- **On site** status on a vehicle card, compact (`h-6 px-2.5 text-xs`): *Within limits* (`pill-live`), *Near limit* (`pill-warn`, 80% of a launch and recovery limit or more) or *Over limit* (`pill-alert`). Its `title` lists the limits, and the value that sets the status takes the same colour.

## Markup

```html
<span class="pill pill-live"><span class="live-dot"></span>Live</span>
<span class="pill pill-warn">Waiting</span>

<!-- Fleet status in the header: links to the Fleet viewer -->
<a href="/fleet" class="pill pill-live"><span class="live-dot"></span>27 live</a>

<!-- Compact, on a card -->
<span class="pill pill-alert h-6 px-2.5 text-xs" title="Launch and recovery limits: waves 2.5 m, wind 30 kn, current 2 kn">Over limit</span>

<!-- Over video -->
<span class="inline-flex items-center gap-2 rounded-md bg-alert px-2 py-1 text-xs font-bold tracking-wide text-abyss">
  <span class="live-dot text-abyss"></span>LIVE
</span>
```

## Rules

- A pill always has words; colour is never the only signal.
- The live dot pulses a beacon ring every 2.4s; with reduced motion it stays still.
- In light mode the dot inside `pill-live` is `#00A08E`, brighter than the text (it is a mark, not text).

Contrast: in light mode `pill-live` text on its own tint is 3.97:1, under 4.5:1. That is the source value, kept and flagged; the other pills pass in both modes.
""")

# ── NavLink ─────────────────────────────────────────────────────────────────
C["NavLink"] = (page("Navigation", 104, "NavLink", f"""
<header class="flex h-16 items-center gap-3 border-b border-ice/[0.07] bg-abyss/85 px-4 backdrop-blur-md sm:gap-6 lg:px-6">
  <nav aria-label="Main" class="flex gap-1 self-stretch">
    <a href="#" class="nav-link">Pilot</a>
    <a href="#" class="nav-link" aria-current="page">Fleet</a>
    <a href="#" class="nav-link">Vision</a>
  </nav>
</header>
"""), """# NavLink

The main navigation in the app header: full-height links, the current page in full-strength text with a 2px underline on the header's bottom edge.

## When to use

Only for the top-level product areas: Pilot, Fleet, Vision. Use the short labels at every width. For switching views inside a page, use **Tab**.

## Markup

```html
<header class="sticky top-0 z-40 flex h-16 items-center gap-3 border-b border-ice/[0.07] bg-abyss/85 px-4 backdrop-blur-md sm:gap-6 lg:px-6">
  <!-- logo -->
  <nav aria-label="Main" class="flex gap-1 self-stretch">
    <a href="/pilot" class="nav-link">Pilot</a>
    <a href="/fleet" class="nav-link" aria-current="page">Fleet</a>
    <a href="/vision" class="nav-link">Vision</a>
  </nav>
</header>
```

## The consumer provides

The header (64px, `size-header`), and `aria-current="page"` on the current link. Most routers can set it for you: React Router `NavLink` and Vue Router `RouterLink` add it on their own, and Angular's `routerLinkActive` does with `ariaCurrentWhenActive="page"`. In SvelteKit, Astro or plain HTML, set it from the current URL.

## Look

16px medium, `color-ice` at 60% (light 72%). Hover: full text and a 20% underline. Current: full text, underline `color-electric` (dark) or `color-sea` (light). Focus outline sits inside the link.
""")

# ── Tab ─────────────────────────────────────────────────────────────────────
C["Tab"] = (page("Navigation", 92, "Tab", """
<div class="ds-stage">
  <div role="tablist" aria-label="Run output" class="flex gap-5 border-b border-ice/[0.07] px-4">
    <button type="button" role="tab" class="tab" aria-selected="false">Stream</button>
    <button type="button" role="tab" class="tab" aria-selected="false">Results <span class="count">2</span></button>
    <button type="button" role="tab" class="tab" aria-selected="true">Log <span class="count">14</span></button>
  </div>
</div>
""", script="""
document.querySelectorAll('[role=tab]').forEach(function (t) {
  t.addEventListener('click', function () {
    document.querySelectorAll('[role=tab]').forEach(function (o) { o.setAttribute('aria-selected', String(o === t)); });
  });
});
"""), """# Tab

Switches between views of one panel: a row of text tabs on a hairline, the selected tab underlined.

## When to use

Views of the same thing: the Vision sidebar (Workflows, Models, Faces, Events) and the run panel (Stream, Results, Log). Not for page navigation (use **NavLink**).

## Markup

```html
<div role="tablist" aria-label="Run output" class="flex gap-5 border-b border-ice/[0.07] px-4">
  <button type="button" role="tab" class="tab" aria-selected="false" aria-controls="run-stream">Stream</button>
  <button type="button" role="tab" class="tab" aria-selected="true" aria-controls="run-log">
    Log <span class="count">14</span>
  </button>
</div>
<div id="run-log" role="tabpanel">…</div>
```

## The consumer provides

`role="tablist"` with an `aria-label`, `aria-selected` on each tab, the panels, and the keyboard: only the selected tab is in the tab order (`tabindex="-1"` on the others), and ← → Home End move between them. A count goes in a **Count** badge (`.count`) after the label; on the selected tab it turns cyan-tinted at night and Sea Blue by day.

## Look

14px medium, `color-ice` at 55% (light 68%); hover and selected at full strength. The selected underline is 2px, `color-electric` in dark mode and `color-sea` in light, sitting on the list's bottom hairline.
""")

# ── Toggle ──────────────────────────────────────────────────────────────────
C["Toggle"] = (page("Actions", 92, "Toggle", """
<div class="ds-stage ds-row" style="gap:24px">
  <button type="button" role="switch" aria-checked="false" aria-label="Face detection" class="toggle"><span aria-hidden="true" class="toggle-knob"></span><span class="toggle-off" aria-hidden="true">Off</span><span class="toggle-on" aria-hidden="true">On</span></button>
  <button type="button" role="switch" aria-checked="true" aria-label="Face detection" class="toggle"><span aria-hidden="true" class="toggle-knob"></span><span class="toggle-off" aria-hidden="true">Off</span><span class="toggle-on" aria-hidden="true">On</span></button>
  <button type="button" role="switch" aria-checked="true" aria-label="Auto-run" class="toggle" data-tip="Auto-run: run the workflow after each change" data-tip-center><span aria-hidden="true" class="toggle-knob"></span>Auto</button>
</div>
""", script="""
document.querySelectorAll('.toggle').forEach(function (t) {
  t.addEventListener('click', function () { t.setAttribute('aria-checked', String(t.getAttribute('aria-checked') !== 'true')); });
});
"""), """# Toggle

An on/off switch with its label inside: a 24px pill whose knob slides across and turns `color-aqua` when on.

## When to use

A setting that takes effect at once: Face detection On/Off, Vision Auto-run. For choices that need a Save, use a checkbox in a form instead.

## Markup

```html
<!-- On / Off label -->
<button type="button" role="switch" aria-checked="false" aria-label="Face detection" class="toggle">
  <span aria-hidden="true" class="toggle-knob"></span>
  <span class="toggle-off" aria-hidden="true">Off</span><span class="toggle-on" aria-hidden="true">On</span>
</button>

<!-- Named setting, explained by a tooltip -->
<button type="button" role="switch" aria-checked="true" aria-label="Auto-run" class="toggle"
        data-tip="Auto-run: run the workflow after each change">
  <span aria-hidden="true" class="toggle-knob"></span>Auto
</button>
```

## The consumer provides

`role="switch"`, `aria-checked`, an accessible name (`aria-label` when the visible label is just On/Off), and the click handler that flips `aria-checked`.

Contrast: in light mode the "On" label (`color-abyss` on `color-aqua`) is 3.99:1, under 4.5:1 for 11px text. That is the source value, kept and flagged; dark mode is 7.4:1.
""")

# ── ModeSwitch ──────────────────────────────────────────────────────────────
C["ModeSwitch"] = (page("Actions", 88, "ModeSwitch", f"""
<div class="ds-stage ds-row">
  <div class="mode-switch" role="group" aria-label="Colour mode">
    <button type="button" data-set-mode="light" aria-pressed="false" aria-label="Light mode">{SUN4}</button>
    <button type="button" data-set-mode="dark" aria-pressed="true" aria-label="Dark mode">{MOON4}</button>
  </div>
</div>
""", script="""
var b = document.querySelectorAll('[data-set-mode]');
b.forEach(function (x) {
  x.addEventListener('click', function () { b.forEach(function (o) { o.setAttribute('aria-pressed', String(o === x)); }); });
});
"""), """# ModeSwitch

The light/dark switch: two round icon buttons in a pill, the current mode pressed.

## When to use

In the app header (and at the top of the login panel). One per screen area; any number of switches stay in step.

## Markup

```html
<div class="mode-switch mode-switch-compact" role="group" aria-label="Colour mode">
  <button type="button" data-set-mode="light" aria-pressed="false" aria-label="Light mode" data-tip="Light mode">…sun…</button>
  <button type="button" data-set-mode="dark" aria-pressed="true" aria-label="Dark mode" data-tip="Dark mode">…moon…</button>
</div>
```

## The consumer provides

Nothing else: `js/color-mode.js` runs every switch on the page. It sets `data-color-mode` on `<html>`, saves the choice (`airov.colorMode.platform`, on pages with `data-own-mode` on `<html>`), takes it along with every link, updates `aria-pressed` on every switch and the `theme-color` meta. See **Dark and light mode**.

## Look

Dark: the pressed button gets a 10% `color-ice` fill. Light: the pressed button is `color-sea` with a white icon. `mode-switch-compact` (header on phones, under 640px) hides the pressed button, leaving one button for the other mode.
""")

# ── ProfileDropdown: the account button and the menu it opens (platform's app-user-menu) ──
C["ProfileDropdown"] = (page("Navigation", 300, "Profile dropdown", f"""
<div class="ds-stage">
  <div class="ml-auto w-64">
    <div class="flex justify-end">
      <button type="button" class="user-chip" aria-haspopup="menu" aria-expanded="true" aria-controls="pd-menu">
        <span class="grid size-7 shrink-0 place-items-center rounded-full bg-sea text-xs font-semibold text-white" aria-hidden="true">AR</span>
        <span class="max-w-32 truncate text-sm font-medium">Aisha Rahman</span>
        {CHEVRON_UI}
      </button>
    </div>
    <div id="pd-menu" class="menu mt-2 w-64">
      <dl class="grid grid-cols-[auto_minmax(0,1fr)] items-center gap-x-3 gap-y-2 px-4 pt-3.5 pb-3">
        <dt class="text-xs text-ice/55">Name</dt>
        <dd class="truncate text-sm font-semibold">Aisha Rahman</dd>
        <dt class="text-xs text-ice/55">Role</dt>
        <dd><span class="inline-flex items-center gap-1.5 rounded-md border border-ice/10 bg-ice/[0.05] px-2 py-0.5 text-xs font-medium text-ice/85">Pilot</span></dd>
      </dl>
      <div class="h-px bg-ice/[0.08]" role="separator"></div>
      <div class="p-1.5" role="menu" aria-label="Account">
        <button type="button" role="menuitem" class="menu-item">{LOGOUT4}Exit</button>
      </div>
    </div>
  </div>
</div>
"""), """# ProfileDropdown

The account button at the right of the app header, and the menu it opens with the operator's name, role and Exit. The button shows an initials avatar, the operator's name and a chevron. The menu sits on `color-hull` with `radius-xl` and `shadow-menu`, and fades and drops 4px into place in 150ms. `role="menu"` is on the part that holds the items: a menu can contain only menu items, and the name and role above them are not.

## Markup

```html
<div class="relative">
  <button type="button" class="user-chip" aria-haspopup="menu" aria-expanded="false" aria-controls="user-menu">
    <span class="grid size-7 place-items-center rounded-full bg-sea text-xs font-semibold text-white" aria-hidden="true">AR</span>
    <span class="hidden max-w-32 truncate text-sm font-medium md:block">Aisha Rahman</span>
    <span class="sr-only md:hidden">Account menu</span>
    <svg class="chevron hidden size-4 text-ice/50 sm:block" …>…</svg>
  </button>
  <div id="user-menu" class="menu absolute top-full right-0 z-50 mt-2 w-64" tabindex="-1" hidden>
    <dl class="grid grid-cols-[auto_minmax(0,1fr)] items-center gap-x-3 gap-y-2 px-4 pt-3.5 pb-3">…</dl>
    <div class="h-px bg-ice/[0.08]" role="separator"></div>
    <div class="p-1.5" role="menu" aria-label="Account">
      <button type="button" role="menuitem" class="menu-item"><svg class="size-4" …>…</svg>Exit</button>
    </div>
  </div>
</div>
```

## The consumer provides

The operator's initials, name and role; `aria-expanded` on the button kept in step with the menu; and keyboard behaviour: arrow keys move between items, Escape and an outside click close the menu and return focus to the button. Any headless menu does this for you: Radix or Headless UI (React), Headless UI (Vue), Angular CDK Menu, or a few lines of plain JavaScript.

## Responsive

The button is the same height as the mode switch (34px). Under 768px only the avatar shows (the name moves into the menu); the chevron hides under 640px. The chevron turns 180° while the menu is open.

## Menu items

`.menu-item`: 14px medium, `color-ice` at 80% (light 85%), a 16px icon first, 6% fill on hover, 8% on keyboard focus. Keep the menu to a handful of items.

## Other dropdowns

The same `.menu` and `.menu-item` classes make AIROV's other dropdowns, such as the Vision workflow type and the Fleet filters. For a choice inside one, use `role="menuitemradio"` (one of several) or `role="menuitemcheckbox"` (any number, as in the Fleet filters) with `aria-checked`, and show the state with a tick that is only visible when checked:

```html
<button type="button" role="menuitemradio" aria-checked="true" class="menu-item">
  <svg class="size-4 shrink-0 text-electric light:text-sea" …>…tick…</svg>
  <span class="truncate">Pipeline inspection</span>
</button>
<button type="button" role="menuitemradio" aria-checked="false" class="menu-item">
  <svg class="invisible size-4 shrink-0 text-electric light:text-sea" …>…tick…</svg>
  <span class="truncate">Seabed survey</span>
</button>
```
""")

# ── Dialog ──────────────────────────────────────────────────────────────────
C["Dialog"] = (page("Surfaces", 300, "Dialog", """
<div class="grid min-h-[300px] place-items-center p-6 ds-backdrop">
  <div class="dialog" role="dialog" aria-labelledby="end-title">
    <form method="dialog" class="p-6">
      <h2 id="end-title" class="text-lg font-semibold">End this session?</h2>
      <p class="mt-2 text-sm leading-relaxed text-ice/65">Your stream stops for everyone watching and this stream key stops working. You can start a new session at any time.</p>
      <div class="mt-6 flex flex-col-reverse gap-3 sm:flex-row sm:justify-end">
        <button value="cancel" class="btn btn-secondary">Keep streaming</button>
        <button value="end" class="btn btn-danger">End session</button>
      </div>
    </form>
  </div>
</div>
"""), """# Dialog

A modal on `color-trench` (`radius-2xl`, `shadow-dialog`, up to 32rem wide) over a dimmed, blurred page.

## When to use

Confirm something that can't be undone ("End this session?"), or a short focused task (Register a face). Not for messages that need no decision (use **Toast**).

## Markup

```html
<dialog class="dialog" aria-labelledby="end-title">
  <form method="dialog" class="p-6">
    <h2 id="end-title" class="text-lg font-semibold">End this session?</h2>
    <p class="mt-2 text-sm leading-relaxed text-ice/65">Your stream stops for everyone watching and this stream key stops working. You can start a new session at any time.</p>
    <div class="mt-6 flex flex-col-reverse gap-3 sm:flex-row sm:justify-end">
      <button value="cancel" class="btn btn-secondary" autofocus>Keep streaming</button>
      <button value="end" class="btn btn-danger">End session</button>
    </div>
  </form>
</dialog>
```

## The consumer provides

Opening it with `showModal()` (set `returnValue = ''` first, so closing it with Escape never repeats the last answer), a question as the title, the consequence in the body, and two buttons: the safe choice first in the code (it gets `autofocus`, and sits on the left on wide screens, at the bottom on phones), the action last. The native `<dialog>` works in every framework; a framework dialog (Radix, Headless UI, Angular CDK) is fine too.

## With fields

In a dialog with fields, make Cancel a plain button that closes the dialog. Enter in a field presses the form's first submit button, so with a submit button for Cancel, Enter would throw away what was typed:

```html
<button type="button" class="btn btn-secondary" onclick="this.closest('dialog').close()">Cancel</button>
<button value="add" class="btn btn-primary">Add folder</button>
```

A field's message goes away as soon as the operator starts to correct it.

## Backdrop

`color-abyss` at 72% with a 4px blur; light mode navy at 32%.
""")

# ── Toast ───────────────────────────────────────────────────────────────────
C["Toast"] = (page("Status", 228, "Toast", f"""
<div class="ds-stage ds-col" style="align-items:center">
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur" role="status">{sized(TICK, 'mt-px size-4 shrink-0 text-aqua')}<span>Workflow saved</span></div>
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur" role="status">{sized(INFO, 'mt-px size-4 shrink-0 text-electric')}<span>Your encoder connected. You're live.</span></div>
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur" role="status">{sized(ALERT, 'mt-px size-4 shrink-0 text-alert')}<span>Can't reach the media server</span></div>
</div>
"""), """# Toast

A short message that confirms something happened, at the bottom centre of the screen; it leaves by itself after 3.2s.

## When to use

Results of the operator's own actions ("Workflow saved"), and background events worth a glance. Never for errors that need a decision (use **Dialog**) or that belong to a field (use the field's error).

## Tones

`toast-info` (`color-electric` icon), `toast-success` (`color-aqua` tick), `toast-alert` (`color-alert` icon). The text stays `color-ice`; only the icon carries the tone.

## Markup

```html
<div class="pointer-events-none fixed inset-x-4 bottom-6 z-[100] flex flex-col items-center gap-2" role="status" aria-live="polite">
  <div class="flex max-w-md items-start gap-3 rounded-xl border border-ice/10 bg-hull/95 px-4 py-3 text-sm text-ice shadow-2xl shadow-shade/40 backdrop-blur">
    <svg class="mt-px size-4 shrink-0 text-aqua" …>…</svg><span>Workflow saved</span>
  </div>
</div>
```

## The consumer provides

One outlet per page (`role="status"`, `aria-live="polite"`) and a `toast(message, { tone, duration })` call: a small toast helper or service in whatever framework you use. Toasts rise 8px and fade in over 300ms.

Toasts are built from utilities only; there is no component class.
""")

# ── Switch (compact on/off for lists of settings, e.g. Fleet › Map layers) ──
C["Switch"] = (page("Actions", 330, "Switch", """
<div class="ds-stage" style="max-width:340px">
  <div class="rounded-2xl border border-ice/10 bg-abyss/85 px-2 pt-1 pb-2">
    <p class="group-label px-2 pt-2 pb-1">Sea &amp; weather</p>
    <div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]" data-row data-key="key-wind">
      <button type="button" role="switch" aria-checked="true" class="switch" aria-labelledby="sw-wind" aria-describedby="sw-wind-hint"></button>
      <span class="min-w-0 flex-1 leading-tight"><span id="sw-wind" class="block truncate text-sm font-medium">Wind</span><span id="sw-wind-hint" class="mt-0.5 block truncate text-xs text-ice/50">Surface wind, GFS model · every 3 h</span></span>
    </div>
    <div id="key-wind" class="mb-2 ml-[1.375rem] border-l border-ice/10 py-1 pr-2 pl-3" aria-label="Wind speed key">
      <span class="block h-1.5 rounded-full" style="background:linear-gradient(90deg, rgba(234,242,245,0.55), rgba(0,204,255,1), rgba(245,181,68,1))"></span>
      <span class="mt-1 flex justify-between font-mono text-[11px] text-ice/55"><span>Calm</span><span>15 kn</span><span>30 kn +</span></span>
    </div>
    <p class="group-label px-2 pt-2 pb-1">Maritime</p>
    <div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]" data-row>
      <button type="button" role="switch" aria-checked="true" class="switch" aria-labelledby="sw-ais" aria-describedby="sw-ais-hint"></button>
      <span class="min-w-0 flex-1 leading-tight"><span id="sw-ais" class="block truncate text-sm font-medium">AIS vessels</span><span id="sw-ais-hint" class="mt-0.5 block truncate text-xs text-ice/50">Ship positions, moving along their routes</span></span>
      <span class="shrink-0 font-mono text-xs text-ice/55">640</span>
    </div>
    <div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]" data-row>
      <button type="button" role="switch" aria-checked="false" class="switch" aria-labelledby="sw-cables" aria-describedby="sw-cables-hint"></button>
      <span class="min-w-0 flex-1 leading-tight"><span id="sw-cables" class="block truncate text-sm font-medium">Submarine cables</span><span id="sw-cables-hint" class="mt-0.5 block truncate text-xs text-ice/50">Fibre routes on the seabed</span></span>
      <span class="shrink-0 font-mono text-xs text-ice/55">13</span>
    </div>
  </div>
</div>
""", script="""
document.querySelectorAll('[data-row]').forEach(function (row) {
  row.addEventListener('click', function () {
    var s = row.querySelector('.switch');
    var on = s.getAttribute('aria-checked') !== 'true';
    s.setAttribute('aria-checked', String(on));
    if (row.dataset.key) document.getElementById(row.dataset.key).hidden = !on;
  });
});
"""), """# Switch

A compact on/off control for a list of settings: a 32 × 18 track whose knob slides right and turns the track `color-sea` when on. The row's own text names it.

## When to use

Many settings in one list, each taking effect at once, such as the Fleet viewer's **Map layers**. For a single live process with its state written inside (Face detection On/Off, Vision Auto), use **Toggle**, which turns aqua. For a choice that waits for Save, use a checkbox in a form.

## Markup

```html
<div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]">
  <button type="button" role="switch" aria-checked="true" class="switch"
          aria-labelledby="layer-ais" aria-describedby="layer-ais-hint"></button>
  <span class="min-w-0 flex-1 leading-tight">
    <span id="layer-ais" class="block truncate text-sm font-medium">AIS vessels</span>
    <span id="layer-ais-hint" class="mt-0.5 block truncate text-xs text-ice/50">Ship positions, moving along their routes</span>
  </span>
  <span class="shrink-0 font-mono text-xs text-ice/55">640</span>
</div>
```

Group rows under a `.group-label` (11px, uppercase, 0.12em tracking, `color-ice` at 45%). The Map layers panel has six: *Survey*, *Sea & weather*, *Maritime*, *Air & space*, *Hazards* and *Display*.

The hint says what the layer shows, then where its data comes from and how often it updates, after a middle dot: *Surface wind, GFS model · every 3 h*. The count on the right is how many items the layer draws; leave it out for layers that are a field or a display aid (Wind, Grid).

## A key under the row

A layer whose colours carry meaning shows a key under its row while it is on, indented to the row's text with a left rule (`ml-[1.375rem] border-l border-ice/10 pl-3`), and hidden while it is off:

- **A ramp** for a continuous scale: a 6px rounded bar with the scale's colours, and its stops below in 11px mono (*Calm · 15 kn · 30 kn +*).
- **Swatches** for bands: a 10px square per band, each with its words (*1.5–2.5 m*, *2.5–4 m: over ROV launch limit*, *4 m and more*).

```html
<div class="ml-[1.375rem] border-l border-ice/10 py-1 pr-2 pl-3" aria-label="Wind speed key">
  <span class="block h-1.5 rounded-full" style="background:linear-gradient(90deg, rgba(234,242,245,.55), #00CCFF, #F5B544)"></span>
  <span class="mt-1 flex justify-between font-mono text-[11px] text-ice/55"><span>Calm</span><span>15 kn</span><span>30 kn +</span></span>
</div>
```

The key's colours are the ones the layer draws with in the current colour mode, so redraw it when the mode changes.

## The consumer provides

`role="switch"`, `aria-checked` kept in step, the name through `aria-labelledby` (and a hint through `aria-describedby`), and the click handler. Let the whole row toggle the switch, not only the track. Remember the choices if they should outlast the visit, and offer a way back to the defaults (the Map layers panel has **Reset** in its footer, beside a line naming the data sources).

## Look

Off: a 10% `color-ice` track with a 15% border and an 80% `color-ice` knob. On: `color-sea` track and border with a white knob; hover lightens the blue. The knob slides in 150ms (none with reduced motion). Focus shows the 2px Electric Cyan outline.
""")

# ── Progress (sync folders, overall sync) ────────────────────────────────────
C["Progress"] = (page("Status", 170, "Progress", """
<div class="ds-stage ds-col" style="max-width:420px">
  <div><div class="flex justify-between text-[13px]"><span>ROV recordings</span><span class="font-mono text-ice/60">64%</span></div>
    <div class="progress mt-2" role="progressbar" aria-label="ROV recordings" aria-valuemin="0" aria-valuemax="100" aria-valuenow="64"><span style="width:64%"></span></div></div>
  <div><div class="flex justify-between text-[13px]"><span>Vision results</span><span class="font-mono text-ice/60">Up to date</span></div>
    <div class="progress mt-2" data-tone="done" role="progressbar" aria-label="Vision results" aria-valuemin="0" aria-valuemax="100" aria-valuenow="100"><span style="width:100%"></span></div></div>
  <div><div class="flex justify-between text-[13px]"><span>Model weights</span><span class="font-mono text-ice/60">Paused · 37%</span></div>
    <div class="progress mt-2" data-tone="warn" role="progressbar" aria-label="Model weights" aria-valuemin="0" aria-valuemax="100" aria-valuenow="37"><span style="width:37%"></span></div></div>
</div>
"""), """# Progress

A 6px bar that fills to show how far something has got: a folder syncing, the overall sync, an upload.

## Markup

```html
<div class="progress" role="progressbar" aria-label="ROV recordings"
     aria-valuemin="0" aria-valuemax="100" aria-valuenow="64">
  <span style="width: 64%"></span>
</div>

<!-- Finished, paused or failed -->
<div class="progress" data-tone="done">…</div>
<div class="progress" data-tone="warn">…</div>
<div class="progress" data-tone="alert">…</div>
```

## Tones

| Tone | Fill | Means |
| --- | --- | --- |
| (none) | `color-electric` (dark), `color-sea` (light) | In progress |
| `done` | `color-aqua` | Complete, up to date |
| `warn` | `color-warn` | Paused or waiting |
| `alert` | `color-alert` | Failed |

## The consumer provides

The width of the inner `span` (0–100%), `aria-valuenow` kept in step, and an accessible name. Put the number or state in text beside the bar too, such as *Syncing · 64%*: the bar alone isn't enough. The fill eases to its new width over 700ms (none with reduced motion).
""")

# ── Range (opacity of seabed mosaics, thresholds) ────────────────────────────
C["Range"] = (page("Forms", 96, "Range", """
<div class="ds-stage" style="max-width:340px">
  <label class="flex items-center gap-3 text-xs text-ice/60">
    <span class="shrink-0">Opacity</span>
    <input type="range" class="range" min="10" max="100" step="5" value="70" style="--value:66.7%" aria-label="Mosaic opacity" data-range />
    <span class="w-9 shrink-0 text-right font-mono text-ice/70" data-range-value>70%</span>
  </label>
</div>
""", script="""
var r = document.querySelector('[data-range]'), out = document.querySelector('[data-range-value]');
r.addEventListener('input', function () {
  r.style.setProperty('--value', ((r.value - r.min) / (r.max - r.min)) * 100 + '%');
  out.textContent = r.value + '%';
});
"""), """# Range

A slider for a value on a scale, such as the opacity of seabed mosaics on the Fleet globe. A 6px track filled in `color-sea` up to the thumb, and a 16px Sea Blue thumb with a white ring.

## Markup

```html
<label class="flex items-center gap-3 text-xs text-ice/60">
  <span class="shrink-0">Opacity</span>
  <input type="range" class="range" min="10" max="100" step="5" value="70"
         style="--value: 66.7%" aria-label="Mosaic opacity" />
  <span class="w-9 shrink-0 text-right font-mono text-ice/70">70%</span>
</label>
```

## The consumer provides

`--value`, the filled share of the track, kept in step on `input`: `(value − min) / (max − min) × 100%`. Show the current value as text beside the slider, in mono. The native input gives keyboard support (arrow keys, Home, End).
""")

# ── Stat card ───────────────────────────────────────────────────────────────
C["StatCard"] = (page("Status", 290, "Stat card", f"""
<div class="ds-stage">
  <dl class="stat-strip">
    <div class="stat"><dt>Version {sized(TAG, "size-[18px]")}</dt><dd class="stat-value">v2.1.5</dd><dd class="stat-note flex items-center gap-1.5 text-aqua">{sized(TICK, "size-3.5")}Latest release</dd></div>
    <div class="stat"><dt>Uptime {sized(CLOCK, "size-[18px]")}</dt><dd class="stat-value">1d 3h</dd><dd class="stat-note">Since 14 Dec, 11:09</dd></div>
    <div class="stat" data-tone="warn"><dt>Paused folders {sized(PAUSE_CIRCLE, "size-[18px]")}</dt><dd class="stat-value">1</dd><dd class="stat-note">Model weights</dd></div>
    <div class="stat" data-tone="alert"><dt>Sync errors {sized(TRIANGLE, "size-[18px]")}</dt><dd class="stat-value">2</dd><dd class="stat-note">Not enough free space on Aberdeen backup</dd></div>
  </dl>
</div>
"""), """# Stat card

A page's key figures as filled cards with no shadow, so they sit a level below the panels of work around them: a soft Sea Blue fill by day, flat at night. The label sits above with an icon for what the card measures, and the figure leads.

## When to use

- The two to four figures that sum up a page, under its heading: Sync's device, version, uptime and overall sync.
- Readouts beside the main content: Pilot's uptime, bitrate, resolution and viewers under the live player, a step smaller (`text-2xl`, `max-sm:text-xl`) so the player keeps the lead.
- Not for a list of values in a card (use a `dl` with `.eyebrow-stat` labels), and not for anything you act on.

## Markup

```html
<dl class="stat-strip">
  <div class="stat">
    <dt>
      Uptime
      <svg class="size-[18px]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
           stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>
      </svg>
    </dt>
    <dd class="stat-value">1d 3h</dd>
    <dd class="stat-note">Since 14 Dec, 11:09</dd>
  </div>
  <!-- Needs attention: only the figure takes the tone -->
  <div class="stat" data-tone="warn">…</div>
  <!-- Blocks the work: the whole card fills in the tone -->
  <div class="stat" data-tone="alert">…</div>
</dl>
```

## Look

- `.stat-strip`: two columns, four from 1024px, a 12px gap. Change the columns with utilities where the strip is narrower (`lg:grid-cols-2 xl:grid-cols-4`).
- `.stat`: `radius-2xl`, 20px by 16px padding, with no outline and no shadow in either mode. At night a flat `color-ice` 5% fill. By day `color-sea` at 6% (`light:bg-sea/[0.06]`), the same fill as Pilot's *How streaming works* cards.
- The label (`dt`): 13px medium, `color-ice` 60% (70% by day).
- The icon: an 18px Lucide icon inside the `dt`, after the label, for what the card measures. It sits at the top right with no background, quiet: `color-ice` 45% (50% by day) with a thinner 1.75 stroke set by the stylesheet, so it never competes with the figure. In the warn and alert tones it takes the tone. Strokes are never clipped (`overflow: visible`). Sync uses server, tag, clock and refresh-cw; Pilot uses clock, activity, monitor and eye. It is decorative (`aria-hidden="true"`): the label says what the figure is.
- `.stat-value`: 2rem semibold at font-stretch 112%, tabular figures, in the logo colours: `color-electric` at night, `color-signature` by day. It never wraps; a value too long for its card is cut with an ellipsis.
- `.stat-note`: 12px, `color-ice` 55% (72% by day). Colour a good note in its status (`text-aqua`).

## Tones

- `data-tone="warn"`: needs attention. Only the figure turns `color-warn`.
- `data-tone="alert"`: blocks the work. The card fills with `color-alert` 12% (8% by day) and the figure turns `color-alert`.
- Colour is never the only cue: the label and the note say what is wrong.
""")

# ── Callout ─────────────────────────────────────────────────────────────────
C["Callout"] = (page("Status", 330, "Callout", f"""
<div class="ds-stage ds-col">
  <div class="callout callout-info">{sized(INFO, "size-4")}<p>Face detection scans every live stream for registered people.</p></div>
  <div class="callout callout-ok">{sized(TICK, "size-4")}<p>Face found. Add a name to register this person.</p></div>
  <div class="callout callout-warn items-start text-[13px]">{sized(CLOUD, "size-4")}<div class="min-w-0"><p class="font-semibold">Why relayed?</p><p class="mt-0.5 text-ice/75">Some devices can't be reached directly from this network, so their traffic goes through a relay, which is slower. Allowing TCP and UDP port <span class="font-mono">22000</span> through the firewall lets them connect directly.</p></div></div>
  <div class="callout callout-alert">{sized(TRIANGLE, "size-4")}<p>Model weights paused: not enough free space on Aberdeen backup.</p></div>
</div>
"""), """# Callout

A short message in the page about what is going on and what to do: one sentence of each. Filled, like a toast: no border, a soft fill in its tone, and the icon in a round badge of the same tone.

## When to use

- **`callout-info`**: something worth knowing before you go on.
- **`callout-ok`**: a check passed (Faces: *Face found*).
- **`callout-warn`**: something works, but worse than it could (Sync: *Why relayed?*), or a check failed in a way you can fix (*No face found in this photo*).
- **`callout-alert`**: what blocks the work. It is warm: a coral between `color-alert` and `color-warn`, on a peach fill by day.
- Keep callouts for what matters on this page. A note about who can do something is one quiet line of text, not a callout. A message about something that just happened is a **Toast**.

## Markup

```html
<div class="callout callout-warn">
  <svg class="size-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">…</svg>
  <p>No face found in this photo. Try a clearer, front-facing one.</p>
</div>

<!-- With a title: align the badge to the top -->
<div class="callout callout-warn items-start">
  <svg class="size-4" …>…</svg>
  <div class="min-w-0">
    <p class="font-semibold">Why relayed?</p>
    <p class="mt-0.5 text-ice/75">…</p>
  </div>
</div>
```

## Look

`radius-xl`, 16px by 12px padding, 14px text with line height 1.625 (13px for longer notes in a side panel). Fills: `color-electric` 8% (`color-sea` 7% by day), `color-aqua` 9%, `color-warn` 10% (9% by day). The icon, the first child, is 16px in a 30px round badge of its tone at 16%: the badge and its colour come from the stylesheet, so the icon needs no colour class.

## The consumer provides

The icon (16px), the words, and `role="status"` or `aria-live="polite"` when the callout appears in response to something, as Faces' photo check does.
""")

# ── Count ───────────────────────────────────────────────────────────────────
C["Count"] = (page("Status", 150, "Count", """
<div class="ds-stage ds-col">
  <div role="tablist" aria-label="Run output" class="flex gap-5 border-b border-ice/[0.07] px-4">
    <button type="button" role="tab" class="tab" aria-selected="false">Stream</button>
    <button type="button" role="tab" class="tab" aria-selected="false">Results <span class="count">1</span></button>
    <button type="button" role="tab" class="tab" aria-selected="true">Log <span class="count">10</span></button>
  </div>
  <div class="ds-row">
    <h2 class="panel-title">Shared folders <span class="count ml-1.5">5</span></h2>
    <button type="button" class="inline-flex h-7 cursor-pointer items-center gap-1 rounded-full border border-ice/12 bg-abyss/40 pr-2.5 pl-2.5 text-xs font-medium text-ice/70 transition-colors outline-offset-2 hover:border-ice/25 hover:text-ice focus-visible:outline-2 focus-visible:outline-electric data-active:border-electric/60 data-active:bg-signature/30 data-active:text-ice light:border-ice/15 light:bg-trench light:data-active:border-sea/60 light:data-active:bg-sea/[0.08]" data-active>Region<span class="count">2</span></button>
  </div>
</div>
""", script="""
document.querySelectorAll('[role=tab]').forEach(function (t) {
  t.addEventListener('click', function () {
    document.querySelectorAll('[role=tab]').forEach(function (o) { o.setAttribute('aria-selected', String(o === t)); });
  });
});
"""), """# Count

How many things a label stands for, in one filled badge beside it: tabs, panel titles, filter chips and the Layers button.

## When to use

Every count beside a label takes this badge, so counts look the same everywhere: Vision's *Results* and *Log* tabs and node library groups, *Shared folders*, *Devices* and *Registered people*, *Layers*, and a Fleet filter chip with two or more options ticked (*Region* with a badge of 2; with one ticked the chip shows that option's name). Live counts that are a status (*27 live*) are a **Pill**.

## Markup

```html
<button type="button" role="tab" class="tab" aria-selected="true">Log <span class="count">10</span></button>
<h2 class="panel-title">Shared folders <span class="count ml-1.5">5</span></h2>
```

## Look

20px high and at least 20px wide, `radius-full`, 11px semibold tabular figures in Archivo: `color-ice` 75% on a 10% fill (80% on 8% by day). On the selected tab (`aria-selected="true"`) or an active filter chip (`data-active`) it turns `color-electric` 20% with full-strength text at night, and `color-sea` with white text by day.
""")

# ── Page heading ────────────────────────────────────────────────────────────
C["PageHeading"] = (page("Navigation", 170, "Page heading", f"""
<div class="ds-stage">
  <div class="flex flex-col gap-5 md:flex-row md:items-end md:justify-between">
    <div class="max-w-2xl">
      <h1 class="page-title">Data sync</h1>
      <p class="page-lede">Recordings, survey files and AI results stay in step between every vessel and shore. When a link drops, transfers pick up where they stopped.</p>
    </div>
    <span class="pill pill-warn shrink-0">{sized(CLOUD, 'size-3.5')}Cloud-relayed</span>
  </div>
</div>
"""), """# Page heading

Every page opens the same way: a title, then one sentence on what the page is for, with the page's status and actions on the right.

## When to use

At the top of each page that isn't a full-screen tool: Sync, Faces, and Pilot's *No active session*. The page's one primary action, if it has one, sits here on the right (*Start session*); Sync shows how the site is connected (*Cloud-relayed*). An action that belongs to one panel goes in that panel's header instead: Sync's *Pause all* sits beside *Add folder*.

## Markup

```html
<div class="flex flex-col gap-5 md:flex-row md:items-end md:justify-between">
  <div class="max-w-2xl">
    <h1 class="page-title">Data sync</h1>
    <p class="page-lede">Recordings, survey files and AI results stay in step between every vessel and shore.</p>
  </div>
  <span class="pill pill-warn shrink-0">
    <svg class="size-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/></svg>
    Cloud-relayed
  </span>
</div>
```

## Look

- `.page-title`: 1.75rem semibold at font-stretch 112%, `-0.01em` tracking (`type-page-title`). An empty state's headline (Pilot) is 2rem.
- `.page-lede`: 15px, line height 1.625, `color-ice` 60% (72% by day), at most 42rem wide (`type-body-lg`). It is a step smaller and quieter than a panel title, so the panels lead once the page is read.
""")

# Components that were merged into others: their old folders go
RETIRED = ["UserChip", "Menu"]   # now ProfileDropdown
for name in RETIRED:
    old = ROOT / name
    if old.is_dir():
        try: shutil.rmtree(old); print(f"components: removed {name}/ (now part of another component)")
        except OSError: print(f"NOTE  source/components/{name}/ is no longer used: delete it")
for name, (preview, readme) in C.items():
    d = ROOT / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "preview.html").write_text(preview)
    (d / "README.md").write_text(readme)
print(len(C), "components")
