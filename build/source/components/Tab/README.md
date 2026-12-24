# Tab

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
