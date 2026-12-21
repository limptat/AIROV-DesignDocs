# Callout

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
