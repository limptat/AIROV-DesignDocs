# Button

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
